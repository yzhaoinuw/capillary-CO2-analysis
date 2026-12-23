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
- CO2 times from the raw sensor log (the gas valve times are not recorded): the CO2 rise start = the first
  reading of the unbroken climb from room air (>= CO2_RISE_PCT, 0.1 %) that leads to 9 %, and the ~10 % CO2
  period = first to last reading >= CO2_LO_PCT (9 %), and CO2 mostly cleared = the first reading below
  CO2_CLEAR_PCT (1 %) after that. Sessions whose sensor peaks below 10 %, plateaus outside 9-11 % or rises
  slowly get a note;
- per-vessel phase medians, a sustained-dilation flag and a sustained post-CO2 undershoot flag,
  with each vessel's own baseline SD as the noise yardstick;
- figures: per-mouse heatmaps (CO2 sensor in a strip above) and traces of relative diameter (CO2 sensor on a
  right axis; each run its own line, so the breaks stay empty), and how the sensor falls at the end of CO2.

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
# Sessions whose anesthesia group is not their file's. None at present: 20260920M4's metadata says "Light KX", but
# it sits in the deep-KX file, and Qinwen confirmed (2026-12-16) that it is a deep-KX CO2 session (the label is wrong).
SESSION_ANES = {}
# Sessions whose CO2 started before the CO2 imaging run (in the unimaged break): the dilation onset was not
# imaged, so onset times are left out of the summaries (peak and recovery are kept).
ONSET_NOT_IMAGED = {
    "20260921M6": "CO2 rose 46 s before the CO2 run, during the break; 9.7% by its first stack"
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
# Control animals under light KX, per the imager (2026-12-09); light- and deep-KX sessions with the same Mx are the
# same animal. The CO2/control group comes from each session's metadata and sensor; the summary lists disagreements.
# Deep KX is expected to disagree: there M7 and M8 got CO2 (M8 responds only weakly) and M2 is a control (the imager
# confirmed, 2026-12-16).
CONTROL_ANIMALS = {"M3", "M5", "M7", "M8"}
# The ~10% CO2 period = first to last sensor reading >= CO2_LO_PCT (the user's choice, 2026-12-11: the valve times
# are not recorded, and 9% keeps sessions that peak just under 10%). A plateau outside CO2_LO_PCT-CO2_HI_PCT, or a
# peak under 10%, only adds a note.
CO2_LO_PCT, CO2_HI_PCT = 9.0, 11.0
# CO2 rise start: where the climb to 9% leaves room air (0.04%; room-air readings never exceed 0.051%). The sensor
# jumps 0.045 -> 0.064 -> 0.127% within 2 s, so this is the first sample that moves. Dilation onsets are timed from it.
CO2_RISE_PCT = 0.1
SLOW_RISE_S = 60  # note sessions taking longer than this from rise start to CO2_LO_PCT (most take 23-43 s)
# CO2 mostly cleared: the first reading < CO2_CLEAR_PCT after the last reading >= CO2_LO_PCT. The fall has no sharp
# end: it reaches 1% after ~50 s, then tails off (0.1% after 190-230 s). The fall itself starts 0-4 s before the last
# reading >= 9% (8 s in the 13.4% session), so that reading already marks the gas going off (the user's choice,
# 2026-12-12: 1% rather than the rise start's 0.1%).
CO2_CLEAR_PCT = 1.0
N_SD = 3  # threshold, in SDs of the vessel's own baseline
RUN = 3  # consecutive stacks needed for "sustained"
UNDERSHOOT_FROM_STACK = 5  # recovery stacks before this still carry residual CO2 / dilation

TEXT, TEXT2, BLUE = "#191919", "#666666", "#257de0"
RISE_C, FALL_C = "#f47230", "#6a4ce2"  # CO2 time lines: orange for the rise, violet for the cone coming off
# The CO2 times drawn in the per-mouse figures: (timing column, line style, colour). Dashed = leaves room air;
# solid = reaches 9% (the ~10% CO2 period starts). The end is the nose cone instead (CONE_MARK): per Qinwen
# (2026-12-22) it comes off when the CO2 recording stops, so the sensor's own off/cleared times say nothing about
# what the mouse breathed and are left to results/co2_timing.csv and the co2_fall figure.
CO2_MARKS = (
    ("co2_rise_s", "--", RISE_C),
    ("co2_on_s", "-", RISE_C),
)
CONE_MARK = ("ds2_end_s", "-", FALL_C)
CO2_MARK_ALPHA = 0.75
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


def row_diameter(T, mean_col, stat="mean"):
    """Diameter per row: the recorded mean over the measuring lines, or their median (robust to single bad lines)."""
    if stat == "mean":
        return T[mean_col].to_numpy(float)
    num = [c for c in T.columns if c != "Var1" and pd.api.types.is_numeric_dtype(T[c])]
    return (
        T[num[num.index(mean_col) + 2 :]].median(axis=1).to_numpy(float)
    )  # lines follow the mean and its SD


def build_long(meta, cycles, mice, export_dir, stat="mean"):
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
                diam=row_diameter(T, "Mean_microns_", stat),
                dataset=C.dataset.to_numpy(),
                stack=C["stack"].to_numpy(),
                t=((C.t_start_s + C.t_end_s) / 2).to_numpy(),
            )
        )
        rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    info = mice.set_index("mouse")
    D["anes"] = [anes_group(f, m) for f, m in zip(D.file, D.mouse)]
    D["co2"] = info.CO2Determination.reindex(D.mouse).str.startswith("CO2").to_numpy()
    D["group"] = D.anes + "/" + np.where(D.co2, "CO2", "control")
    D["id"] = D.mouse + "_v" + D.vessel.astype(str)
    D = D[~D.mouse.isin(list(EXCLUDE_MICE))].reset_index(drop=True)
    return D, pd.DataFrame(dropped)


