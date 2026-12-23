"""The per-vessel CO2 response features, as decided on 2026-12-13, and the checks behind each decision.

Write-up: reports/feature_definitions.md. `vessel_features` is the definition every later analysis
uses. `main` runs it next to Mike's literal proposals on Qinwen's data and writes the numbers the report quotes
(results/feature_definitions.txt) and its example figure.

All rules count rows (one row = one z-stack, ~22 s for Qinwen and slower for the other imagers), so they apply
to any imager's data once each row has a time. For one vessel:

- baseline: its rows before CO2 (Qinwen: the 13 baseline-run stacks); rel = diameter / baseline mean;
  sm = 3-row running mean of rel.
- dilation line: the highest sm within the baseline (Mike, 2026-12-22). "Dilated" = sm above this line.
- onset: the first sm above the line, between the CO2 rise start and the nose cone coming off (the CO2
  recording's last frame); timed from the rise start.
  A vessel with an onset "responds". The timing features below are given for responding vessels only.
- peak (size, time): the highest sm from the rise start to 2 min after the cone comes off; its time from the
  rise start.
  The size is given for every vessel.
- recovery: the first sm back at or below the line after the peak; timed from the start of the recovery recording
  (Qinwen, 2026-12-22; negative = during CO2).
- time dilated: recovery - onset.
- undershoot (size, time): the lowest sm in the first 10 min of the recovery recording; its time from that start.
  Given for every vessel, controls included: it is only meaningful against controls at the same times.

responds_2sd is the previous onset rule (2 rows in a row >= 2 baseline SDs), kept as a stricter check.

Reference times: the CO2 rise start comes from the sensor for Qinwen's CO2 sessions (capillary_co2.co2_timing)
and is a "pseudo" time for controls (capillary_co2.event_times). The nose cone coming off and the recovery
recording's start are on the frame clock for every session. The sensor's own CO2 off is not used as the end of
the CO2 the mouse breathed: the cone is already off by then (reports/feature_definitions.md).

Usage: python feature_definitions.py [--export DIR] [--others DIR]
"""

import argparse

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import capillary_co2 as cc
import features as fx

Z_THR = 2.0  # the previous onset rule and the undershoot crossing check: 2 baseline SDs ...
N_ROWS = 2  # ... for this many rows in a row
SMOOTH_ROWS = 3  # running mean for every feature
PEAK_AFTER_OFF_S = 120  # the peak is searched up to this long after the nose cone comes off
UNDERSHOOT_WINDOW_S = 600  # the undershoot is searched this long into the recovery recording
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


def dilation_line(rel, base):
    """The highest running mean that lies wholly within the baseline rows (base = mask); rel must hold no NaN."""
    m = running_mean(np.asarray(rel, float)[base])
    return np.nanmax(m) if np.isfinite(m).any() else np.nan


def vessel_features(t, rel, base, rise, end, rec):
    """Features of one vessel. t: row times (s), rel: diameter / baseline mean, base: mask of the baseline rows,
    rise: the CO2 rise start, end: where the mouse stops breathing CO2 (the nose cone coming off, events.cone_s),
    rec: start of the recovery recording (s, same clock as t)."""
    ok = ~np.isnan(rel)
    t, rel, base = np.asarray(t, float)[ok], np.asarray(rel, float)[ok], np.asarray(base, bool)[ok]
    sm, line = running_mean(rel), dilation_line(rel, base)
    co2 = (t >= rise) & (t <= end)
    onset = fx.first_run(t[co2], sm[co2] > line)
    peak, t_peak = _extreme(t, sm, rise, end + PEAK_AFTER_OFF_S, np.argmax)
    under, t_under = _extreme(t, sm, rec, rec + UNDERSHOOT_WINDOW_S, np.argmin)
    after = t > t_peak
    recovery = fx.first_run(t[after], sm[after] <= line)
    two_sd = 1 + Z_THR * np.std(rel[base], ddof=1)
    responds = bool(np.isfinite(onset))
    return dict(
        responds=responds,
        responds_2sd=bool(np.isfinite(fx.first_run(t[co2], rel[co2] >= two_sd, N_ROWS))),
        line_rel=line,
        onset_s=onset - rise,
        peak_rel=peak,
        peak_t_s=t_peak - rise if responds else np.nan,
        recovery_s=recovery - rec if responds else np.nan,
        dilated_s=recovery - onset if responds else np.nan,
        undershoot_rel=under,
        undershoot_t_s=t_under - rec,
    )


