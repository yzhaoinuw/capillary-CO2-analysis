"""The per-vessel CO2 response features, as decided on 2026-12-13, and the checks behind each decision.

Write-up: reports/2026-12-13_feature_definitions.md. `vessel_features` is the definition every later analysis
uses. `main` runs it next to Mike's literal proposals on Qinwen's data and writes the numbers the report quotes
(results/feature_definitions.txt) and its example figure.

All rules count rows (one row = one z-stack, ~22 s for Qinwen and slower for the other imagers), so they apply
to any imager's data once each row has a time. For one vessel:

- baseline: its rows before CO2 (Qinwen: the 13 baseline-run stacks); rel = diameter / baseline mean,
  z = (rel - 1) / baseline SD of rel. z is used only to decide whether and when; sizes are in rel.
- onset: first of 2 rows in a row with z >= 2, from the CO2 rise start to CO2 off; timed from the rise start.
  A vessel with an onset "responds". The timing features below are given for responding vessels only.
- peak (size, time): the highest 3-row running mean of rel, from the rise start to 2 min after CO2 off; its time
  from the rise start. The size is given for every vessel.
- recovery: first of 2 rows in a row with z < 2 after the peak; timed from CO2 off (negative = during CO2).
- time dilated: recovery - onset.
- undershoot (size, time): the lowest 3-row running mean of rel from CO2 off to 10 min after it; its time from
  CO2 off. Given for every vessel, controls included: it is only meaningful against controls at the same times.

Reference times: CO2 rise start / off come from the sensor for Qinwen's CO2 sessions (capillary_co2.co2_timing)
and are "pseudo" times for controls (features.event_times).

Usage: python feature_definitions.py [--export DIR] [--others DIR]
"""

import argparse

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import capillary_co2 as cc
import features as fx

Z_THR = 2.0  # Mike: dilated = above baseline + 2 SD
N_ROWS = 2  # rows in a row needed for onset and recovery
SMOOTH_ROWS = 3  # running mean for peak and undershoot sizes
PEAK_AFTER_OFF_S = 120  # the peak is searched up to this long after CO2 off
UNDERSHOOT_WINDOW_S = 600  # the undershoot is searched this long after CO2 off
EXAMPLES = ("20260902M6_v12", "20260902M7_v10")  # vessels in the example figure: CO2, control
CO2_C, CTRL_C = fx.CO2_C, fx.CTRL_C


def running_mean(x, k=SMOOTH_ROWS):
    """Centred k-row running mean; NaN where the window is incomplete."""
    return pd.Series(np.asarray(x, float)).rolling(k, center=True, min_periods=k).mean().to_numpy()


def _extreme(t, s, lo, hi, fn):
    m = (t >= lo) & (t <= hi) & ~np.isnan(s)
    if not m.any():
        return np.nan, np.nan
    i = np.flatnonzero(m)[fn(s[m])]
    return s[i], t[i]


def vessel_features(t, rel, sd, rise, off):
    """Features of one vessel. t: row times (s), rel: diameter / baseline mean, sd: baseline SD of rel,
    rise / off: CO2 rise start and CO2 off (s, same clock as t)."""
    ok = ~np.isnan(rel)
    t, rel = np.asarray(t, float)[ok], np.asarray(rel, float)[ok]
    z, sm = (rel - 1) / sd, running_mean(rel)
    co2 = (t >= rise) & (t <= off)
    onset = fx.first_run(t[co2], z[co2] >= Z_THR, N_ROWS)
    peak, t_peak = _extreme(t, sm, rise, off + PEAK_AFTER_OFF_S, np.argmax)
    under, t_under = _extreme(t, sm, off, off + UNDERSHOOT_WINDOW_S, np.argmin)
    after = t > t_peak
    recovery = fx.first_run(t[after], z[after] < Z_THR, N_ROWS)
    responds = bool(np.isfinite(onset))
    f = dict(
        responds=responds,
        onset_s=onset - rise,
        peak_rel=peak,
        peak_t_s=t_peak - rise if responds else np.nan,
        recovery_s=recovery - off if responds else np.nan,
        undershoot_rel=under,
        undershoot_t_s=t_under - off,
    )
    f["dilated_s"] = recovery - onset if responds else np.nan
    return f