def anes_group(file, mouse):
    return SESSION_ANES.get(mouse, FILE_GROUP[file])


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
    """CO2 times from the sensor log (NaN where the sensor never gets there):
    co2_rise_s = first reading of the unbroken run >= CO2_RISE_PCT that leads to co2_on_s (if 9 % is never
    reached: the first reading >= CO2_RISE_PCT); co2_on_s / co2_off_s = first / last reading >= CO2_LO_PCT;
    co2_clear_s = first reading < CO2_CLEAR_PCT after co2_off_s, and washout_s = co2_clear_s - co2_off_s.
    Baseline = median before the end of dataset 1; plateau = median from 2 min into dataset 2 to its end."""
    t, c = np.asarray(t, float), np.asarray(co2_pct, float)
    base = np.median(c[t < ds1_end])
    plat = np.median(c[(t > ds2_start + 120) & (t < ds2_end)])
    at = t[c >= CO2_LO_PCT]
    on, off = (at.min(), at.max()) if len(at) else (np.nan, np.nan)
    up = t[c >= CO2_RISE_PCT]
    below = t[(c < CO2_RISE_PCT) & (t < on)] if np.isfinite(on) else np.array([])
    if len(below):
        rise = up[up > below.max()].min()
    else:
        rise = up.min() if len(up) else np.nan
    back = t[(t > off) & (c < CO2_CLEAR_PCT)]
    clear = back.min() if len(back) else np.nan
    return dict(
        base_pct=base,
        plateau_pct=plat,
        max_pct=c.max(),
        co2_rise_s=rise,
        co2_on_s=on,
        co2_off_s=off,
        co2_clear_s=clear,
        rise_to_9_s=on - rise,
        washout_s=clear - off,
    )


def co2_note(plateau_pct, max_pct, rise_to_9_s=0.0):
    """Footnote for sessions whose CO2 is not cleanly at ~10 % ("" if it is)."""
    if max_pct < CO2_LO_PCT:
        return f"sensor peaks at {max_pct:.1f}%, never {CO2_LO_PCT:g}%: no ~10% period"
    notes = []
    if max_pct < 10:
        notes.append(f"sensor peaks at {max_pct:.1f}%")
    if not CO2_LO_PCT <= plateau_pct <= CO2_HI_PCT:
        notes.append(f"plateau {plateau_pct:.1f}%")
    if rise_to_9_s > SLOW_RISE_S:
        notes.append(f"slow rise: {rise_to_9_s:.0f} s from rise start to {CO2_LO_PCT:g}%")
    return ", ".join(notes)


def sensor_path(export_dir, file, mouse_idx):
    return Path(export_dir) / f"CO2_{file_key(file)}__m{mouse_idx:02d}.csv"


