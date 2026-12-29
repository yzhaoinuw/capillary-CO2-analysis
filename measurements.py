"""What each imager measured: which capillaries (resting diameter) and how clean the raw line measurements are.

Asked by Qinwen and Mike (2026-12-22): could the imager differences in the CO2 response come from (a) the imagers
choosing capillaries of different widths, or (b) problems in the raw measurements behind each mean diameter?
Write-ups: reports/data_overview.md (one figure per imager) and reports/imager_comparison.md (side by side, and
the tests).

A diameter is the average over the measuring lines Vasometrics draws across a capillary (Line1...LineN). For every
capillary analysed (imagers.load_all), over its baseline stacks:

- line spread: the SD over the lines of a stack / their mean, median over the stacks (how uneven the width is along the
  capillary, plus measuring noise);
- stray lines: lines more than STRAY (50 %) away from the median line of their stack;
- missing lines: no width found.

The tests, light KX (the only group all three imagers have): the peak model with baseline diameter, and with the line
spread, added; the imagers compared at matched diameters; and every peak recomputed from the median line instead of
the mean, which a few bad lines can't move.

Yingshan's per-session traces are drawn here too, for the data overview, and those of Stella's sessions with TIFFs.

Usage: python measurements.py [--export DIR] [--others DIR]
"""

import argparse
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats

import capillary_co2 as cc
import imagers as im

STRAY = 0.5  # a stray line is this far (relative) from its stack's median line
BINS_UM = [0, 3.5, 4.5, 6.0]  # diameter bands for the matched comparison
GREY = "#c9c9c9"
MAX_UM = 8  # the diameter axes end here; anything wider is counted in the last bar


def vessel_lines(folder, v, qinwen):
    """The line measurements of one vessel over its baseline stacks (stacks x lines) and its recorded means."""
    x = pd.read_csv(folder / f"{cc.file_key(v.file)}__m{v.mouse_idx:02d}__v{v.vessel_idx:02d}.csv")
    if qinwen:
        n_base = 13
    else:
        x = x[x.Var1.notna()].reset_index(drop=True)
        co2 = np.flatnonzero(x.Var1.astype(str).str.upper() != "AIR")
        n_base = co2[0] if len(co2) else im.OTHERS_PSEUDO_CO2_ROWS[0]
    col = "Mean_microns_" if qinwen else im.mean_column(x)
    if not qinwen:
        x, _ = im.unshift_rows(x, col)
    num = [c for c in x.columns if c != "Var1" and pd.api.types.is_numeric_dtype(x[c])]
    lines = x[num[num.index(col) + 2 :]].to_numpy(float)
    return lines, x[col].to_numpy(float), n_base


def line_stats(L, mean, n_base):
    """L: stacks x lines, mean: recorded mean per stack, the first n_base stacks are the baseline."""
    B = L[:n_base]
    B = B[np.isfinite(B).sum(axis=1) >= 2]
    med = np.nanmedian(B, axis=1, keepdims=True)
    stray = np.abs(B / med - 1) > STRAY
    ok = np.isfinite(L).any(axis=1) & np.isfinite(mean)
    return dict(
        lines=L.shape[1],
        line_spread=np.median(np.nanstd(B, axis=1, ddof=1) / np.nanmean(B, axis=1)),
        stray_lines=stray.sum() / np.isfinite(B).sum(),
        stacks_with_stray=stray.any(axis=1).mean(),
        missing_lines=np.isnan(L[:n_base]).mean(),
        mean_off_by_um=np.max(np.abs(np.nanmean(L[ok], axis=1) - mean[ok])),
    )


def load_lines(export, others, F):
    """Line statistics per vessel (joined to F, the analysed capillaries), the baseline line measurements themselves,
    and the resting diameter of every vessel in F's sessions, wider ones included."""
    stat, raw, wide = [], [], []
    group = F.drop_duplicates("mouse").set_index("mouse").group
    for folder, qinwen in ((export, True), (others, False)):
        mice = pd.read_csv(folder / "_mice.csv").set_index(["file", "mouse_idx"]).imager
        for v in pd.read_csv(folder / "_meta.csv").itertuples():
            if qinwen:
                imager, mouse = "Qinwen", v.mouse
                vid = f"{mouse}_v{v.vessel_idx}"
            else:
                imager = mice[(v.file, v.mouse_idx)]
                mouse = f"{imager} {v.file.replace('.mat', '')} #{v.mouse_idx}"
                vid = f"{mouse} v{v.vessel_idx}"
            if mouse not in set(F.mouse) or (not qinwen and im.woke_recording(v.file, v.mouse_idx, v.path)):
                continue
            L, mean, n = vessel_lines(folder, v, qinwen)
            wide.append(dict(id=vid, imager=imager, group=group[mouse], base_um=np.nanmean(mean[:n])))
            stat.append(dict(id=vid, **line_stats(L, mean, n)))
            b = L[:n][np.isfinite(L[:n])]
            raw.append(pd.DataFrame(dict(id=vid, imager=imager, um=b, weight=1 / len(b))))
    F = F.merge(pd.DataFrame(stat), on="id", how="left", validate="1:1")
    raw = pd.concat(raw, ignore_index=True)
    return F, raw[raw.id.isin(F.id)], pd.DataFrame(wide)


