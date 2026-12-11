"""First look at Mike's capillary diameter data under inhaled CO2 (2-photon, Vasometrics/FIJI).

Input: the CSVs that `export_mat.m` writes from Mike's ImagerStruct .mat files (default data/export/).
Each session is 3 imaging runs ("datasets"): 1 = ~5 min baseline, 2 = ~5 min CO2 (or a 2nd baseline in
"Only Baseline" control sessions), 3 = ~10 min recovery. One z-stack (~22 s) gives one diameter per vessel;
VasometricExcel row i is the i-th stack of the session, in order.

What this script does (exploratory, not the final feature extraction):
- excluded animals are dropped, and vessels wider than MAX_CAPILLARY_UM at baseline are kept in
  vessel_summary.csv (capillary = False) but left out of every other table and figure;
- diameter per vessel per stack = Vasometrics `Mean_microns_` (mean over its cross-section lines),
  divided by that vessel's mean over dataset 1 ("relative diameter");
- CO2 on/off times from the raw sensor log (50 % crossings of the baseline->plateau step), and when the
  sensor first reaches CO2_TARGET_PCT (10 %);
- per-vessel phase medians, a sustained-dilation flag and a sustained post-CO2 undershoot flag,
  with each vessel's own baseline SD as the noise yardstick;
- figures: per-mouse heatmaps and traces of relative diameter, and the CO2 sensor traces.

Usage: python capillary_co2.py [--export DIR] [--dataset NAME]
Writes tables to results/ and figures to figures/ (or results/NAME/ and figures/NAME/).
"""

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm

ROOT = Path(__file__).resolve().parent
DEFAULT_EXPORT = ROOT / "data" / "export"
FILE_GROUP = {
    "Qh_light KX_.mat": "light",
    "Qh_deep KX_.mat": "deep",
    "Qh_deep KX_with_redose.mat": "deep_redose",
}
# Sessions dropped from the analysis, with the reason.
EXCLUDE_MICE = {
    # Metadata.WakeUp = 'Yes'; from ~17.5 min the median vessel jumps from ~4 to ~10 um. The imager confirmed the
    # timing and, as the only mouse that woke, recommends excluding it (2026-12-09).
    "20260903M9": "woke up at ~17.5 min",
}
# Wider vessels at baseline are not counted as capillaries; they are listed but not analysed. Mike's cut-off
# (2026-12-10); it was 8 um on the imager's first advice (2026-12-09).
MAX_CAPILLARY_UM = 6.0
# Control animals per the imager (2026-12-09); light- and deep-KX sessions with the same Mx are the same animal.
# The CO2/control group still comes from each session's metadata and sensor; the summary lists disagreements.
CONTROL_ANIMALS = {"M3", "M5", "M7", "M8"}
CO2_TARGET_PCT = 10.0  # heatmaps mark when the sensor first reaches this
N_SD = 3  # threshold, in SDs of the vessel's own baseline
RUN = 3  # consecutive stacks needed for "sustained"
UNDERSHOOT_FROM_STACK = 5  # recovery stacks before this still carry residual CO2 / dilation

TEXT, TEXT2, BLUE = "#191919", "#666666", "#257de0"
DIVERGING = LinearSegmentedColormap.from_list("div", ["#1757ac", "#84b9f3", "#efefef", "#f18a59", "#c0301f"])


# ---------------------------------------------------------------- loading


def file_key(mat_name):
    return mat_name.replace(".mat", "").replace(" ", "_")


def load_exports(export_dir):
    export_dir = Path(export_dir)
    mice = pd.read_csv(export_dir / "_mice.csv")
    meta = pd.read_csv(export_dir / "_meta.csv")
    cycles = pd.read_csv(export_dir / "_cycles.csv")
    return mice, meta, cycles