def literal_features(t, rel, sd, rise, off):
    """Mike's proposals as written (2026-12-09): single rows at 2 SD, the raw maximum."""
    ok = ~np.isnan(rel)
    t, rel = np.asarray(t, float)[ok], np.asarray(rel, float)[ok]
    z = (rel - 1) / sd
    co2 = (t >= rise) & (t <= off)
    peak, t_peak = _extreme(t, rel, rise, off + PEAK_AFTER_OFF_S, np.argmax)
    after = t > t_peak
    post = (t >= off) & (t <= off + UNDERSHOOT_WINDOW_S)
    return dict(
        onset1_s=fx.first_run(t[co2], z[co2] >= Z_THR, 1) - rise,
        peak_raw=peak,
        peak_raw_z=(peak - 1) / sd,
        recovery1_s=fx.first_run(t[after], z[after] < Z_THR, 1) - off,
        under_cross=bool(np.isfinite(fx.first_run(t[post], z[post] <= -Z_THR, N_ROWS))),
        z_end_co2=np.median(z[(t > off - 90) & (t <= off)]),
    )


def feature_table(D, events):
    ev = events.set_index("mouse")
    out = []
    for i, g in D.sort_values("t_v").groupby("id"):
        e, sd = ev.loc[g.mouse.iloc[0]], g.base_sd_rel.iloc[0]
        args = (g.t_v.to_numpy(), g.rel.to_numpy(), sd, e.rise_s, e.off_s)
        out.append(
            dict(
                id=i,
                mouse=g.mouse.iloc[0],
                group=g.group.iloc[0],
                co2=bool(g.co2.iloc[0]),
                base_cv=sd,
                **vessel_features(*args),
                **literal_features(*args),
            )
        )
    return pd.DataFrame(out)


# ---------------------------------------------------------------- the checks the report quotes


def onset_check(F):
    """Share of vessels with an onset: single row (Mike) vs. 2 rows in a row (ours). Controls = false alarms."""
    r = F.assign(one_row=F.onset1_s.notna(), two_rows=F.responds)
    out = r.groupby("group")[["one_row", "two_rows"]].mean().round(2)
    out.insert(0, "vessels", r.groupby("group").size())
    return out.reset_index()


def peak_check(F):
    """Control vessels have no response, so their 'peak' is noise: raw maximum vs. 3-row running mean, by noise."""
    C = F[~F.co2].assign(
        noise=lambda x: pd.qcut(x.base_cv, 3, labels=["quietest third", "middle", "noisiest"])
    )
    out = C.groupby("noise", observed=True).agg(
        vessels=("id", "size"),
        baseline_sd=("base_cv", "median"),
        raw_max=("peak_raw", "median"),
        running_mean_max=("peak_rel", "median"),
    )
    return out.round(3).reset_index()


def recovery_check(F):
    """Responding vessels still above 2 SD over the last 90 s of CO2, but 'recovered' before CO2 off."""
    R = F[F.co2 & F.responds]
    still = R.z_end_co2 >= Z_THR
    per_mouse = R.groupby("mouse")[["recovery1_s", "recovery_s"]].median().round(0)
    early = pd.DataFrame(
        dict(
            responding=[len(R)],
            still_dilated_at_off=[int(still.sum())],
            early_one_row=[int((still & (R.recovery1_s < 0)).sum())],
            early_two_rows=[int((still & (R.recovery_s < 0)).sum())],
        )
    )
    return early, per_mouse.reset_index()


def scale_check(F, others):
    """Baseline noise (SD / mean over the pre-CO2 rows) per imager; z = (rel - 1) / this noise."""
    rows = [dict(imager="Qinwen", rows=13, sd=v) for v in F.base_cv]
    if others is not None and others.exists():
        mice = pd.read_csv(others / "_mice.csv")
        imager = {f.replace(".mat", "").replace(" ", "_"): im for f, im in zip(mice.file, mice.imager)}
        for p in sorted(others.glob("*__v*.csv")):
            x = pd.read_csv(p)
            lab, d = x.Var1.astype(str).str.upper(), x.filter(like="Mean").iloc[:, 0]
            if (lab == "AIR").all():
                continue
            b = d.iloc[: np.flatnonzero(lab != "AIR")[0]].dropna()  # air rows before the first CO2 row
            if len(b) >= 5 and b.mean() <= cc.MAX_CAPILLARY_UM:
                rows.append(dict(imager=imager[p.name.split("__m")[0]], rows=len(b), sd=b.std() / b.mean()))
    S = pd.DataFrame(rows).groupby("imager", sort=False)
    out = S.agg(capillaries=("sd", "size"), baseline_rows=("rows", "median"), baseline_sd=("sd", "median"))
    out["sd_q1"], out["sd_q3"] = S.sd.quantile(0.25), S.sd.quantile(0.75)
    return out.round(3).reset_index()