# ---------------------------------------------------------------- tables


def overview(S, F, W):
    """The data overview's table: what each imager recorded."""
    rows = []
    for i in im.IMAGERS:
        s, f, w = S[(S.imager == i)], F[F.imager == i], W[W.imager == i]
        rows.append(
            dict(
                imager=i,
                sessions_in_files=len(s),
                sessions_analysed=f.mouse.nunique(),
                animals=f.animal.nunique(),
                co2_animals=f[f.group != im.GROUPS[0]].animal.nunique(),
                vessels=len(w),
                capillaries=len(f),
                weight_g=f"{f.Weight.min():g}-{f.Weight.max():g}",
                age_d=f"{f.age_days.min():g}-{f.age_days.max():g}",
                depth_um=f"{f.depth.min():g}-{f.depth.max():g}",
                depth_median=f.depth.median(),
            )
        )
    return pd.DataFrame(rows)


def diameter_table(F, by):
    g = F.groupby(by).base_um
    q = g.quantile([0.25, 0.75]).unstack()
    out = pd.DataFrame(dict(capillaries=g.size(), mean=g.mean(), sd=g.std(), median=g.median(), q1=q[0.25],
                            q3=q[0.75], min=g.min(), max=g.max()))  # fmt: skip
    return out.round(2).reset_index()


def line_table(F, by):
    g = F.groupby(by)
    out = g.agg(
        capillaries=("id", "size"),
        lines_per_capillary=("lines", "median"),
        line_spread_pct=("line_spread", lambda x: x.median() * 100),
        line_spread_q1=("line_spread", lambda x: x.quantile(0.25) * 100),
        line_spread_q3=("line_spread", lambda x: x.quantile(0.75) * 100),
        stray_lines_pct=("stray_lines", lambda x: x.mean() * 100),
        stacks_with_stray_pct=("stacks_with_stray", lambda x: x.mean() * 100),
        capillaries_mostly_stray=("stacks_with_stray", lambda x: (x > 0.5).sum()),
        missing_lines_pct=("missing_lines", lambda x: x.mean() * 100),
        mean_not_line_average=("mean_off_by_um", lambda x: (x > 0.01).sum()),
        mean_off_max_um=("mean_off_by_um", "max"),
        baseline_sd_pct=("base_cv", lambda x: x.median() * 100),
    )
    return out.round(2).reset_index()


def animal_tests(L, cols):
    """Do the imagers' capillaries differ? Per-animal medians, Kruskal-Wallis and each pair (Mann-Whitney)."""
    A = L.groupby(["imager", "animal"])[cols].median().reset_index()
    rows = []
    for c in cols:
        g = [A[A.imager == i][c] for i in im.IMAGERS]
        r = dict(measure=c, all_three=stats.kruskal(*g).pvalue)
        for a, b in ((0, 1), (0, 2), (1, 2)):
            r[f"{im.IMAGERS[a]} vs {im.IMAGERS[b]}"] = stats.mannwhitneyu(g[a], g[b]).pvalue
        rows.append(r)
    return pd.DataFrame(rows).round(3)


def peak_models(L):
    """The imager gaps in peak (points), as they are and with each measurement property added to the model; then with
    every peak taken from the median line."""
    L = L.assign(
        peak=(L.peak_rel - 1) * 100, peak_med=(L.peak_rel_median - 1) * 100, spread=L.line_spread * 100
    )
    rows = []
    for label, y, extra in (
        ("as reported", "peak", ""),
        ("+ baseline diameter", "peak", " + base_um"),
        ("+ line spread", "peak", " + spread"),
        ("+ number of lines", "peak", " + lines"),
        ("+ all three", "peak", " + base_um + spread + lines"),
        ("peak from the median line", "peak_med", ""),
    ):
        r = dict(model=label)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            for ref, others in (("Qinwen", ("Stella", "Yingshan")), ("Stella", ("Yingshan",))):
                m = smf.mixedlm(f"{y} ~ C(imager, Treatment('{ref}')){extra}", L, groups=L["animal"]).fit(
                    reml=True
                )
                for o in others:
                    k = f"C(imager, Treatment('{ref}'))[T.{o}]"
                    r[f"{o} - {ref}"], r[f"p {o[0]}-{ref[0]}"] = m.params[k], m.pvalues[k]
        if extra.count("+") == 1:
            k = extra[3:]
            r["slope"], r["p_slope"] = m.params[k], m.pvalues[k]
        rows.append(r)
    return pd.DataFrame(rows).round(3)