def load_sensor(export_dir, c):
    """The CO2 sensor log of the session whose stacks are c (columns t_s, pct), or None for no log."""
    p = sensor_path(export_dir, c.file.iloc[0], c.mouse_idx.iloc[0])
    if not p.exists():
        return None
    S = pd.read_csv(p)  # 2 readings per s; the time stamps have 1-s resolution, so pairs share a time
    return S.assign(pct=S.co2 / 1000)


def timing_table(cycles, export_dir):
    out = []
    for (f, mi), c in cycles.groupby(["file", "mouse_idx"]):
        T = load_sensor(export_dir, c)
        if T is None:
            continue
        ds = {k: g for k, g in c.groupby("dataset")}
        r = co2_timing(T.t_s, T.pct, ds[1].t_end_s.max(), ds[2].t_start_s.min(), ds[2].t_end_s.max())
        r.update(
            mouse=c.mouse.iloc[0],
            file=f,
            ds2_start_s=ds[2].t_start_s.min(),
            ds2_end_s=ds[2].t_end_s.max(),
            ds3_start_s=ds[3].t_start_s.min(),
        )
        r["rise_after_ds2_start_s"] = r["co2_rise_s"] - r["ds2_start_s"]
        r["on_after_ds2_start_s"] = r["co2_on_s"] - r["ds2_start_s"]
        r["off_after_ds2_end_s"] = r["co2_off_s"] - r["ds2_end_s"]
        r["off_after_ds3_start_s"] = r["co2_off_s"] - r["ds3_start_s"]
        r["co2_s"] = r["co2_off_s"] - r["co2_on_s"]
        r["note"] = co2_note(r["plateau_pct"], r["max_pct"], r["rise_to_9_s"])
        out.append(r)
    cols = [
        "mouse",
        "file",
        "base_pct",
        "plateau_pct",
        "max_pct",
        "co2_rise_s",
        "co2_on_s",
        "co2_off_s",
        "co2_clear_s",
        "co2_s",
        "rise_to_9_s",
        "washout_s",
    ]
    O = pd.DataFrame(out)
    return O[cols + [c for c in O.columns if c not in cols]]


def fall_table(cycles, timing, export_dir):
    """How CO2 leaves the sensor at the end of the CO2 run, per session. fall_s = last reading >= 97 % of the plateau
    (the fall starts right after it), relative to the start of the recovery recording; then the sensor at fixed times
    after that start, and how long the fall takes to half the plateau and to CO2_CLEAR_PCT."""
    tim, out = timing.set_index("mouse"), []
    for (_, _), c in cycles.groupby(["file", "mouse_idx"]):
        S = load_sensor(export_dir, c)
        if S is None:
            continue
        r = tim.loc[c.mouse.iloc[0]]
        t = S.t_s - r.ds3_start_s
        plateau = S.pct[(S.t_s > r.ds2_start_s + 120) & (S.t_s < r.ds2_end_s)].median()
        fall = t[(S.pct >= 0.97 * plateau) & (t < 120)].max()
        after = t > fall
        late = after & (t > 300) & (S.t_s < c.t_end_s.max())
        out.append(
            dict(
                mouse=c.mouse.iloc[0],
                plateau_pct=plateau,
                fall_vs_recovery_s=fall,
                fall_after_co2_run_s=fall + r.ds3_start_s - r.ds2_end_s,
                **{f"pct_at_{k}s": S.pct[(t - k).abs().idxmin()] for k in (0, 10, 30, 60, 120)},
                to_half_s=t[after & (S.pct < plateau / 2)].min() - fall,
                to_1pct_s=t[after & (S.pct < CO2_CLEAR_PCT)].min() - fall,
                max_after_5min=S.pct[late].max(),
            )
        )
    return pd.DataFrame(out)