def undershoot_check(F):
    """Undershoot size (lowest 3-row mean after CO2 off) and a crossing rule (2 rows at z <= -2), CO2 vs. control."""
    g = F.groupby("group")
    m = F.groupby(["group", "mouse"]).undershoot_rel.median().groupby("group")
    out = pd.DataFrame(
        dict(
            vessels=g.size(),
            undershoot_median=g.undershoot_rel.median(),
            mouse_median_min=m.min(),
            mouse_median_max=m.max(),
            time_median_s=g.undershoot_t_s.median(),
            crosses_minus_2sd=g.under_cross.mean(),
        )
    )
    return out.round(3).reset_index()


def mouse_medians(F):
    """Per CO2 mouse: the chosen features, medians over vessels (timing over responding vessels)."""
    C = F[F.co2].copy()
    C.loc[C.mouse.isin(list(cc.ONSET_NOT_IMAGED)), ["onset_s", "dilated_s"]] = np.nan  # onset not imaged
    cols = ["onset_s", "peak_t_s", "recovery_s", "dilated_s"]
    out = C[C.responds].groupby(["group", "mouse"])[cols].median()
    out = out.join(C.groupby(["group", "mouse"])[["peak_rel", "undershoot_rel", "undershoot_t_s"]].median())
    out.insert(0, "responding", C.groupby(["group", "mouse"]).responds.sum())
    out.insert(0, "vessels", C.groupby(["group", "mouse"]).size())
    return out.round(3).reset_index()


# ---------------------------------------------------------------- figure