def matched_diameter(L):
    """Median peak (%) per diameter band and imager, over capillaries."""
    b = pd.cut(L.base_um, BINS_UM)
    g = L.assign(peak=(L.peak_rel - 1) * 100, band=b).groupby(["band", "imager"], observed=True).peak
    return g.agg(capillaries="size", median_peak="median").round(1).unstack().reset_index()


# ---------------------------------------------------------------- figures


def swarm_x(y, width=0.38, bins=40):
    """x offsets for a swarm: points in the same y bin are spread side by side."""
    y = np.asarray(y)
    b = np.digitize(y, np.linspace(y.min(), y.max(), bins))
    n = np.bincount(b).max()
    x = np.zeros(len(y))
    for k in np.unique(b):
        i = np.flatnonzero(b == k)
        x[i[np.argsort(y[i])]] = (np.arange(len(i)) - (len(i) - 1) / 2) * 2 * width / max(n, 10)
    return x


def plot_measurements(F, raw, W, who, fig_dir, name):
    """One row per imager: resting diameters, the raw line measurements, and the line spread of each capillary."""
    fig, axs = plt.subplots(len(who), 3, figsize=(10, 2.3 * len(who) + 0.5), squeeze=False, sharex="col")
    um = np.arange(0, MAX_UM + 0.01, 0.5)
    for ax, i in zip(axs, who):
        f, r, w, c = F[F.imager == i], raw[raw.imager == i], W[W.imager == i], im.IMAGER_C[i]
        ax[0].hist(w.base_um[w.base_um > cc.MAX_CAPILLARY_UM].clip(upper=MAX_UM - 0.1), bins=um, color=GREY,
                   edgecolor="white", lw=0.5)  # fmt: skip
        ax[0].hist(f.base_um, bins=um, color=c, edgecolor="white", lw=0.5)
        ax[0].axvline(f.base_um.median(), color=cc.TEXT, lw=1)
        ax[0].set_ylabel("vessels")
        ax[0].set_title(
            f"{i} · {len(f)} capillaries, median {f.base_um.median():.1f} µm", loc="left", fontsize=8.5
        )
        ax[1].hist(r.um.clip(upper=MAX_UM - 0.1), bins=um, weights=r.weight / r.weight.sum() * 100, color=c,
                   edgecolor="white", lw=0.5)  # fmt: skip
        ax[1].set_ylabel("% of lines")
        ax[1].set_title(f"{len(r):,} lines", loc="left", fontsize=8.5)
        s = f.line_spread.to_numpy() * 100
        ax[2].scatter(s, swarm_x(s), s=9, color=c, alpha=0.7, lw=0)
        ax[2].plot([np.median(s)] * 2, [-0.42, 0.42], color=cc.TEXT, lw=1)
        ax[2].set_ylim(-0.5, 0.5)
        ax[2].set_yticks([])
        ax[2].spines["left"].set_visible(False)
        ax[2].set_title(f"median spread {np.median(s):.1f}%", loc="left", fontsize=8.5)
    for ax, x in zip(axs[-1], ("resting diameter (µm)", "single lines, baseline stacks (µm)",
                               "spread of the lines within a stack (SD, % of mean)")):  # fmt: skip
        ax.set_xlabel(x)
    for ax in axs[:, :2].flat:
        ax.set_xlim(0, MAX_UM)
        ax.set_xticks(range(0, MAX_UM + 1, 2))
    axs[0, 2].set_xlim(0, F.line_spread.max() * 105)
    fig.tight_layout()
    cc._save(fig, fig_dir, name)


