"""Light vs. deep KX with the fixed feature definitions: Qinwen's sessions, then the other imagers' beside them.

Write-up: reports/capillary_diam_response.md. Features come from feature_definitions.vessel_features (see
reports/feature_definitions.md); the four CO2 times from capillary_co2. Mice, not capillaries, are the unit:
each CO2 mouse is summarized by the median over its capillaries (timing features over its responding
capillaries), and the groups are compared over those mouse medians. The group traces and the constriction at
matched times after CO2 don't depend on the feature definitions. Constriction is judged by whether the
CO2 mice leave the range the control mice drift over at the same times.

Stella's and Yingshan's sessions come from imagers.load_all: Yingshan's (light and deep KX) with every feature in
seconds, Stella's (light KX only) with the time features of the five sessions that have TIFFs. The imagers are not
pooled (reports/imager_comparison.md).

Usage: python light_deep.py [--export DIR] [--others DIR]
"""

import argparse
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import capillary_co2 as cc
import feature_definitions as fd
import features as fx
import imagers as im

GROUPS = ["light/CO2", "deep/CO2"]
FEATURES = {  # column: (label, scale for printing)
    "responding_share": ("share responding", 100),
    "onset_s": ("onset (s from rise start)", 1),
    "peak_rel": ("peak (% above baseline)", 100),
    "peak_t_s": ("time of peak (s from rise start)", 1),
    "recovery_s": ("recovery (s from the recovery recording's start)", 1),
    "dilated_s": ("time dilated (s)", 1),
    "undershoot_rel": ("undershoot (% vs. baseline)", 100),
}
FEATURE_COLS = [c for c in FEATURES if c != "responding_share"]
WEAK_MOUSE = "20260921M8"  # responds weakly (24% of capillaries in the first pass); never reassigned


def per_mouse(F):
    """The fixed features per CO2 mouse, with the share of its capillaries that respond."""
    M = fd.mouse_medians(F)
    M["responding_share"] = M.responding / M.vessels
    M["animal"] = M.mouse.str[-2:]
    return M


def group_summary(M):
    """Per group: median and range over mice of each feature (sizes as % of baseline)."""
    rows = []
    for g in GROUPS:
        m = M[M.group == g]
        for col, (label, k) in FEATURES.items():
            v = m[col].dropna()
            shift = 1 if col in ("peak_rel", "undershoot_rel") else 0
            rows.append(
                dict(
                    group=g,
                    feature=label,
                    mice=len(v),
                    median=(v.median() - shift) * k,
                    low=(v.min() - shift) * k,
                    high=(v.max() - shift) * k,
                )
            )
    return pd.DataFrame(rows).round(1)


def group_tests(M):
    """Light vs. deep with the mouse as the unit (Mann-Whitney, two-sided, exact). With 4 and 6 mice, p can't
    go below 2 / C(10, 4) = 0.0095."""
    rows = []
    for col, (label, _) in FEATURES.items():
        a = M[M.group == "light/CO2"][col].dropna()
        b = M[M.group == "deep/CO2"][col].dropna()
        rows.append(
            dict(feature=label, light_mice=len(a), deep_mice=len(b), p=stats.mannwhitneyu(a, b).pvalue)
        )
    return pd.DataFrame(rows).round(3)


def same_animals(M):
    """Animals that got CO2 under both light and deep KX (the same Mx is the same animal, per Qinwen)."""
    both = M.groupby("animal").group.nunique()
    S = M[M.animal.isin(both[both == 2].index)]
    out = S.pivot(index="animal", columns="group", values=["peak_rel", "responding_share", "onset_s"])
    out.columns = [f"{c}_{g.split('/')[0]}" for c, g in out.columns]
    return out.round(3).reset_index()


