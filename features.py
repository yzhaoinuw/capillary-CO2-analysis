"""Per-vessel CO2 response features, first pass at the definitions Mike proposed (2026-12-09).

Builds on capillary_co2.py (same loading, exclusions and capillary cut-off). For every capillary:

- two scales: relative diameter rel = x / baseline mean, and z = (x - baseline mean) / baseline SD,
  with the baseline = the vessel's dataset-1 stacks (13 stacks, ~5 min);
- CO2 times from the sensor (capillary_co2.co2_timing; the valve times are not recorded): "rise start" = where
  the sensor's climb from room air begins (first reading >= 0.1%); "CO2 on" / "CO2 off" = start / end of the
  ~10% CO2 period, the first / last reading >= 9%;
- onsets are timed from the rise start, because vessels often widen before the sensor reaches 9%;
- onset (threshold): first stack after the rise start with z >= 2 (Mike), and a stricter variant needing 2 stacks
  in a row, searched up to CO2 off;
- onset (fit): time to 10% of the fitted peak of a delayed rise/decay model (as in Nature Comms 2024,
  doi 10.1038/s41467-024-49698-9), accepted only when the fitted peak is >= 2 baseline SDs;
- peak: maximum of the trace from the rise start to 2 min after CO2 off, and its time (peak_t_s from the rise
  start);
- recovery: first stack after the peak back within 2 SD of baseline (z < 2), relative to CO2 off;
- time dilated: recovery - onset (time spent above baseline + 2 SD, from first crossing to return).

Times: each vessel is timed at the middle of its depth band within the stack (a stack takes ~20 s, top to
bottom). Controls have no CO2, so they get "pseudo" CO2 times: their run boundaries plus the CO2 sessions'
median offsets from theirs. Applying the same definitions to controls gives each definition's false-positive rate.

Constriction: per-vessel mean rel and z in 2-min bins after CO2 off, CO2 vs. control at the same bins, per
anesthesia group, with a mixed model (random intercept per mouse).

Sessions in cc.ONSET_NOT_IMAGED keep their peak and recovery, but their onsets (and time dilated) are left out of
the per-mouse medians.

Usage: python features.py [--export DIR] [--dataset NAME]
"""

import argparse
import re
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy.optimize import curve_fit
from scipy.stats import spearmanr

import capillary_co2 as cc

Z_THR = 2.0  # Mike: dilation = above baseline + 2 SD
FIT_FRAC = 0.10  # onset = time to 10% of the fitted peak (as in the paper)
PEAK_AFTER_OFF_S = 120  # the peak is searched from CO2 on to this long after CO2 off
BIN_S = 120  # bins for the matched-time constriction comparison
CO2_C, CTRL_C = "#257de0", "#f47230"  # categorical slots 1 and 2


# ---------------------------------------------------------------- timing


def band_center(path):
    """Middle slice of the ROI depth band from the ROI path ('...\\roi\\31-60\\5.csv' -> 45.5). 20260921M8's
    folders are single numbers ('...\\roi\\45\\1.csv'), which look like band middles (45, 75, ..., 151): taken
    as the middle slice."""
    m = re.search(r"roi\\(\d+)-(\d+)\\", path)
    if m:
        return (int(m[1]) + int(m[2])) / 2
    m = re.search(r"roi\\(\d+)\\", path)
    return float(m[1]) if m else np.nan


def add_vessel_times(D, meta, cycles):
    """Time each vessel at its depth band within the stack, rather than at the stack midpoint."""
    c = cycles[["mouse", "dataset", "stack", "t_start_s", "t_end_s", "nframes"]]
    D = D.merge(c, on=["mouse", "dataset", "stack"], how="left")
    bc = meta.assign(bc=meta.path.map(band_center)).set_index(["mouse", "vessel_idx"]).bc
    D["band_center"] = bc.reindex(pd.MultiIndex.from_arrays([D.mouse, D.vessel])).to_numpy()
    frac = (D.band_center.clip(1, D.nframes) - 0.5) / D.nframes
    D["t_v"] = np.where(D.band_center.notna(), D.t_start_s + frac * (D.t_end_s - D.t_start_s), D.t)
    return D