def plot_sessions(T, S, who, fig_dir, name):
    """One panel per session, as capillary_co2.plot_traces draws Qinwen's; the CO2 period comes from the row labels."""
    T = T[(T.imager == who) & T.t_rise.notna()]
    order = T[["group", "mouse", "animal"]].drop_duplicates()
    order = order.sort_values(
        ["group", "mouse"], key=lambda x: x.map(im.GROUPS.index) if x.name == "group" else x
    )
    date = S.set_index("mouse").DateOfImaging
    fig, axs = plt.subplots(
        len(order), 1, figsize=(8, 1.7 * len(order)), sharex=True, gridspec_kw={"hspace": 0.5}
    )
    for ax, r in zip(axs, order.itertuples()):
        d = T[T.mouse == r.mouse]
        control = r.group == im.GROUPS[0]
        if not control:
            end = (d.t_rise - d.t_rec).iloc[0] / 60
            ax.axvspan(0, end, color=cc.BLUE, alpha=0.13, lw=0, zorder=0)
        for _, g in d.groupby("id"):
            ax.plot(g.t_rise / 60, g.rel, color="#b5b5b5", lw=0.5, zorder=1)
        m = d.groupby("row_from_on").agg(t=("t_rise", "mean"), rel=("rel", "median"))
        ax.plot(m.t / 60, m.rel, color=cc.TEXT, lw=2, zorder=3)
        ax.axhline(1, color=cc.TEXT2, lw=0.8, ls=":")
        ax.axvline(0, color=cc.TEXT2, lw=0.8, ls="--")
        ax.set_ylim(0.75, 1.6)
        ax.set_yticks([0.8, 1.0, 1.2, 1.4])
        ax.set_ylabel("× baseline", fontsize=8)
        animal = r.animal.replace(who + " ", "").split(" (")[0]
        ax.set_title(
            f"{animal}, {date[r.mouse]} · {r.group} · {d.id.nunique()} capillaries", loc="left", fontsize=9
        )
    axs[-1].set_xlabel("time from the first CO2 stack (min)")
    cc._save(fig, fig_dir, name)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--export", default=cc.DEFAULT_EXPORT, type=cc.Path, help="Qinwen's export")
    ap.add_argument("--others", default=cc.ROOT / "data" / "export_others", type=cc.Path,
                    help="Stella's and Yingshan's export")  # fmt: skip
    a = ap.parse_args()
    res_dir, fig_dir = cc.ROOT / "results", cc.ROOT / "figures"
    cc._style()

    S, F, T = im.load_all(a.export, a.others)
    _, F_med, _ = im.load_all(a.export, a.others, stat="median")
    F = F.merge(
        F_med[["id", "peak_rel"]].rename(columns={"peak_rel": "peak_rel_median"}), on="id", how="left"
    )
    F, raw, W = load_lines(a.export, a.others, F)
    L = F[F.group == "Light KX"]
    F[["id", "imager", "animal", "group", "base_um", "lines", "line_spread", "stray_lines", "stacks_with_stray",
       "missing_lines", "mean_off_by_um", "peak_rel", "peak_rel_median"]].round(4).to_csv(
        res_dir / "measurements.csv", index=False)  # fmt: skip

    def block(title, df):
        return f"\n## {title}\n\n{df.to_string(index=False)}\n"

    odd = F[F.mean_off_by_um > 0.01][["id", "mean_off_by_um"]].round(2)
    s = [
        "# measurements.py summary (capillaries <= 6 um; definitions in the module docstring)\n",
        block("What each imager recorded", overview(S, F, W)),
        block("Resting diameter (um), all capillaries analysed", diameter_table(F, "imager")),
        block("Resting diameter (um), light KX", diameter_table(L, "imager")),
        block("Resting diameter (um), light KX, per animal", diameter_table(L, ["imager", "animal"])),
        block("Raw lines over the baseline stacks, all capillaries analysed", line_table(F, "imager")),
        block("Raw lines over the baseline stacks, light KX", line_table(L, "imager")),
        block("Capillaries whose recorded mean is not the average of their lines (largest gap, um)", odd),
        block("Light KX, do the imagers differ? animals as the unit (p)",
              animal_tests(L, ["base_um", "line_spread", "lines"])),
        block("Light KX, imager gaps in peak (points; capillaries nested in animals)", peak_models(L)),
        block("Light KX, median peak (%) at matched diameters", matched_diameter(L)),
        block("Light KX, per animal: median peak from the mean line and from the median line (%)",
              L.groupby(["imager", "animal"])[["peak_rel", "peak_rel_median"]].median().sub(1).mul(100).round(1)
              .reset_index()),
    ]  # fmt: skip
    (res_dir / "measurements.txt").write_text("\n".join(s))
    for i in im.IMAGERS:
        plot_measurements(F, raw, W, [i], fig_dir, f"measurements_{i.lower()}")
    plot_measurements(F[F.group == "Light KX"], raw[raw.id.isin(L.id)], W[W.group == "Light KX"], im.IMAGERS,
                      fig_dir, "measurements_light_kx")  # fmt: skip
    for who in ("Stella", "Yingshan"):
        plot_sessions(T, S, who, fig_dir, f"traces_{who.lower()}")
    print(f"Wrote {res_dir / 'measurements.txt'}, measurements.csv and the measurements_* figures")


if __name__ == "__main__":
    main()