def build_long(meta, cycles, mice, export_dir):
    """One row per vessel x stack. Vessels whose row count differs from the session's stack count are
    dropped (returned separately): their rows cannot be matched to times."""
    export_dir = Path(export_dir)
    rows, dropped = [], []
    for v in meta.itertuples():
        T = pd.read_csv(export_dir / f"{file_key(v.file)}__m{v.mouse_idx:02d}__v{v.vessel_idx:02d}.csv")
        C = cycles[(cycles.file == v.file) & (cycles.mouse_idx == v.mouse_idx)].reset_index(drop=True)
        if len(T) != len(C):
            dropped.append(dict(mouse=v.mouse, vessel=v.vessel_idx, rows=len(T), stacks=len(C)))
            continue
        d = pd.DataFrame(
            dict(
                file=v.file,
                mouse=v.mouse,
                vessel=v.vessel_idx,
                depth=v.depth,
                row=np.arange(len(T)),
                diam=T["Mean_microns_"].to_numpy(float),
                dataset=C.dataset.to_numpy(),
                stack=C["stack"].to_numpy(),
                t=((C.t_start_s + C.t_end_s) / 2).to_numpy(),
            )
        )
        rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    info = mice.set_index("mouse")
    D["anes"] = D.file.map(FILE_GROUP)
    D["co2"] = info.CO2Determination.reindex(D.mouse).str.startswith("CO2").to_numpy()
    D["group"] = D.anes + "/" + np.where(D.co2, "CO2", "control")
    D["id"] = D.mouse + "_v" + D.vessel.astype(str)
    D = D[~D.mouse.isin(list(EXCLUDE_MICE))].reset_index(drop=True)
    return D, pd.DataFrame(dropped)


def animal_id(mouse):
    """The animal within the cohort: '20260921M7' -> 'M7' (same animal as light-KX '20260902M7')."""
    return mouse[mouse.rindex("M") :]


def control_check(mice):
    """Sessions whose CO2 status (metadata) disagrees with the imager's list of control animals."""
    m = mice[["mouse", "file", "CO2Determination", "nvessels"]].copy()
    m["animal"] = m.mouse.map(animal_id)
    m["control_animal"] = m.animal.isin(CONTROL_ANIMALS)
    m["co2_session"] = m.CO2Determination.str.startswith("CO2")
    return m[m.control_animal == m.co2_session].reset_index(drop=True)


# ---------------------------------------------------------------- analysis


def phase_label(dataset, stack):
    if dataset == 1:
        return "B"
    if dataset == 2:
        return "C_early" if stack <= 4 else "C_late"
    return "R_early" if stack <= 8 else ("R_mid" if stack <= 16 else "R_late")


def add_relative(D):
    base = D[D.dataset == 1].groupby("id").diam.agg(["mean", "std"])
    D = D.copy()
    D["rel"] = D.diam / D.id.map(base["mean"])
    D["base_um"] = D.id.map(base["mean"])
    D["base_sd_rel"] = D.id.map(base["std"] / base["mean"])
    D["phase"] = [phase_label(a, b) for a, b in zip(D.dataset, D["stack"])]
    return D


def sustained(mask, k=RUN):
    """True if `mask` has a run of at least k consecutive True values."""
    run = 0
    for x in np.asarray(mask, bool):
        run = run + 1 if x else 0
        if run >= k:
            return True
    return False


def co2_timing(t, co2_pct, ds1_end, ds2_start, ds2_end):
    """CO2 on/off from the sensor log: 50 % crossings of the baseline->plateau step. Baseline = median
    before the end of dataset 1; plateau = median from 2 min into dataset 2 to its end. Also the first time
    the sensor reaches CO2_TARGET_PCT (NaN if it never does) and the sensor maximum."""
    t, c = np.asarray(t, float), np.asarray(co2_pct, float)
    base = np.median(c[t < ds1_end])
    plat = np.median(c[(t > ds2_start + 120) & (t < ds2_end)])
    half = base + (plat - base) / 2
    above = c > half
    on, off = t[above].min(), t[above].max()
    back = t[(t > off) & (c < base + 0.1 * (plat - base))]
    reach = t[c >= CO2_TARGET_PCT]
    return dict(
        base_pct=base,
        plateau_pct=plat,
        max_pct=c.max(),
        co2_on_s=on,
        co2_off_s=off,
        reach_target_s=reach.min() if len(reach) else np.nan,
        washout_s=(back.min() - off) if len(back) else np.nan,
    )