def trace_peaks(D, events):
    """Highest point of the group trace (mean over mice of each mouse's median capillary, ~45-s bins, as in the
    group-trace figure), per group."""
    ev = events.set_index("mouse")
    d = D.assign(t_on=D.t_v - D.mouse.map(ev.rise_s))
    d["tb"] = (d.t_on // 45) * 45 + 22.5
    rows = []
    for anes in ("light", "deep"):
        for co2 in (True, False):
            s = d[(d.anes == anes) & (d.co2 == co2)]
            mu = s.groupby(["mouse", "tb"]).rel.median().groupby("tb").mean()
            rows.append(
                dict(group=f"{anes}/{'CO2' if co2 else 'control'}", trace_max=mu.max(), at_s=mu.idxmax())
            )
    return pd.DataFrame(rows).round(3)


def peak_vs_baseline(F, D):
    """Does the peak (3-stack average) depend on baseline diameter or baseline noise? Spearman, CO2 capillaries."""
    C = F[F.co2].merge(D.groupby("id").base_um.first(), left_on="id", right_index=True)
    rows = []
    for by, label in (("base_um", "baseline diameter"), ("base_cv", "baseline noise (SD)")):
        r, p = stats.spearmanr(C.peak_rel, C[by])
        rows.append(dict(against=label, spearman_r=r, p=p, capillaries=len(C)))
    return pd.DataFrame(rows).round(3)


def after_off_by_mouse(V):
    """Each mouse's median relative diameter per 2-min bin of the recovery recording (V = features.matched_bins)."""
    B = V[V.anes.isin(["light", "deep"])]
    return B.groupby(["anes", "co2", "mouse", "bin"]).rel.median().reset_index()


def prediction_interval(x, level=0.95):
    """Where a new mouse like these would land: mean +- t * SD * sqrt(1 + 1/n), over mice."""
    n, m, s = len(x), x.mean(), x.std(ddof=1)
    h = stats.t.ppf(0.5 + level / 2, n - 1) * s * np.sqrt(1 + 1 / n)
    return m - h, m + h


def control_range(B):
    """Per anesthesia group and bin: the control mice's range, and how many CO2 mice fall outside it."""
    out = []
    for (anes, b), g in B.groupby(["anes", "bin"], sort=False):
        c, k = g[g.co2].rel, g[~g.co2].rel
        lo, hi = prediction_interval(k)
        out.append(
            dict(
                anes=anes,
                bin=f"{b * fx.BIN_S // 60}-{(b + 1) * fx.BIN_S // 60} min",
                ctrl_mice=len(k),
                ctrl_min=k.min(),
                ctrl_max=k.max(),
                co2_mice=len(c),
                co2_median=c.median(),
                co2_below_ctrl_min=int((c < k.min()).sum()),
                co2_above_ctrl_max=int((c > k.max()).sum()),
                ctrl_pi95_lo=lo,
                ctrl_pi95_hi=hi,
                co2_below_pi=int((c < lo).sum()),
                co2_above_pi=int((c > hi).sum()),
                mann_whitney_p=stats.mannwhitneyu(c, k).pvalue,
            )
        )
    return pd.DataFrame(out).round(3)


def plot_after_off(B, fig_dir, fig_name="light_deep_constriction"):
    """Each mouse over the recovery recording, CO2 mice against the range of the control mice, per anesthesia group."""
    fig, axs = plt.subplots(1, 2, figsize=(9, 3.2), sharey=True)
    for ax, anes in zip(axs, ["light", "deep"]):
        g = B[B.anes == anes]
        x = lambda d: (d.bin + 0.5) * fx.BIN_S / 60  # noqa: E731
        rng = g[~g.co2].groupby("bin").rel.agg(["min", "max"]).reset_index()
        ax.fill_between(x(rng), rng["min"], rng["max"], color="#e3e3e3", lw=0, zorder=0)
        pi = pd.DataFrame(
            [prediction_interval(m.rel) for _, m in g[~g.co2].groupby("bin")], columns=["lo", "hi"]
        )
        for edge in ("lo", "hi"):
            ax.plot(x(rng), pi[edge], color=cc.TEXT2, lw=0.9, ls="--", zorder=1)
        for (co2, _), m in g.groupby(["co2", "mouse"]):
            ax.plot(x(m), m.rel, "-o", ms=3, lw=1.2 if co2 else 0.8, color=fx.CO2_C if co2 else "#9c9c9c")
        ax.axhline(1, color=cc.TEXT2, lw=0.8, ls=":")
        n = g.groupby("co2").mouse.nunique()
        ax.set_title(f"{anes} KX: {n.get(True, 0)} CO2, {n.get(False, 0)} control mice", loc="left",
                     fontsize=9, color=cc.TEXT)  # fmt: skip
        ax.set_xlabel("time from the start of the recovery recording (min)")
        ax.set_xticks(range(0, 11, 2))
    axs[0].set_ylabel("diameter / baseline mean")
    fig.text(0.01, -0.04, "Each line is one mouse: the median over its capillaries in each 2-min bin. Blue: CO2 mice; "
             "grey lines and band: control mice and their range;\ndashed: 95% prediction interval for a new control mouse. Dotted: baseline.", fontsize=8, color=cc.TEXT2)  # fmt: skip
    fig.tight_layout()
    cc._save(fig, fig_dir, fig_name)


def other_imagers(F):
    """Stella's and Yingshan's CO2 animals: the same features, medians over each animal's capillaries."""
    A = im.animal_table(F[(F.imager != "Qinwen") & F.group.isin(["Light KX", "Deep KX"])])
    A["responding"] = (A.responding * A.capillaries).round().astype(int)
    A["responding_share"] = A.responding / A.capillaries
    under = F.groupby(["group", "animal"]).undershoot_rel.median().rename("undershoot_rel")
    A = A.rename(columns={"peak_median": "peak_rel", "capillaries": "vessels"}).join(
        under, on=["group", "animal"]
    )
    return A[
        [
            "imager",
            "group",
            "animal",
            "sessions",
            "vessels",
            "timed",
            "responding",
            "responding_share",
            *FEATURE_COLS,
        ]
    ]


def other_groups(A):
    """Per imager and group: median and range over animals; light vs. deep for Yingshan (Mann-Whitney)."""
    rows = []
    for col, (label, k) in FEATURES.items():
        shift = 1 if col in ("peak_rel", "undershoot_rel") else 0
        for (i, g), a in A.groupby(["imager", "group"]):
            v = (a[col].dropna() - shift) * k
            rows.append(dict(imager=i, group=g, feature=label, animals=len(v), median=v.median(), low=v.min(),
                             high=v.max()))  # fmt: skip
    tests = []
    Y = A[A.imager == "Yingshan"]
    for col, (label, _) in FEATURES.items():
        a, b = (Y[Y.group == g][col].dropna() for g in ("Light KX", "Deep KX"))
        tests.append(dict(feature=label, light=len(a), deep=len(b), p=stats.mannwhitneyu(a, b).pvalue))
    return pd.DataFrame(rows).round(1), pd.DataFrame(tests).round(3)


def other_recovery(T, F):
    """Yingshan's animals over the recovery recording: median relative diameter per 2-min bin (sessions used for the
    peak only are left out)."""
    keep = F[(F.imager == "Yingshan") & F.undershoot_rel.notna()].id
    d = T[T.id.isin(keep) & (T.t_rec >= 0)]
    d = d.assign(bin=(d.t_rec // fx.BIN_S).astype(int))
    v = d[d.bin < 5].groupby(["group", "animal", "id", "bin"]).rel.mean()
    return v.groupby(["group", "animal", "bin"]).median().unstack().round(3).reset_index()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument(
        "--export", default=cc.DEFAULT_EXPORT, type=cc.Path, help="Qinwen's export (export_mat.m)"
    )
    ap.add_argument("--others", default=cc.ROOT / "data" / "export_others", type=cc.Path,
                    help="Stella's and Yingshan's export")  # fmt: skip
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
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        F = fd.feature_table(D, events)
        V = fx.matched_bins(D, events, ref="rec_s")
        K = fx.constriction_table(V)
    B = after_off_by_mouse(V)
    M = per_mouse(F)
    _, F_im, T_im = im.load_all(a.export, a.others)
    A = other_imagers(F_im)
    A_groups, A_tests = other_groups(A)
    no_weak = M[M.mouse != WEAK_MOUSE].groupby("group").responding_share.median().round(3).reset_index()

    def block(title, df):
        return f"\n## {title}\n\n{df.to_string(index=False)}\n"

    cols = ["group", "mouse", "vessels", "responding", "responding_share", "onset_s", "peak_rel", "peak_t_s",
            "recovery_s", "dilated_s", "undershoot_rel"]  # fmt: skip
    s = [
        "# light_deep.py summary (Qinwen's capillaries; fixed feature definitions: feature_definitions.py)\n",
        f"Onsets left out (onset not imaged): {list(cc.ONSET_NOT_IMAGED)}",
        block(
            "Per CO2 mouse: medians over capillaries (timing over responding capillaries)", M[cols].round(3)
        ),
        block("Per group: median and range over mice", group_summary(M)),
        block(
            "Light vs. deep, mice as the unit (Mann-Whitney; p can't go below 0.0095 with 4 and 6 mice)",
            group_tests(M),
        ),
        block(f"Share responding without {WEAK_MOUSE} (median over mice)", no_weak),
        block("Animals with CO2 under both light and deep KX", same_animals(M)),
        block(
            "Group traces: highest point of the mean over mice (relative diameter; s from rise start)",
            trace_peaks(D, events),
        ),
        block("Peak (3-stack average) vs. baseline, CO2 capillaries (Spearman)", peak_vs_baseline(F, D)),
        block(
            "Recovery recording, per mouse: median relative diameter per 2-min bin",
            B.pivot_table(index=["anes", "co2", "mouse"], columns="bin", values="rel").round(3).reset_index(),
        ),
        block(
            "Recovery recording: CO2 mice against the control mice's range (Mann-Whitney over mice; "
            "lowest possible p 0.029 for 4 vs. 4, 0.024 for 6 vs. 3)",
            control_range(B),
        ),
        block("Check: CO2 - control per bin, mixed model with a mouse intercept (first-pass method)", K),
        block(
            "Stella's and Yingshan's CO2 animals: medians over capillaries (timed: capillaries with stack times)",
            A.round(3),
        ),
        block("Stella and Yingshan per group: median and range over animals", A_groups),
        block(
            "Yingshan, light vs. deep, animals as the unit (Mann-Whitney; p can't go below 0.024 with 6 and 3)",
            A_tests,
        ),
        block(
            "Yingshan's animals over the recovery recording: median relative diameter per 2-min bin",
            other_recovery(T_im, F_im),
        ),
    ]
    (res_dir / "light_deep_summary.txt").write_text("\n".join(s))
    fx.plot_group_traces(D, events, fig_dir, fig_name="light_deep_group_traces")
    plot_after_off(B, fig_dir)
    print(f"Wrote {res_dir / 'light_deep_summary.txt'} and the light_deep_* figures")


if __name__ == "__main__":
    main()