def plot_examples(D, F, events, fig_dir):
    """One CO2 and one control vessel with every feature marked."""
    ev = events.set_index("mouse")
    fig, axs = plt.subplots(1, 2, figsize=(11, 3.6), sharey=True)
    for ax, vid, col in zip(axs, EXAMPLES, (CO2_C, CTRL_C)):
        g = D[D.id == vid].sort_values("t_v").dropna(subset=["rel"])
        f = F.set_index("id").loc[vid]
        rise, on, off = ev.loc[f.mouse, ["rise_s", "on_s", "off_s"]]
        t, sd = (g.t_v.to_numpy() - rise) / 60, g.base_sd_rel.iloc[0]
        ax.axvspan((on - rise) / 60, (off - rise) / 60, color="#efefef", lw=0, zorder=0)
        ax.axvline(0, color=cc.TEXT2, lw=0.8, ls=":")
        ax.axhline(1 + Z_THR * sd, color=cc.TEXT2, lw=0.8, ls="--")
        ax.axhline(1, color=cc.TEXT2, lw=0.6)
        ax.plot(t, g.rel, "o", ms=3, color="#9c9c9c")
        ax.plot(t, running_mean(g.rel.to_numpy()), color=col, lw=1.6)
        t_off = (off - rise) / 60
        if f.responds:
            ax.axvline(f.onset_s / 60, color=cc.TEXT, lw=1)
            ax.text(f.onset_s / 60, ax.get_ylim()[1], " onset", va="top", fontsize=8, color=cc.TEXT)
            if np.isfinite(f.recovery_s):
                x = t_off + f.recovery_s / 60
                ax.axvline(x, color=cc.TEXT, lw=1)
                ax.text(x, ax.get_ylim()[1], " recovered", va="top", fontsize=8, color=cc.TEXT)
                y = ax.get_ylim()[0] + 0.03 * np.diff(ax.get_ylim())[0]
                ax.annotate(
                    "", (f.onset_s / 60, y), (x, y), arrowprops=dict(arrowstyle="<->", color=cc.TEXT, lw=0.8)
                )
                ax.text(
                    (f.onset_s / 60 + x) / 2,
                    y,
                    "time dilated",
                    ha="center",
                    va="bottom",
                    fontsize=8,
                    color=cc.TEXT,
                )
            ax.plot(f.peak_t_s / 60, f.peak_rel, "v", color=cc.TEXT, ms=7)
            ax.annotate(
                f"peak {f.peak_rel - 1:+.0%}",
                (f.peak_t_s / 60, f.peak_rel),
                (6, 4),
                textcoords="offset points",
                fontsize=8,
                color=cc.TEXT,
            )
        else:
            ax.text(
                0.02,
                0.95,
                f"no onset (does not respond); highest 3-row mean {f.peak_rel - 1:+.0%}",
                transform=ax.transAxes,
                va="top",
                fontsize=8,
                color=cc.TEXT,
            )
        x_u = t_off + f.undershoot_t_s / 60
        ax.plot(x_u, f.undershoot_rel, "^", color=cc.TEXT, ms=7)
        ax.annotate(
            f"undershoot {f.undershoot_rel - 1:+.0%}",
            (x_u, f.undershoot_rel),
            (6, -10),
            textcoords="offset points",
            fontsize=8,
            color=cc.TEXT,
        )
        kind = "CO2 session" if f.co2 else "control session (no CO2; times matched to the CO2 sessions)"
        ax.set_title(f"{vid} · {kind}", loc="left", fontsize=8, color=cc.TEXT)
        ax.set_xlabel("time from CO2 rise start (min)")
    axs[0].set_ylabel("diameter / baseline mean")
    fig.text(
        0.01,
        -0.04,
        "Dots: each z-stack; line: 3-stack running mean; dashed: baseline + 2 SD; dotted: CO2 rise "
        "start; grey: CO2 sensor ≥ 9% (CO2 on to CO2 off).",
        fontsize=8,
        color=cc.TEXT2,
    )
    fig.tight_layout()
    cc._save(fig, fig_dir, "feature_definitions_example")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument(
        "--export", default=cc.DEFAULT_EXPORT, type=cc.Path, help="Qinwen's export (export_mat.m)"
    )
    ap.add_argument(
        "--others",
        default=cc.ROOT / "data" / "export_others",
        type=cc.Path,
        help="the other imagers' export, for the baseline-noise check only",
    )
    a = ap.parse_args()
    res_dir, fig_dir = cc.ROOT / "results", cc.ROOT / "figures"
    cc._style()

    mice, meta, cycles = cc.load_exports(a.export)
    D, _ = cc.build_long(meta, cycles, mice, a.export)
    D = cc.add_relative(D)
    D = D[D.base_um <= cc.MAX_CAPILLARY_UM]
    D = fx.add_vessel_times(D, meta, cycles)
    events = fx.event_times(cycles, cc.timing_table(cycles, a.export))
    events = events[events.mouse.isin(D.mouse.unique())].reset_index(drop=True)
    F = feature_table(D, events)
    early, rec_mice = recovery_check(F)

    def block(title, df):
        return f"\n## {title}\n\n{df.to_string(index=False)}\n"

    s = [
        "# feature_definitions.py summary (Qinwen's capillaries; definitions in the module docstring)\n",
        block("Onset: share of vessels with an onset (controls = false alarms)", onset_check(F)),
        block(
            "Peak: control vessels by baseline noise, median 'peak' (no response, so noise)", peak_check(F)
        ),
        block("Recovery: responding CO2 vessels 'recovered' before CO2 off while still dilated", early),
        block("Recovery per mouse, median s after CO2 off: one row (Mike) vs. two rows (ours)", rec_mice),
        block("Scale: baseline noise (SD / mean) per imager, capillaries", scale_check(F, a.others)),
        block(
            "Undershoot: lowest 3-row mean in the 10 min after CO2 off; crossing rule = 2 rows at z <= -2",
            undershoot_check(F),
        ),
        block(
            "The chosen features per CO2 mouse (medians; timing over responding vessels)", mouse_medians(F)
        ),
    ]
    (res_dir / "feature_definitions.txt").write_text("\n".join(s))
    plot_examples(D, F, events, fig_dir)
    print(
        f"Wrote {res_dir / 'feature_definitions.txt'} and {fig_dir / 'feature_definitions_example'}.png/.pdf"
    )


if __name__ == "__main__":
    main()