def timing_table(cycles, export_dir):
    out = []
    for (f, mi), c in cycles.groupby(["file", "mouse_idx"]):
        p = Path(export_dir) / f"CO2_{file_key(f)}__m{mi:02d}.csv"
        if not p.exists():
            continue
        T = pd.read_csv(p)
        ds = {k: g for k, g in c.groupby("dataset")}
        r = co2_timing(T.t_s, T.co2 / 1000, ds[1].t_end_s.max(), ds[2].t_start_s.min(), ds[2].t_end_s.max())
        r.update(
            mouse=c.mouse.iloc[0],
            file=f,
            ds2_start_s=ds[2].t_start_s.min(),
            ds2_end_s=ds[2].t_end_s.max(),
            ds3_start_s=ds[3].t_start_s.min(),
        )
        r["on_after_ds2_start_s"] = r["co2_on_s"] - r["ds2_start_s"]
        r["off_after_ds2_end_s"] = r["co2_off_s"] - r["ds2_end_s"]
        r["off_after_ds3_start_s"] = r["co2_off_s"] - r["ds3_start_s"]
        r["target_after_on_s"] = r["reach_target_s"] - r["co2_on_s"]
        out.append(r)
    cols = ["mouse", "file", "base_pct", "plateau_pct", "max_pct", "co2_on_s", "co2_off_s", "reach_target_s"]
    cols += ["washout_s"]
    O = pd.DataFrame(out)
    return O[cols + [c for c in O.columns if c not in cols]]


def vessel_table(D):
    out = []
    for i, g in D.sort_values("row").groupby("id"):
        sd = g.base_sd_rel.iloc[0]
        rec = g[(g.dataset == 3) & (g["stack"] >= UNDERSHOOT_FROM_STACK)]
        med = g.groupby("phase").rel.median()
        out.append(
            dict(
                id=i,
                mouse=g.mouse.iloc[0],
                vessel=g.vessel.iloc[0],
                group=g.group.iloc[0],
                depth=g.depth.iloc[0],
                base_um=g.base_um.iloc[0],
                capillary=g.base_um.iloc[0] <= MAX_CAPILLARY_UM,
                base_cv=sd,
                **{
                    f"rel_{p}": med.get(p, np.nan)
                    for p in ["C_early", "C_late", "R_early", "R_mid", "R_late"]
                },
                dilates=sustained(g[g.dataset == 2].rel > 1 + N_SD * sd),
                undershoot=sustained(rec.rel < 1 - N_SD * sd),
                undershoot_10pct=sustained(rec.rel < 0.9),
            )
        )
    return pd.DataFrame(out)


def mouse_table(V):
    agg = dict(
        n_vessels=("id", "size"),
        base_um_median=("base_um", "median"),
        base_cv_median=("base_cv", "median"),
        **{c: (c, "median") for c in ["rel_C_early", "rel_C_late", "rel_R_early", "rel_R_mid", "rel_R_late"]},
        frac_dilates=("dilates", "mean"),
        frac_undershoot=("undershoot", "mean"),
        frac_undershoot_10pct=("undershoot_10pct", "mean"),
    )
    return V.groupby(["group", "mouse"]).agg(**agg).reset_index()


def latency_table(D, timing):
    """Response times of each CO2 mouse's median-over-vessels trace, relative to the sensor times."""
    out = []
    for m, d in D[D.co2].groupby("mouse"):
        o = timing.set_index("mouse").loc[m]
        mm = d.groupby("row").agg(t=("t", "first"), rel=("rel", "median"), ds=("dataset", "first"))
        sd = mm[mm.ds == 1].rel.std()
        after_on = mm[(mm.t > o.co2_on_s) & (mm.rel > 1 + N_SD * sd)]
        win = mm[mm.t < o.co2_off_s + 300]
        pk = win.rel.idxmax()
        after_off = mm[mm.t > o.co2_off_s]
        back = after_off[after_off.rel < 1 + N_SD * sd]
        early = after_off[after_off.t < after_off.t.min() + 480]
        out.append(
            dict(
                mouse=m,
                baseline_sd=sd,
                onset_after_on_s=after_on.t.min() - o.co2_on_s,
                peak_rel=mm.rel[pk],
                peak_after_off_s=mm.t[pk] - o.co2_off_s,
                back_after_off_s=back.t.min() - o.co2_off_s,
                min_rel_8min_after_off=early.rel.min(),
            )
        )
    return pd.DataFrame(out)


# ---------------------------------------------------------------- figures


def _style():
    plt.rcParams.update(
        {
            "font.size": 9,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.edgecolor": TEXT2,
            "axes.labelcolor": TEXT,
            "xtick.color": TEXT2,
            "ytick.color": TEXT2,
            "pdf.fonttype": 42,
            "svg.fonttype": "none",
        }
    )


def _mouse_order(D):
    o = D[["group", "mouse"]].drop_duplicates()
    o["k"] = ~o.group.str.endswith("CO2")
    return o.sort_values(["k", "group", "mouse"]).reset_index(drop=True)


def _save(fig, fig_dir, name):
    for ext in ("png", "pdf"):
        fig.savefig(fig_dir / f"{name}.{ext}", dpi=110, bbox_inches="tight")
    plt.close(fig)