def event_times(cycles, timing):
    """CO2 rise start and ~10% period (on/off) per session: the sensor for CO2 sessions; run boundaries + the
    CO2 sessions' median offsets for controls."""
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
        out.append(dict(mouse=m, rise_s=rise, on_s=on, off_s=off, source=src))
    return pd.DataFrame(out)


# ---------------------------------------------------------------- features


def first_run(t, mask, k=1):
    """Time of the first sample that starts a run of k consecutive True values (NaN if none)."""
    run = 0
    for i, x in enumerate(np.asarray(mask, bool)):
        run = run + 1 if x else 0
        if run == k:
            return t[i - k + 1]
    return np.nan


def response_model(t, A, d, tau1, tau2, T):
    """Rise toward A after the delayed CO2 start (t = d), and decay after the delayed CO2 off (t = T + d).
    t in s from the CO2 rise start; T = rise start to CO2 off. Returns relative diameter - 1."""
    t = np.asarray(t, float)
    g = np.where(t < d, 0.0, 1 - np.exp(-(t - d) / tau1))
    g_off = 1 - np.exp(-T / tau1)
    g = np.where(t >= T + d, g_off * np.exp(-(t - T - d) / tau2), g)
    return A * g


def fit_onset(t, y, T):
    """Fit response_model to y (relative diameter - 1); onset = time to FIT_FRAC of the fitted peak."""
    best = None
    for d0 in (0.0, 60.0, 150.0):
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                p, _ = curve_fit(
                    lambda tt, A, d, t1, t2: response_model(tt, A, d, t1, t2, T),
                    t,
                    y,
                    p0=[min(max(y.max(), 0.02), 1.9), d0, 60, 60],  # a single outlier can exceed the bound
                    bounds=([-0.5, -60, 5, 5], [2.0, T, 3000, 1500]),
                    maxfev=4000,
                )
        except RuntimeError:
            continue
        sse = np.sum((y - response_model(t, *p, T)) ** 2)
        if best is None or sse < best[1]:
            best = (p, sse)
    if best is None:
        return dict(fit_A=np.nan, fit_delay_s=np.nan, fit_tau_on_s=np.nan, fit_tau_off_s=np.nan, fit_peak=np.nan,
                    fit_r2=np.nan, onset_fit_s=np.nan)  # fmt: skip
    (A, d, t1, t2), sse = best
    peak = A * (1 - np.exp(-T / t1))
    onset = d - t1 * np.log(1 - FIT_FRAC * (1 - np.exp(-T / t1)))
    r2 = 1 - sse / np.sum((y - y.mean()) ** 2)
    return dict(
        fit_A=A, fit_delay_s=d, fit_tau_on_s=t1, fit_tau_off_s=t2, fit_peak=peak, fit_r2=r2, onset_fit_s=onset
    )


def vessel_features(g, rise, off):
    """Features of one vessel; g = its rows sorted by time. All times in s (onset/peak from the CO2 rise start,
    peak/recovery also from CO2 off)."""
    sd = g.base_sd_rel.iloc[0]
    t = g.t_v.to_numpy() - rise
    rel = g.rel.to_numpy()
    z = (rel - 1) / sd
    T = off - rise
    ok = ~np.isnan(rel)
    co2 = (t >= 0) & (t <= T)
    win = ok & (t >= 0) & (t <= T + PEAK_AFTER_OFF_S)
    ipk = np.flatnonzero(win)[np.argmax(rel[win])]
    after = ok & (t > t[ipk])
    f = dict(
        onset_z2_s=first_run(t[co2], z[co2] >= Z_THR, 1),
        onset_z2x2_s=first_run(t[co2], z[co2] >= Z_THR, 2),
        peak_rel=rel[ipk],
        peak_z=z[ipk],
        peak_t_s=t[ipk],
        peak_after_off_s=t[ipk] - T,
        recovery_after_off_s=first_run(t[after], z[after] < Z_THR, 1) - T,
        recovery2_after_off_s=first_run(t[after], z[after] < Z_THR, 2) - T,
    )
    f["dilated_s"] = f["recovery_after_off_s"] + T - f["onset_z2_s"]
    f.update(fit_onset(t[ok], rel[ok] - 1, T))
    f["fit_ok"] = bool(f["fit_peak"] >= Z_THR * sd)
    if not f["fit_ok"]:
        f["onset_fit_s"] = np.nan
    return f