def onset_rules(t, rel, base, rise, end):
    """Onset (s from the rise start) under each rule considered, for the comparison in the report."""
    ok = ~np.isnan(rel)
    t, rel, base = np.asarray(t, float)[ok], np.asarray(rel, float)[ok], np.asarray(base, bool)[ok]
    sm, line = running_mean(rel), dilation_line(rel, base)
    sd, c = np.std(rel[base], ddof=1), (t >= rise) & (t <= end)
    rules = {
        "chosen": (sm > line, 1),
        "chosen, 2 in a row": (sm > line, 2),
        "single stack above the line": (rel > line, 1),
        "single stack above the highest baseline stack": (rel > rel[base].max(), 1),
        "3-stack mean above 2 SD": (sm > 1 + Z_THR * sd, 1),
        "2 stacks in a row above 2 SD": (rel >= 1 + Z_THR * sd, 2),
        "1 stack above 2 SD": (rel >= 1 + Z_THR * sd, 1),
    }
    return {k: fx.first_run(t[c], m[c], n) - rise for k, (m, n) in rules.items()}


def literal_features(t, rel, sd, rise, off):
    """Mike's proposals as written (2026-12-09): single rows at 2 SD, the raw maximum."""
    ok = ~np.isnan(rel)
    t, rel = np.asarray(t, float)[ok], np.asarray(rel, float)[ok]
    z = (rel - 1) / sd
    peak, _ = _extreme(t, rel, rise, off + PEAK_AFTER_OFF_S, np.argmax)
    post = (t >= off) & (t <= off + UNDERSHOOT_WINDOW_S)
    return dict(
        peak_raw=peak,
        peak_raw_z=(peak - 1) / sd,
        under_cross=bool(np.isfinite(fx.first_run(t[post], z[post] <= -Z_THR, N_ROWS))),
    )


def feature_table(D, events):
    ev = events.set_index("mouse")
    out = []
    for i, g in D.sort_values("t_v").groupby("id"):
        e, sd = ev.loc[g.mouse.iloc[0]], g.base_sd_rel.iloc[0]
        t, rel, base = g.t_v.to_numpy(), g.rel.to_numpy(), g.dataset.to_numpy() == 1
        out.append(
            dict(
                id=i,
                mouse=g.mouse.iloc[0],
                group=g.group.iloc[0],
                co2=bool(g.co2.iloc[0]),
                base_cv=sd,
                **vessel_features(t, rel, base, e.rise_s, e.cone_s, e.rec_s),
                **literal_features(t, rel, sd, e.rise_s, e.off_s),
            )
        )
    return pd.DataFrame(out)


# ---------------------------------------------------------------- the checks the report quotes


def onset_check(D, events):
    """Each onset rule: share of vessels with an onset per group (controls = false alarms), and the median onset over
    the CO2 mice (each mouse: median over its vessels with an onset)."""
    ev, rows = events.set_index("mouse"), []
    for _, g in D.sort_values("t_v").groupby("id"):
        e, m = ev.loc[g.mouse.iloc[0]], g.mouse.iloc[0]
        r = onset_rules(g.t_v.to_numpy(), g.rel.to_numpy(), g.dataset.to_numpy() == 1, e.rise_s, e.cone_s)
        rows += [dict(group=g.group.iloc[0], mouse=m, rule=k, onset=v) for k, v in r.items()]
    R = pd.DataFrame(rows)
    share = R.groupby(["rule", "group"], sort=False).onset.apply(lambda x: x.notna().mean()).unstack()
    timed = R[R.group.str.endswith("CO2") & ~R.mouse.isin(list(cc.ONSET_NOT_IMAGED))]
    onset = (
        timed.groupby(["rule", "group", "mouse"]).onset.median().groupby(["rule", "group"]).median().unstack()
    )
    onset.columns = [f"onset_s {c}" for c in onset.columns]
    return share.round(2).join(onset.round(0)).reset_index()