def plot_heatmaps(D, cycles, timing, fig_dir):
    order = _mouse_order(D)
    tim = timing.set_index("mouse")
    fig, axs = plt.subplots(len(order), 1, figsize=(9, 2.1 * len(order)), sharex=True)
    for ax, r in zip(axs, order.itertuples()):
        d = D[D.mouse == r.mouse]
        M = d.pivot_table(index="vessel", columns="row", values="rel", dropna=False)
        resp = d[d.phase == "C_late"].groupby("vessel").rel.median().reindex(M.index)
        M = M.loc[resp.sort_values(ascending=False).index]
        t = d.groupby("row").t.first().reindex(M.columns).to_numpy() / 60
        edges = np.r_[t[0] - 0.2, (t[1:] + t[:-1]) / 2, t[-1] + 0.2]
        im = ax.pcolormesh(
            edges, np.arange(len(M) + 1), M.to_numpy(), cmap=DIVERGING, norm=TwoSlopeNorm(1, 0.7, 1.3)
        )
        c = cycles[(cycles.mouse == r.mouse) & (cycles.dataset == 2)]
        ax.axvline(c.t_start_s.min() / 60, color=TEXT, lw=1)
        ax.axvline(c.t_end_s.max() / 60, color=TEXT, lw=1, ls="--")
        note = ""
        if r.mouse in tim.index:
            reach = tim.loc[r.mouse, "reach_target_s"]
            if np.isfinite(reach):
                ax.axvline(reach / 60, color=TEXT, lw=1.4, ls=":")
            else:
                note = f" · sensor max {tim.loc[r.mouse, 'max_pct']:.1f}%, no {CO2_TARGET_PCT:g}% line"
        ax.set_yticks([])
        ax.set_ylabel("vessel")
        ax.set_title(
            f"{r.mouse} · {r.group} · {len(M)} vessels{note}",
            loc="left",
            fontsize=9,
            color=TEXT,
        )
    axs[-1].set_xlabel(
        "time from start of baseline (min); vessels sorted by late-CO2 response\n"
        "solid / dashed line = start / end of dataset 2 (CO2 run); "
        f"dotted line = CO2 sensor first reaches {CO2_TARGET_PCT:g}%"
    )
    cb = fig.colorbar(im, ax=axs, shrink=0.25, pad=0.01)
    cb.set_label("diameter / baseline mean")
    _save(fig, fig_dir, "heatmaps_relative_diameter")