def feature_table(D, events):
    ev = events.set_index("mouse")
    out = []
    for i, g in D.sort_values("t_v").groupby("id"):
        e = ev.loc[g.mouse.iloc[0]]
        out.append(
            dict(
                id=i,
                mouse=g.mouse.iloc[0],
                group=g.group.iloc[0],
                co2=bool(g.co2.iloc[0]),
                base_um=g.base_um.iloc[0],
                base_cv=g.base_sd_rel.iloc[0],
                band_center=g.band_center.iloc[0],
                **vessel_features(g, e.rise_s, e.off_s),
            )
        )
    return pd.DataFrame(out)


def detection_rates(F):
    """Fraction of vessels in which each definition finds a response (controls = false positives)."""
    r = F.assign(
        onset_z2=F.onset_z2_s.notna(), onset_z2x2=F.onset_z2x2_s.notna(), fit_ok=F.fit_ok, dilates=F.dilates
    )
    cols = ["onset_z2", "onset_z2x2", "fit_ok", "dilates"]
    out = r.groupby("group")[cols].mean().round(2)
    out.insert(0, "n_vessels", r.groupby("group").size())
    return out.reset_index()


def mouse_medians(F):
    """Medians over the vessels that respond (2 stacks >= 2 SD during CO2), per CO2 mouse."""
    R = F[F.co2 & F.onset_z2x2_s.notna()].copy()
    R.loc[R.mouse.isin(list(cc.ONSET_NOT_IMAGED)), ONSET_COLS] = np.nan
    cols = ["onset_z2_s", "onset_z2x2_s", "onset_fit_s", "peak_rel", "peak_z", "peak_after_off_s",
            "recovery_after_off_s", "recovery2_after_off_s", "dilated_s"]  # fmt: skip
    out = R.groupby(["group", "mouse"])[cols].median().round(2)
    out.insert(0, "n_resp", R.groupby(["group", "mouse"]).size())
    out.insert(0, "n_vessels", F[F.co2].groupby(["group", "mouse"]).size())
    return out.reset_index()


ONSET_COLS = ["onset_z2_s", "onset_z2x2_s", "onset_fit_s", "dilated_s"]


def normalization_table(F):
    """How the two scales relate to baseline diameter and baseline noise (Spearman, CO2 vessels)."""
    C = F[F.co2]
    rows = []
    for col in ["peak_rel", "peak_z"]:
        for by in ["base_um", "base_cv"]:
            r, p = spearmanr(C[col], C[by])
            rows.append(dict(measure=col, against=by, spearman_r=round(r, 2), p=round(p, 4), n=len(C)))
    r, p = spearmanr(C.base_um, C.base_cv)
    rows.append(dict(measure="base_cv", against="base_um", spearman_r=round(r, 2), p=round(p, 4), n=len(C)))
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- constriction at matched times