def event_times(cycles, timing):
    """CO2 rise start and ~10% period (on/off) per session: the sensor for CO2 sessions; run boundaries + the
    CO2 sessions' median offsets for controls ("pseudo" times). rec_s = start of the recovery recording and
    cone_s = the CO2 recording's last frame, where the nose cone comes off (cone_off_s), for all.
    """
    tim = timing.set_index("mouse")[["co2_rise_s", "co2_on_s", "co2_off_s"]]
    d_rise, d_on = timing.rise_after_ds2_start_s.median(), timing.on_after_ds2_start_s.median()
    d_off = timing.off_after_ds2_end_s.median()
    out = []
    for m, c in cycles.groupby("mouse"):
        ds2 = c[c.dataset == 2]
        if m in tim.index:
            rise, on, off, src = *tim.loc[m], "sensor"
        else:
            t0, t1 = ds2.t_start_s.min(), ds2.t_end_s.max()
            rise, on, off, src = t0 + d_rise, t0 + d_on, t1 + d_off, "pseudo"
        rec = c[c.dataset == 3].t_start_s.min()
        out.append(
            dict(mouse=m, rise_s=rise, on_s=on, off_s=off, cone_s=cone_off_s(c), rec_s=rec, source=src)
        )
    return pd.DataFrame(out)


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
    """Response times of each CO2 mouse's median-over-vessels trace: onset from the CO2 rise start, peak and
    return from the end of the ~10% period."""
    out = []
    for m, d in D[D.co2].groupby("mouse"):
        o = timing.set_index("mouse").loc[m]
        mm = d.groupby("row").agg(t=("t", "first"), rel=("rel", "median"), ds=("dataset", "first"))
        sd = mm[mm.ds == 1].rel.std()
        after_rise = mm[(mm.t > o.co2_rise_s) & (mm.rel > 1 + N_SD * sd)]
        win = mm[mm.t < o.co2_off_s + 300]
        pk = win.rel.idxmax()
        after_off = mm[mm.t > o.co2_off_s]
        back = after_off[after_off.rel < 1 + N_SD * sd]
        early = after_off[after_off.t < after_off.t.min() + 480]
        out.append(
            dict(
                mouse=m,
                baseline_sd=sd,
                onset_after_rise_s=np.nan if m in ONSET_NOT_IMAGED else after_rise.t.min() - o.co2_rise_s,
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


def _cell_edges(c, M):
    """Heatmap columns for one session: c = its stacks in order, M = values (rows x stacks). Within a run a
    stack's cell spans to the next stack's start; the break between runs becomes an empty (NaN) column."""
    edges, cols = [], []
    for k, (_, run) in enumerate(c.groupby("dataset", sort=True)):
        if k:
            cols.append(np.full((M.shape[0], 1), np.nan))  # the break before this run
        edges += list(run.t_start_s)
        cols.append(M[:, run.index])
        edges.append(run.t_end_s.max())
    return np.asarray(edges), np.hstack(cols)


def _mark_gaps(ax, c, t0=0.0):
    """Light grey for the breaks between imaging runs (t0 = the time put at zero, in s)."""
    runs = c.groupby("dataset").agg(start=("t_start_s", "min"), end=("t_end_s", "max"))
    for a, b in zip(runs.end.iloc[:-1], runs.start.iloc[1:]):
        ax.axvspan((a - t0) / 60, (b - t0) / 60, color="#dcdcdc", lw=0, zorder=0)


def _mouse_panels(n, width, main_h, strip_h=0.5):
    """One CO2 strip above one main panel per mouse, all on one time axis. Returns fig, [(strip, main)]."""
    ratios = [strip_h, 0.06, main_h, 0.55] * n
    fig = plt.figure(figsize=(width, sum(ratios)))
    gs = fig.add_gridspec(len(ratios), 1, height_ratios=ratios, hspace=0, top=0.99, bottom=0.04)
    return fig, [(fig.add_subplot(gs[4 * k]), fig.add_subplot(gs[4 * k + 2])) for k in range(n)]


def cone_off_s(c):
    """When the mouse stops breathing CO2: the last frame of the CO2 recording, where per Qinwen (2026-12-22) the
    nose cone comes off. c = the session's stacks. inf for a session without a CO2 run."""
    ds2 = c[c.dataset == 2]
    return ds2.t_end_s.max() if len(ds2) else np.inf


def breathed(S, c):
    """The part of the sensor log that tracks what the mouse breathed: up to the nose cone coming off. Afterwards
    the sensor is reading the sampling line emptying (figures/co2_fall), not the air at the mouse."""
    return S[S.t_s <= cone_off_s(c)]


def _mark_co2(axes, tr, t0=0.0):
    """The CO2 times as vertical lines: CO2_MARKS from the sensor, plus the nose cone coming off (CONE_MARK).
    tr = timing row (None for a control: a grey dashed line at its pseudo rise start, which is then t0)."""
    if tr is None:
        for ax in axes:
            ax.axvline(0, color=TEXT2, lw=1.0, ls="--", alpha=CO2_MARK_ALPHA, zorder=4)
        return
    for col, ls, color in (*CO2_MARKS, CONE_MARK):
        if np.isfinite(tr[col]):
            for ax in axes:
                ax.axvline((tr[col] - t0) / 60, color=color, lw=1.3, ls=ls, alpha=CO2_MARK_ALPHA, zorder=4)


def _sensor_strip(ax, S, c, t0=0.0):
    _mark_gaps(ax, c, t0)
    if S is None:
        ax.text(0.5, 0.45, "no CO2 sensor log (control)", transform=ax.transAxes, ha="center", va="center",
                fontsize=8, color=TEXT2)  # fmt: skip
    else:
        S = breathed(S, c)
        ax.axhline(CO2_LO_PCT, color=TEXT2, lw=0.6, ls=":")
        ax.plot((S.t_s - t0) / 60, S.pct, color=BLUE, lw=1.3)
    ax.set_ylim(-1, 14.5)
    ax.set_yticks([0, 10])
    ax.set_ylabel("CO2 %", fontsize=8)
    ax.tick_params(labelbottom=False, labelsize=7)


def _session_rows(r, cycles, timing, export_dir):
    c = cycles[cycles.mouse == r.mouse].sort_values(["dataset", "stack"]).reset_index(drop=True)
    tim = timing.set_index("mouse")
    tr = tim.loc[r.mouse] if r.mouse in tim.index else None
    return c, tr, load_sensor(export_dir, c)


def _aligned_xlim(cycles, rise):
    """x range (min) that holds every session once each is shifted to its rise start; rise = mouse -> s."""
    span = cycles.groupby("mouse").agg(a=("t_start_s", "min"), b=("t_end_s", "max"))
    span = span.loc[span.index.intersection(rise.index)].sub(rise, axis=0) / 60
    return span.a.min() - 0.2, span.b.max() + 0.2


TIME_AXIS = (
    "time from the CO2 rise start (min; controls: the CO2 sessions' typical rise start, grey dashed). "
    "The baseline run is the stretch before the first grey column; how long before 0 it ends varies by session"
)


CO2_LINES = (
    f"orange = CO2 rising: dashed = rise start (leaves room air), solid = reaches {CO2_LO_PCT:g}%; "
    "violet = the CO2 recording's last frame, where the nose cone comes off.\n"
    "Between the solid lines: the mouse is breathing ~10% CO2"
)
SENSOR_CLIP = (
    "The sensor stops at the violet line: after the cone comes off it reads the sampling line emptying "
    "(see the co2_fall figure), not the air at the mouse"
)
CO2_LEGEND = (
    f"Top strips: CO2 sensor (dotted: {CO2_LO_PCT:g}%). {SENSOR_CLIP}. Vertical lines: {CO2_LINES}.\n"
    "Grey columns in the strips = breaks between the 3 imaging runs (not imaged; blank in the heatmaps)."
)


def plot_heatmaps(D, cycles, timing, events, export_dir, fig_dir):
    """Every vessel per mouse, with t = 0 at the session's CO2 rise start (events.rise_s)."""
    order = _mouse_order(D)
    rise = events.set_index("mouse").rise_s
    fig, panels = _mouse_panels(len(order), 9, 1.6)
    xlim = _aligned_xlim(cycles[cycles.mouse.isin(order.mouse)], rise)
    for (sx, ax), r in zip(panels, order.itertuples()):
        d = D[D.mouse == r.mouse]
        c, tr, S = _session_rows(r, cycles, timing, export_dir)
        t0 = rise[r.mouse]
        M = d.pivot_table(index="vessel", columns="row", values="rel", dropna=False)
        resp = d[d.phase == "C_late"].groupby("vessel").rel.median().reindex(M.index)
        M = M.loc[resp.sort_values(ascending=False).index]
        edges, vals = _cell_edges(c, M.reindex(columns=range(len(c))).to_numpy())
        im = ax.pcolormesh(
            (edges - t0) / 60,
            np.arange(len(M) + 1),
            np.ma.masked_invalid(vals),
            cmap=DIVERGING,
            norm=TwoSlopeNorm(1, 0.7, 1.3),
        )
        _sensor_strip(sx, S, c, t0)
        _mark_co2((sx,), tr, t0)  # lines in the sensor strip only: nothing drawn over the heatmap
        note = f" · {tr.note}" if tr is not None and tr.note else ""
        for a in (sx, ax):
            a.set_xlim(*xlim)
        ax.set_yticks([])
        ax.set_ylabel("vessel")
        ax.tick_params(labelbottom=ax is panels[-1][1])
        sx.set_title(f"{r.mouse} · {r.group} · {len(M)} vessels{note}", loc="left", fontsize=9, color=TEXT)
    panels[-1][1].set_xlabel(TIME_AXIS + ".\nVessels sorted by late-CO2 response. " + CO2_LEGEND, fontsize=8)
    cb = fig.colorbar(im, cax=fig.add_axes([0.92, 0.45, 0.012, 0.1]))
    cb.set_label("diameter / baseline mean")
    _save(fig, fig_dir, "heatmaps_relative_diameter")


def plot_traces(D, cycles, timing, events, export_dir, fig_dir):
    """One panel per mouse: diameter traces on the left axis and, for CO2 sessions, the sensor on a right axis.
    t = 0 at the session's CO2 rise start (events.rise_s; Qinwen's suggestion, 2026-12-16). Each imaging run is
    its own line segment, so the breaks between runs (not imaged) stay empty."""
    order = _mouse_order(D)
    rise = events.set_index("mouse").rise_s
    n = len(order)
    fig, axs = plt.subplots(n, 1, figsize=(8, 2.2 * n), sharex=True, gridspec_kw={"hspace": 0.45})
    xlim = _aligned_xlim(cycles[cycles.mouse.isin(order.mouse)], rise)
    for ax, r in zip(axs, order.itertuples()):
        d = D[D.mouse == r.mouse]
        c, tr, S = _session_rows(r, cycles, timing, export_dir)
        t0 = rise[r.mouse]
        _mark_gaps(ax, c, t0)
        _mark_co2((ax,), tr, t0)
        for _, g in d.groupby(["id", "dataset"]):
            ax.plot((g.t - t0) / 60, g.rel, color="#b5b5b5", lw=0.5, zorder=1)
        mm = d.groupby("row").agg(t=("t", "first"), dataset=("dataset", "first"), rel=("rel", "median"))
        for _, g in mm.groupby("dataset"):
            ax.plot((g.t - t0) / 60, g.rel, color=TEXT, lw=2, zorder=3)
        ax.axhline(1, color=TEXT2, lw=0.8, ls=":")
        ax.set_ylim(0.75, 1.6)
        ax.set_yticks([0.8, 1.0, 1.2, 1.4])
        ax.set_ylabel("× baseline", fontsize=8)
        if S is not None:  # controls have no sensor log, so no second axis
            tx = ax.twinx()
            tx.set_ylim(0, 14)  # 0% at the bottom of the panel, like the diameter axis
            tx.set_yticks([0, 5, 10])
            tx.spines["right"].set_visible(True)
            tx.spines["right"].set_color(BLUE)
            tx.tick_params(axis="y", colors=BLUE, labelsize=7)
            tx.set_ylabel("CO2 %", fontsize=8, color=BLUE)
            tx.axhline(CO2_LO_PCT, color=BLUE, lw=0.6, ls=":", alpha=0.4)
            B = breathed(S, c)
            tx.plot((B.t_s - t0) / 60, B.pct, color=BLUE, lw=0.9, alpha=0.55, zorder=2)
        ax.set_xlim(*xlim)
        note = f" · {tr.note}" if tr is not None and tr.note else ""
        ax.set_title(f"{r.mouse} · {r.group} · {d.id.nunique()} vessels{note}", loc="left", fontsize=9,
                     color=TEXT)  # fmt: skip
    axs[-1].set_xlabel(
        TIME_AXIS + ".\nLeft axis: diameter / baseline mean, grey = vessels, black = median. "
        f"Right axis (blue, CO2 sessions only): CO2 sensor, dotted at {CO2_LO_PCT:g}%. {SENSOR_CLIP}.\n"
        f"Vertical lines: {CO2_LINES}.\nGrey columns = breaks between the 3 imaging runs (not imaged), "
        "so the lines stop there.",
        fontsize=8,
    )
    _save(fig, fig_dir, "traces_relative_diameter")


def plot_co2_fall(cycles, timing, fall, export_dir, fig_dir):
    """Every session's sensor at the end of CO2, lined up two ways: on the start of the recovery recording, and on the
    start of the fall itself."""
    tim, f = timing.set_index("mouse"), fall.set_index("mouse")
    fig, axs = plt.subplots(1, 2, figsize=(9, 3), sharey=True)
    for _, c in cycles.groupby(["file", "mouse_idx"]):
        S = load_sensor(export_dir, c)
        if S is None:
            continue
        m = c.mouse.iloc[0]
        t = S.t_s - tim.loc[m].ds3_start_s
        axs[0].plot(t, S.pct, color=BLUE, lw=1, alpha=0.6)
        axs[1].plot(t - f.loc[m].fall_vs_recovery_s, S.pct, color=BLUE, lw=1, alpha=0.6)
    for ax, x in zip(axs, ("start of the recovery recording", "start of the fall")):
        ax.axvline(0, color=TEXT2, lw=0.8, ls=":")
        ax.set_xlim(-60, 150)
        ax.set_xlabel(f"time from the {x} (s)")
    axs[0].set_ylabel("CO2 sensor (%)")
    fig.tight_layout()
    _save(fig, fig_dir, "co2_fall")


# ---------------------------------------------------------------- main


def write_summary(path, mice, meta, dropped, D, timing, M, L, V, fall):
    """V holds every vessel (with the capillary flag); M, L and the group block are capillaries only."""

    def block(title, df):
        return f"\n## {title}\n\n{df.to_string(index=False)}\n"

    s = ["# capillary_co2.py summary (relative diameter = diameter / vessel's dataset-1 mean)\n"]
    s.append(f"Sessions: {len(mice)}; with vessel data: {(mice.nvessels > 0).sum()}; vessels: {len(meta)}")
    s.append(f"Vessels dropped (row count != stack count): {len(dropped)}")
    if len(dropped):
        s.append(dropped.to_string(index=False))
    s.append(f"Excluded mice: {EXCLUDE_MICE}")
    s.append(f"Anesthesia group overrides (metadata label, not the file): {SESSION_ANES}")
    s.append(f"Onset not imaged (onset times left out): {ONSET_NOT_IMAGED}")
    big = V[~V.capillary]
    s.append(
        f"Not capillaries (baseline > {MAX_CAPILLARY_UM:g} um), left out below: {len(big)} of {len(V)} vessels"
    )
    s.append(big[["id", "group", "base_um", "dilates"]].round(2).to_string(index=False))
    s.append(
        block(
            "Sessions whose CO2 status disagrees with the light-KX control-animal list (deep KX: expected)",
            control_check(mice),
        )
    )
    s.append(
        f"Thresholds: {N_SD} x baseline SD, sustained = {RUN} consecutive stacks; undershoot from recovery stack {UNDERSHOOT_FROM_STACK}"
    )
    s.append(
        block(
            f"CO2 from the sensor: rise start (climb from room air, >= {CO2_RISE_PCT:g}%) and the ~10% period "
            f"(first / last reading >= {CO2_LO_PCT:g}%), then clear (first reading < {CO2_CLEAR_PCT:g}% after it; "
            "washout = clear - off); s from first baseline frame",
            timing.round(1),
        )
    )
    s.append(
        block(
            "End of CO2 on the sensor: start of the fall and sensor (%) against the recovery recording's start; "
            "seconds from there to half the plateau and to 1%",
            fall.round(2),
        )
    )
    s.append(block("Per mouse (medians over vessels; frac = fraction of vessels)", M.round(3)))
    g = (
        V[V.capillary]
        .groupby("group")[["dilates", "undershoot", "undershoot_10pct"]]
        .mean()
        .round(2)
        .reset_index()
    )
    s.append(block("Per group (fraction of vessels)", g))
    s.append(
        block(
            "Median trace latencies, CO2 mice (s; onset from the CO2 rise start, the rest from the end of the ~10% period)",
            L.round(3),
        )
    )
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
    fall = fall_table(cycles, timing, a.export)
    write_summary(res_dir / "summary.txt", mice, meta, dropped, D, timing, M, L, V, fall)

    events = event_times(cycles, timing)
    plot_heatmaps(D, cycles, timing, events, a.export, fig_dir)
    plot_traces(D, cycles, timing, events, a.export, fig_dir)
    plot_co2_fall(cycles, timing, fall, a.export, fig_dir)
    print(f"Wrote {res_dir} and {fig_dir}")


if __name__ == "__main__":
    main()