def plot_traces(D, cycles, fig_dir):
    order = _mouse_order(D)
    fig, axs = plt.subplots(len(order), 1, figsize=(8, 1.7 * len(order)), sharex=True)
    for ax, r in zip(axs, order.itertuples()):
        d = D[D.mouse == r.mouse]
        c = cycles[(cycles.mouse == r.mouse) & (cycles.dataset == 2)]
        ax.axvspan(c.t_start_s.min() / 60, c.t_end_s.max() / 60, color="#fde3d4", lw=0, zorder=0)
        for _, g in d.groupby("id"):
            ax.plot(g.t / 60, g.rel, color="#b5b5b5", lw=0.5, zorder=1)
        mm = d.groupby("row").agg(t=("t", "first"), rel=("rel", "median"))
        ax.plot(mm.t / 60, mm.rel, color=BLUE, lw=2, zorder=3)
        ax.axhline(1, color=TEXT2, lw=0.8, ls=":")
        ax.set_ylim(0.75, 1.4)
        ax.set_title(f"{r.mouse} · {r.group} · {d.id.nunique()} vessels", loc="left", fontsize=9, color=TEXT)
    axs[len(axs) // 2].set_ylabel("diameter / baseline mean")
    axs[-1].set_xlabel(
        "time (min); shaded = dataset 2 (CO2, or 2nd baseline in controls); grey = vessels; blue = median"
    )
    _save(fig, fig_dir, "traces_relative_diameter")


def plot_co2(cycles, export_dir, fig_dir):
    sessions = []
    for (f, mi), c in cycles.groupby(["file", "mouse_idx"]):
        p = Path(export_dir) / f"CO2_{file_key(f)}__m{mi:02d}.csv"
        if p.exists():
            sessions.append((c, pd.read_csv(p)))
    fig, axs = plt.subplots(len(sessions), 1, figsize=(8, 1.1 * len(sessions)), sharex=True)
    for ax, (c, T) in zip(axs, sessions):
        for ds, col in ((1, "#efefef"), (2, "#fde3d4"), (3, "#e6f0fb")):
            cc = c[c.dataset == ds]
            ax.axvspan(cc.t_start_s.min() / 60, cc.t_end_s.max() / 60, color=col, lw=0, zorder=0)
        ax.plot(T.t_s / 60, T.co2 / 1000, color=BLUE, lw=1.2)
        ax.text(
            0.995,
            0.85,
            f"{c.mouse.iloc[0]} ({FILE_GROUP[c.file.iloc[0]]} KX)",
            transform=ax.transAxes,
            ha="right",
            va="top",
            fontsize=8,
            color=TEXT,
        )
        ax.set_ylim(-0.5, 14)
    axs[len(axs) // 2].set_ylabel("CO2 sensor (raw / 1000, ≈ %)")
    axs[-1].set_xlabel(
        "time from first baseline frame (min); grey = baseline, peach = CO2 run, blue = recovery"
    )
    _save(fig, fig_dir, "co2_sensor")


# ---------------------------------------------------------------- main


def write_summary(path, mice, meta, dropped, D, timing, M, L, V):
    """V holds every vessel (with the capillary flag); M, L and the group block are capillaries only."""

    def block(title, df):
        return f"\n## {title}\n\n{df.to_string(index=False)}\n"

    s = ["# capillary_co2.py summary (relative diameter = diameter / vessel's dataset-1 mean)\n"]
    s.append(f"Sessions: {len(mice)}; with vessel data: {(mice.nvessels > 0).sum()}; vessels: {len(meta)}")
    s.append(f"Vessels dropped (row count != stack count): {len(dropped)}")
    if len(dropped):
        s.append(dropped.to_string(index=False))
    s.append(f"Excluded mice: {EXCLUDE_MICE}")
    big = V[~V.capillary]
    s.append(
        f"Not capillaries (baseline > {MAX_CAPILLARY_UM:g} um), left out below: {len(big)} of {len(V)} vessels"
    )
    s.append(big[["id", "group", "base_um", "dilates"]].round(2).to_string(index=False))
    s.append(block("Sessions whose CO2 status disagrees with the control-animal list", control_check(mice)))
    s.append(
        f"Thresholds: {N_SD} x baseline SD, sustained = {RUN} consecutive stacks; undershoot from recovery stack {UNDERSHOOT_FROM_STACK}"
    )
    s.append(block("CO2 timing from the sensor (s from first baseline frame)", timing.round(1)))
    s.append(block("Per mouse (medians over vessels; frac = fraction of vessels)", M.round(3)))
    g = (
        V[V.capillary]
        .groupby("group")[["dilates", "undershoot", "undershoot_10pct"]]
        .mean()
        .round(2)
        .reset_index()
    )
    s.append(block("Per group (fraction of vessels)", g))
    s.append(block("Median trace latencies, CO2 mice (s; relative to sensor on/off)", L.round(3)))
    path.write_text("\n".join(s))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--export", default=DEFAULT_EXPORT, type=Path, help="folder written by export_mat.m")
    ap.add_argument("--dataset", default="", help="write to results/NAME and figures/NAME")
    a = ap.parse_args()
    res_dir, fig_dir = ROOT / "results" / a.dataset, ROOT / "figures" / a.dataset
    res_dir.mkdir(parents=True, exist_ok=True)
    fig_dir.mkdir(parents=True, exist_ok=True)
    _style()

    mice, meta, cycles = load_exports(a.export)
    D, dropped = build_long(meta, cycles, mice, a.export)
    D = add_relative(D)
    timing = timing_table(cycles, a.export)
    V = vessel_table(D)
    D = D[D.base_um <= MAX_CAPILLARY_UM]
    M = mouse_table(V[V.capillary])
    L = latency_table(D, timing)

    V.to_csv(res_dir / "vessel_summary.csv", index=False)
    M.to_csv(res_dir / "mouse_summary.csv", index=False)
    timing.to_csv(res_dir / "co2_timing.csv", index=False)
    L.to_csv(res_dir / "response_latencies.csv", index=False)
    write_summary(res_dir / "summary.txt", mice, meta, dropped, D, timing, M, L, V)

    plot_heatmaps(D, cycles, timing, fig_dir)
    plot_traces(D, cycles, fig_dir)
    plot_co2(cycles, a.export, fig_dir)
    print(f"Wrote {res_dir} and {fig_dir}")


if __name__ == "__main__":
    main()