def matched_bins(D, events):
    ev = events.set_index("mouse")
    d = D.assign(after_off=D.t_v - D.mouse.map(ev.off_s))
    d = d[(d.after_off >= 0) & d.rel.notna()].copy()
    d["z"] = (d.rel - 1) / d.base_sd_rel
    d["bin"] = (d.after_off // BIN_S).astype(int)
    v = d.groupby(["anes", "mouse", "co2", "id", "bin"])[["rel", "z"]].mean().reset_index()
    return v[v.bin < 5]  # bins with every session covered (~10 min of recovery)


def constriction_table(V):
    """Per anesthesia group: CO2 - control per bin, mixed model with a random intercept per mouse."""
    out = []
    L = V[V.anes.isin(["light", "deep"])].assign(co2=lambda x: x.co2.astype(int))
    for (anes, b), g in L.groupby(["anes", "bin"], sort=False):
        n = g.groupby("co2").mouse.nunique()
        row = dict(
            anes=anes,
            bin=f"{b * BIN_S // 60}-{(b + 1) * BIN_S // 60} min",
            n_co2_mice=n.get(1, 0),
            n_ctrl_mice=n.get(0, 0),
        )
        for y in ["rel", "z"]:
            mm = g.groupby(["mouse", "co2"])[y].median().reset_index()
            row[f"{y}_co2_mice"] = round(mm[mm.co2 == 1][y].median(), 3)
            row[f"{y}_ctrl_mice"] = round(mm[mm.co2 == 0][y].median(), 3)
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                fit = smf.mixedlm(f"{y} ~ co2", g, groups=g["mouse"]).fit(reml=True)
            lo, hi = fit.conf_int().loc["co2"]
            row[f"{y}_diff"], row[f"{y}_ci_lo"], row[f"{y}_ci_hi"] = (
                round(x, 3) for x in (fit.params["co2"], lo, hi)
            )
            row[f"{y}_p"] = round(fit.pvalues["co2"], 3)
        out.append(row)
    return pd.DataFrame(out)


# ---------------------------------------------------------------- figures


def plot_group_traces(D, events, fig_dir):
    """Mean over mice (each mouse = median over its capillaries) on both scales, aligned to the CO2 rise start."""
    ev = events.set_index("mouse")
    d = D.assign(t_on=D.t_v - D.mouse.map(ev.rise_s), z=(D.rel - 1) / D.base_sd_rel)
    d["tb"] = (d.t_on // 45) * 45 + 22.5  # ~2 stacks per bin
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.4), sharex=True)
    for ax, y, lab, ref in (
        (axs[0], "rel", "diameter / baseline mean", 1),
        (axs[1], "z", "z-score (baseline SDs)", 0),
    ):
        for anes, ls in (("light", "-"), ("deep", "--")):
            for co2, col, name in ((True, CO2_C, "CO2"), (False, CTRL_C, "control")):
                s = d[(d.anes == anes) & (d.co2 == co2)]
                if s.empty:
                    continue
                m = s.groupby(["mouse", "tb"])[y].median().groupby("tb")
                mu, se, n = m.mean(), m.sem(), m.size()
                ax.plot(mu.index / 60, mu, color=col, lw=2, ls=ls, label=f"{anes} KX {name} ({n.max()} mice)")
                ax.fill_between(mu.index / 60, mu - se, mu + se, color=col, alpha=0.15, lw=0)
        ax.axvspan(ev.on_s.sub(ev.rise_s).median() / 60, ev.off_s.sub(ev.rise_s).median() / 60, color="#efefef",
                   zorder=0, lw=0)  # fmt: skip
        ax.axvline(0, color=cc.TEXT, lw=1, ls=":")
        ax.axhline(ref, color=cc.TEXT2, lw=0.8, ls=":")
        if y == "z":
            ax.axhline(Z_THR, color=cc.TEXT2, lw=0.8, ls="--")
        ax.set_ylabel(lab)
        ax.set_xlabel("time from CO2 rise start (min)")
    axs[0].legend(frameon=False, fontsize=8, loc="upper right")
    axs[0].set_title("Relative diameter", loc="left", fontsize=9, color=cc.TEXT)
    axs[1].set_title("z-score (dashed: z = 2)", loc="left", fontsize=9, color=cc.TEXT)
    fig.text(0.01, -0.04, "Line: mean over mice of each mouse's median capillary; band: ± SEM over mice. Dotted: CO2 rise start "
             "(sensor leaves room air); grey: CO2 sensor ≥ 9% (median times over CO2 sessions).",
             fontsize=8, color=cc.TEXT2)  # fmt: skip
    cc._save(fig, fig_dir, "features_group_traces")


