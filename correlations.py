"""What the CO2 response depends on: the slice that needs neither times nor pooling (Mike's second goal).

Write-up: reports/correlations.md. Features from feature_definitions.vessel_features, loaded through
imagers.load_all so all three imagers come in the same shape.

Two features need no clock, so they can be compared across imagers today:

- peak size: the highest 3-stack average of relative diameter;
- undershoot size: the lowest 3-stack average after CO2 off.

Three covariates vary *within* every imager, so each imager can be fitted on its own, with no pooling:

- baseline diameter and depth (per vessel), bodyweight (per animal, so its real n is the animals).

For each pair, per imager: a mixed model `feature ~ covariate + (1 | animal)`, which keeps capillaries nested
in animals, *and* the same question with the animal as the unit (Spearman over per-animal medians). Where the
two disagree, the animal-level one is the honest answer: with 4-6 animals the mixed model's standard errors are
anti-conservative, and for bodyweight -- which is one number per animal -- the animals are the only information
there is. `spread` also reports how many distinct values of a covariate occur inside one session, because a
covariate that changes only between sessions cannot be told apart from the session.

Then a test of whether the three imagers share one slope (covariate x imager interaction). Agreeing slopes are
evidence the imagers can be pooled -- a sharper test than comparing their averages.

Light KX is the headline: the only group all three imagers have. Qinwen's deep KX is refitted separately to
check the slopes don't depend on the anesthesia. CO2 sessions only; controls have no response to correlate.

The four remaining covariates (age, sex, anesthesia, artery/vein side) and the five timing features are not here:
see reports/imager_comparison.md for what blocks each.

Usage: python correlations.py [--export DIR] [--others DIR]
"""

import argparse
import itertools
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats

import capillary_co2 as cc
import imagers as im

# feature -> (column, label, unit of the slope)
FEATURES = {
    "peak": ("peak_rel", "peak dilation", "% points"),
    "undershoot": ("undershoot_rel", "undershoot", "% points"),
}
# covariate -> (column, label, step the slope is quoted per, level it varies at)
COVARIATES = {
    "baseline diameter": ("base_um", "baseline diameter (um)", 1.0, "vessel"),
    "depth": ("depth", "depth from the surface (um)", 100.0, "vessel"),
    "bodyweight": ("Weight", "bodyweight (g)", 1.0, "animal"),
}
GROUP = "Light KX"


def prepare(F, group=GROUP):
    """CO2 capillaries of one group, with the features as percentages so slopes read as % points."""
    D = F[(F.group == group) & F.peak_rel.notna()].copy()
    D["peak"] = (D.peak_rel - 1) * 100
    D["undershoot"] = (D.undershoot_rel - 1) * 100
    D["x_baseline_diameter"] = D.base_um
    D["x_depth"] = D.depth / COVARIATES["depth"][2]
    D["x_bodyweight"] = D.Weight
    # A vessel-level covariate is also centred within the animal, so its slope uses only the variation inside
    # an animal. The uncentred slope mixes that with differences between animals, which for Stella's depth is
    # the session: each session is one depth band.
    for cov, (_, _, _, level) in COVARIATES.items():
        if level == "vessel":
            x = _xcol(cov)
            D[x + "_within"] = D[x] - D.groupby("animal")[x].transform("mean")
    return D


def _xcol(cov):
    return "x_" + cov.replace(" ", "_")