def line_check(F):
    """How high the dilation line sits, against 2 baseline SDs (medians over vessels, % above baseline)."""
    out = F.assign(line_pct=(F.line_rel - 1) * 100, two_sd_pct=F.base_cv * 200).groupby("group")
    return out[["line_pct", "two_sd_pct"]].median().round(1).reset_index()


def recovery_reference(events, cycles):
    """The two candidate ends of CO2 against the start of the recovery recording, CO2 sessions (s; negative = before
    that start): the nose cone coming off (the CO2 recording's last frame) and the sensor's CO2 off."""
    e = events[events.source == "sensor"]
    e = e.assign(
        cone_vs_recovery_s=(e.cone_s - e.rec_s).round(1), off_vs_recovery_s=(e.off_s - e.rec_s).round(1)
    )
    return e[["mouse", "cone_vs_recovery_s", "off_vs_recovery_s"]]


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
    """Undershoot size (lowest 3-row mean in the recovery recording) and a crossing rule (2 rows at z <= -2), CO2 vs.
    control."""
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
        rise, on, cone, rec = ev.loc[f.mouse, ["rise_s", "on_s", "cone_s", "rec_s"]]
        t = (g.t_v.to_numpy() - rise) / 60
        ax.axvspan((on - rise) / 60, (cone - rise) / 60, color="#efefef", lw=0, zorder=0)
        ax.axvline(0, color=cc.TEXT2, lw=0.8, ls=":")
        ax.axhline(f.line_rel, color=cc.TEXT2, lw=0.8, ls="--")
        ax.axhline(1, color=cc.TEXT2, lw=0.6)
        ax.plot(t, g.rel, "o", ms=3, color="#9c9c9c")
        ax.plot(t, running_mean(g.rel.to_numpy()), color=col, lw=1.6)
        t_rec = (rec - rise) / 60
        ax.axvline(t_rec, color=cc.TEXT2, lw=0.8, ls="-.")
        if f.responds:
            ax.axvline(f.onset_s / 60, color=cc.TEXT, lw=1)
            ax.text(f.onset_s / 60, ax.get_ylim()[1], " onset", va="top", fontsize=8, color=cc.TEXT)
            if np.isfinite(f.recovery_s):
                x = t_rec + f.recovery_s / 60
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
        x_u = t_rec + f.undershoot_t_s / 60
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
        "Dots: each z-stack; line: 3-stack running mean; dashed: the dilation line (highest baseline "
        "average); dotted: CO2 rise start; dash-dotted: recovery recording starts; grey: the mouse is breathing "
        "~10% CO2 (sensor ≥ 9% to the nose cone coming off).",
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

    def block(title, df):
        return f"\n## {title}\n\n{df.to_string(index=False)}\n"

    s = [
        "# feature_definitions.py summary (Qinwen's capillaries; definitions in the module docstring)\n",
        block(
            "Onset rules: share of vessels with an onset (controls = false alarms); median onset over CO2 mice, s",
            onset_check(D, events),
        ),
        block("The dilation line against 2 baseline SDs (% above baseline, medians)", line_check(F)),
        block(
            "Peak: control vessels by baseline noise, median 'peak' (no response, so noise)", peak_check(F)
        ),
        block(
            "The end of CO2 against the start of the recovery recording: the nose cone coming off (the CO2 "
            "recording's last frame) and the sensor's CO2 off (last reading >= 9%), s",
            recovery_reference(events, cycles),
        ),
        block("Scale: baseline noise (SD / mean) per imager, capillaries", scale_check(F, a.others)),
        block(
            "Undershoot: lowest 3-row mean in the first 10 min of recovery; crossing rule = 2 rows at z <= -2",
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