def plot_normalization(F, fig_dir):
    C = F[F.co2]
    fig, axs = plt.subplots(1, 3, figsize=(11, 3.2))
    for ax, (x, y, xl, yl) in zip(
        axs,
        [
            ("base_um", "peak_rel", "baseline diameter (µm)", "peak (× baseline)"),
            ("base_um", "peak_z", "baseline diameter (µm)", "peak (z-score)"),
            ("base_cv", "peak_z", "baseline noise (SD / mean)", "peak (z-score)"),
        ],
    ):
        ax.scatter(C[x], C[y], s=14, color=CO2_C, alpha=0.6, edgecolor="white", linewidth=0.5)
        r, p = spearmanr(C[x], C[y])
        ax.set_title(f"Spearman r = {r:.2f}", loc="left", fontsize=9, color=cc.TEXT)
        ax.set_xlabel(xl)
        ax.set_ylabel(yl)
    fig.text(0.01, -0.06, f"Capillaries in CO2 sessions (n = {len(C)}); peak = maximum from CO2 on to 2 min after off.",
             fontsize=8, color=cc.TEXT2)  # fmt: skip
    fig.tight_layout()
    cc._save(fig, fig_dir, "features_normalization")


def plot_example_fits(D, F, events, fig_dir):
    """Six CO2 vessels across the range of fitted peak size, with the threshold and fitted onsets marked."""
    ev = events.set_index("mouse")
    C = F[F.co2].sort_values("fit_peak").reset_index(drop=True)
    pick = C.iloc[np.linspace(0, len(C) - 1, 6).round().astype(int)]
    fig, axs = plt.subplots(2, 3, figsize=(11, 5), sharex=True)
    for ax, f in zip(axs.flat, pick.itertuples()):
        g = D[D.id == f.id].sort_values("t_v")
        rise, on, off = ev.loc[f.mouse, ["rise_s", "on_s", "off_s"]]
        t = g.t_v - rise
        sd = g.base_sd_rel.iloc[0]
        ax.axvspan((on - rise) / 60, (off - rise) / 60, color="#efefef", lw=0, zorder=0)
        ax.axhline(1 + Z_THR * sd, color=cc.TEXT2, lw=0.8, ls="--")
        ax.plot(t / 60, g.rel, "o", ms=3, color="#9c9c9c")
        tt = np.linspace(t.min(), t.max(), 400)
        if np.isfinite(f.fit_A):
            ax.plot(tt / 60, 1 + response_model(tt, f.fit_A, f.fit_delay_s, f.fit_tau_on_s, f.fit_tau_off_s, off - rise),
                    color=CO2_C, lw=2)  # fmt: skip
        for x, ls in ((f.onset_z2_s, ":"), (f.onset_fit_s, "-")):
            if np.isfinite(x):
                ax.axvline(x / 60, color=cc.TEXT, lw=1, ls=ls)
        ax.set_title(
            f"{f.id} · fit {'accepted' if f.fit_ok else 'rejected'}", loc="left", fontsize=8, color=cc.TEXT
        )
    for ax in axs[1]:
        ax.set_xlabel("time from CO2 rise start (min)")
    for ax in axs[:, 0]:
        ax.set_ylabel("diameter / baseline mean")
    fig.text(0.01, -0.03, "Dots: data; blue: model fit; dashed: baseline + 2 SD; dotted line: first z ≥ 2 stack; "
             "solid line: fitted onset (10% of fitted peak); grey: CO2 sensor ≥ 9%; time 0 = CO2 rise start.", fontsize=8, color=cc.TEXT2)  # fmt: skip
    fig.tight_layout()
    cc._save(fig, fig_dir, "features_example_fits")