def exact_spearman(x, y):
    """Spearman with an exact permutation p-value: with 4-6 animals the asymptotic one is meaningless
    (it returns p = 0 for a perfect ordering of 4 points, whose true two-sided p is 0.083)."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    if len(x) < 3 or len(set(x)) < 2 or len(set(y)) < 2:
        return np.nan, np.nan
    r = stats.spearmanr(x, y).statistic
    perms = list(itertools.permutations(range(len(x))))
    null = np.array([stats.spearmanr(x, y[list(q)]).statistic for q in perms])
    return r, float(np.mean(np.abs(null) >= abs(r) - 1e-12))


def slopes(D):
    """Per imager and feature-covariate pair, at the level the covariate actually varies at:

    - vessel-level covariates (baseline diameter, depth): a mixed model on the within-animal part of the
      covariate, so the slope cannot pick up differences between animals or sessions;
    - animal-level covariates (bodyweight): Spearman over the animals, which is all the information there is.
    """
    rows = []
    for fname, (_, flabel, _) in FEATURES.items():
        for cov, (_, clabel, _, level) in COVARIATES.items():
            x = _xcol(cov)
            for imager in im.IMAGERS:
                d = D[(D.imager == imager) & D[fname].notna() & D[x].notna()]
                if d.empty:
                    continue
                # only animals that span >1 value of a vessel-level covariate inform a within-animal slope
                informative = int((d.groupby("animal")[x].nunique() > 1).sum())
                row = dict(feature=flabel, covariate=clabel, imager=imager, unit=level, capillaries=len(d),
                           animals=d.animal.nunique(),
                           animals_informing=informative if level == "vessel" else d.animal.nunique())  # fmt: skip
                if level == "vessel":
                    xw = x + "_within"
                    if d.animal.nunique() < 2 or d[xw].nunique() < 2:
                        continue
                    with warnings.catch_warnings():
                        warnings.simplefilter("ignore")
                        fit = smf.mixedlm(f"{fname} ~ {xw}", d, groups=d["animal"]).fit(reml=True)
                    ci = fit.conf_int()
                    row.update(slope=fit.params[xw], ci_lo=ci.loc[xw, 0], ci_hi=ci.loc[xw, 1],
                               p=fit.pvalues[xw])  # fmt: skip
                else:
                    a = d.groupby("animal")[[fname, x]].agg({fname: "median", x: "first"})
                    r, p = exact_spearman(a[x], a[fname])
                    row.update(slope=np.nan, ci_lo=np.nan, ci_hi=np.nan, p=p, spearman_r=r)
                rows.append(row)
    return pd.DataFrame(rows).round(3)


def same_slope(D):
    """Do the imagers share one slope? Covariate x imager interaction, and the pooled slope without it."""
    rows = []
    for fname, (_, flabel, _) in FEATURES.items():
        for cov, (_, clabel, _, level) in COVARIATES.items():
            if level != "vessel":
                continue  # bodyweight has one value per animal: no within-imager slope to compare
            x = _xcol(cov) + "_within"
            d = D[D[fname].notna() & D[x].notna()]
            if d.imager.nunique() < 2:
                continue
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                main = smf.mixedlm(f"{fname} ~ {x} + C(imager)", d, groups=d["animal"]).fit(reml=False)
                full = smf.mixedlm(f"{fname} ~ {x} * C(imager)", d, groups=d["animal"]).fit(reml=False)
                pooled = smf.mixedlm(f"{fname} ~ {x} + C(imager)", d, groups=d["animal"]).fit(reml=True)
            lr = 2 * (full.llf - main.llf)
            ci = pooled.conf_int()
            rows.append(dict(feature=flabel, covariate=clabel, pooled_slope=pooled.params[x],
                             ci_lo=ci.loc[x, 0], ci_hi=ci.loc[x, 1], p_slope=pooled.pvalues[x],
                             p_slopes_differ=stats.chi2.sf(lr, d.imager.nunique() - 1)))  # fmt: skip
    return pd.DataFrame(rows).round(3)


def anesthesia_check(F):
    """Qinwen's deep KX refitted: do the slopes depend on the anesthesia state?"""
    rows = []
    for group in (GROUP, "Deep KX"):
        D = prepare(F, group)
        d0 = D[D.imager == "Qinwen"]
        for fname, (_, flabel, _) in FEATURES.items():
            for cov, (_, clabel, _, level) in COVARIATES.items():
                if level != "vessel":
                    continue
                x = _xcol(cov) + "_within"
                d = d0[d0[fname].notna() & d0[x].notna()]
                if d.animal.nunique() < 2 or d[x].nunique() < 2:
                    continue
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore")
                    fit = smf.mixedlm(f"{fname} ~ {x}", d, groups=d["animal"]).fit(reml=True)
                rows.append(dict(feature=flabel, covariate=clabel, anesthesia=group, animals=d.animal.nunique(),
                                 capillaries=len(d), slope=fit.params[x], p=fit.pvalues[x]))  # fmt: skip
    return pd.DataFrame(rows).round(3)


def spread(D):
    """How much each covariate actually varies, per imager: a slope means little over a narrow range."""
    rows = []
    for cov, (col, clabel, _, level) in COVARIATES.items():
        for imager in im.IMAGERS:
            d = D[D.imager == imager]
            if d.empty:
                continue
            v = d[col].dropna()
            rows.append(dict(covariate=clabel, varies_at=level, imager=imager, n_values=v.nunique(), lo=v.min(),
                             median=v.median(), hi=v.max(),
                             values_in_one_session=int(d.groupby("mouse")[col].nunique().max()),
                             values_in_one_animal=int(d.groupby("animal")[col].nunique().max())))  # fmt: skip
    return pd.DataFrame(rows).round(2)


def undershoot_selection(D):
    """What leaving the PEAK_ONLY sessions out does to the undershoot. They are chosen by how they end, so the rest
    leans towards capillaries that narrowed: the share below baseline, with and without them."""
    rows = []
    for col, label in (("undershoot_rel", "used here"), ("undershoot_any", "all sessions")):
        for imager in im.IMAGERS:
            v = D.loc[(D.imager == imager) & D[col].notna(), col]
            rows.append(dict(sessions=label, imager=imager, capillaries=len(v), below_baseline=int((v < 1).sum()),
                             share_below=(v < 1).mean(), median_undershoot_pct=(v.median() - 1) * 100))  # fmt: skip
    return pd.DataFrame(rows).round(2)


def plot_slopes(D, fig_dir):
    """Each feature against each covariate, one colour per imager, with its fitted line."""
    fig, axs = plt.subplots(len(FEATURES), len(COVARIATES), figsize=(11, 6), sharey="row")
    for r, (fname, (_, flabel, _)) in enumerate(FEATURES.items()):
        for c, (cov, (_, clabel, _, _lv)) in enumerate(COVARIATES.items()):
            ax, x = axs[r, c], _xcol(cov)
            for imager in im.IMAGERS:
                d = D[(D.imager == imager) & D[fname].notna() & D[x].notna()]
                if d.empty:
                    continue
                col = im.IMAGER_C[imager]
                ax.scatter(d[x], d[fname], s=9, color=col, alpha=0.45, lw=0)
                if d[x].nunique() > 1:
                    b, a = np.polyfit(d[x], d[fname], 1)
                    xs = np.linspace(d[x].min(), d[x].max(), 2)
                    ax.plot(xs, a + b * xs, color=col, lw=1.8)
            ax.axhline(0, color=cc.TEXT2, lw=0.6)
            if r == len(FEATURES) - 1:
                ax.set_xlabel(clabel if cov != "depth" else "depth from the surface (100 um)")
        axs[r, 0].set_ylabel(f"{flabel} (%)")
    handles = [plt.Line2D([], [], color=im.IMAGER_C[k], lw=2) for k in im.IMAGERS]
    axs[0, 0].legend(handles, im.IMAGERS, frameon=False, fontsize=8)
    fig.text(0.01, -0.03, "Light KX, CO2 capillaries. Each dot is a capillary; lines are least-squares fits per "
             "imager (the tables use mixed models with capillaries nested in animals). Bodyweight is a property "
             "of the animal, so each imager contributes only a few distinct values.", fontsize=8, color=cc.TEXT2)  # fmt: skip
    fig.tight_layout()
    cc._save(fig, fig_dir, "correlations_slopes")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--export", default=cc.DEFAULT_EXPORT, type=cc.Path, help="Qinwen's export")
    ap.add_argument("--others", default=cc.ROOT / "data" / "export_others", type=cc.Path,
                    help="Stella's and Yingshan's export")  # fmt: skip
    a = ap.parse_args()
    res_dir, fig_dir = cc.ROOT / "results", cc.ROOT / "figures"
    cc._style()

    _, F, _ = im.load_all(a.export, a.others)
    D = prepare(F)
    SL, SS, AC, SP = slopes(D), same_slope(D), anesthesia_check(F), spread(D)
    SL.to_csv(res_dir / "correlations_slopes.csv", index=False)

    def block(title, df):
        return f"\n## {title}\n\n{df.to_string(index=False)}\n"

    s = [
        "# correlations.py summary (light KX CO2 capillaries unless stated; definitions: feature_definitions.py)\n",
        "Slopes are % points of the feature per 1 um of baseline diameter, per 100 um of depth, or per 1 g.",
        block("How much each covariate varies (a slope means little over a narrow range)", SP),
        block("Slope per imager, capillaries nested in animals", SL),
        block(
            "Who the undershoot is measured on: sessions that ended high are left out (imagers.PEAK_ONLY)",
            undershoot_selection(D),
        ),
        block("Do the imagers share one slope? (interaction test; pooled slope if they do)", SS),
        block("Qinwen only: are the slopes the same under light and deep KX?", AC),
    ]
    (res_dir / "correlations_summary.txt").write_text("\n".join(s))
    plot_slopes(D, fig_dir)
    print(f"Wrote {res_dir / 'correlations_summary.txt'} and the correlations_slopes figure")


if __name__ == "__main__":
    main()