def plot_constriction(K, fig_dir):
    groups = list(dict.fromkeys(K.anes))
    fig, axs = plt.subplots(len(groups), 2, figsize=(9, 2.8 * len(groups)), squeeze=False, sharey="col")
    for row, anes in zip(axs, groups):
        k = K[K.anes == anes].reset_index(drop=True)
        x = np.arange(len(k))
        for ax, y, lab in (
            (row[0], "rel", "CO2 − control (× baseline)"),
            (row[1], "z", "CO2 − control (z-score)"),
        ):
            ax.errorbar(x, k[f"{y}_diff"], yerr=[k[f"{y}_diff"] - k[f"{y}_ci_lo"], k[f"{y}_ci_hi"] - k[f"{y}_diff"]],
                        fmt="o", color=CO2_C, ms=6, capsize=0, lw=2)  # fmt: skip
            ax.axhline(0, color=cc.TEXT2, lw=0.8, ls=":")
            ax.set_xticks(x, k.bin)
            ax.set_ylabel(lab)
            ax.set_title(f"{anes} KX: {k.n_co2_mice.iloc[0]} CO2 vs. {k.n_ctrl_mice.iloc[0]} control mice", loc="left",
                         fontsize=9, color=cc.TEXT)  # fmt: skip
    for ax in axs[-1]:
        ax.set_xlabel("time after CO2 off")
    fig.text(0.01, -0.03, "Mixed model with a random intercept per mouse; bars = 95% CI. Below 0 = narrower than controls.",
             fontsize=8, color=cc.TEXT2)  # fmt: skip
    fig.tight_layout()
    cc._save(fig, fig_dir, "features_constriction")


# ---------------------------------------------------------------- main


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument(
        "--export", default=cc.DEFAULT_EXPORT, type=cc.Path, help="folder written by export_mat.m"
    )
    ap.add_argument("--dataset", default="", help="write to results/NAME and figures/NAME")
    a = ap.parse_args()
    res_dir, fig_dir = cc.ROOT / "results" / a.dataset, cc.ROOT / "figures" / a.dataset
    res_dir.mkdir(parents=True, exist_ok=True)
    fig_dir.mkdir(parents=True, exist_ok=True)
    cc._style()

    mice, meta, cycles = cc.load_exports(a.export)
    D, _ = cc.build_long(meta, cycles, mice, a.export)
    D = cc.add_relative(D)
    D = D[D.base_um <= cc.MAX_CAPILLARY_UM]
    D = add_vessel_times(D, meta, cycles)
    events = event_times(cycles, cc.timing_table(cycles, a.export))
    events = events[events.mouse.isin(D.mouse.unique())].reset_index(drop=True)
    F = feature_table(D, events)
    F = F.merge(cc.vessel_table(D)[["id", "dilates"]], on="id")
    R, M, N = detection_rates(F), mouse_medians(F), normalization_table(F)
    K = constriction_table(matched_bins(D, events))

    F.to_csv(res_dir / "vessel_features.csv", index=False)
    K.to_csv(res_dir / "constriction_matched.csv", index=False)

    def block(title, df):
        return f"\n## {title}\n\n{df.to_string(index=False)}\n"

    s = ["# features.py summary (capillaries only; definitions in the module docstring)\n"]
    s.append(
        f"Threshold z >= {Z_THR}; fitted onset = {FIT_FRAC:.0%} of fitted peak; peak window = CO2 on to off + {PEAK_AFTER_OFF_S} s"
    )
    s.append(
        block(
            "CO2 times used (s from first baseline frame; pseudo = controls): rise = climb from room air starts "
            "(onsets are timed from it); on / off = first / last reading >= 9%",
            events.round(1),
        )
    )
    s.append(
        block("Fraction of vessels in which each definition finds a response (controls = false positives)", R)
    )
    s.append(
        block(
            "Per CO2 mouse: medians over responding vessels (2 stacks >= 2 SD during CO2); onsets blank where the "
            f"onset was not imaged: {list(cc.ONSET_NOT_IMAGED)}",
            M,
        )
    )
    s.append(block("Normalization: Spearman correlations, CO2-session capillaries", N))
    s.append(
        block(
            "Constriction at matched times, per anesthesia group (CO2 - control; mixed model, mouse intercept)",
            K,
        )
    )
    (res_dir / "features_summary.txt").write_text("\n".join(s))

    plot_group_traces(D, events, fig_dir)
    plot_normalization(F, fig_dir)
    plot_example_fits(D, F, events, fig_dir)
    plot_constriction(K, fig_dir)
    print(f"Wrote {res_dir} and {fig_dir}")


if __name__ == "__main__":
    main()
