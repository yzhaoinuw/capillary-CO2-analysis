"""Does the imager change the CO2 response? Qinwen vs. Stella vs. Yingshan (Mike's first goal, 2026-12-13).

Write-up: reports/imager_comparison_2026-12-13.md. Features come from feature_definitions.vessel_features (the
definitions fixed on 2026-12-13); nothing is redefined here.

Sessions: Dura On only, sorted by the metadata's AnesthesiaClassification into Mike's four groups (his slide 6):
Baseline (no CO2), Light KX, Deep KX, Deep KX redosed. "No Anesthesia" and Dura "Unknown" sessions are listed and
left out. Qinwen's sessions keep capillary_co2's exclusions and anesthesia override.

Stella's and Yingshan's rows have no times, only an Air / CO2_10 label (the gas switch, noted by hand; Mike's
ppt). So this compares what needs no seconds: peak size, the share of capillaries that respond, baseline noise.
To run the same feature code, their rows are given an assumed interval (OTHERS_ROW_S); it only sets the length of
the peak window after CO2 off (4 rows) and of the undershoot window, and no time from it is reported.

An animal can have several sessions in a group (same name and birth date, same imager); its vessels are pooled.
Names are never matched across imagers.

Usage: python imagers.py [--export DIR] [--others DIR]
"""

import argparse
import re
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats

import capillary_co2 as cc
import feature_definitions as fd
import features as fx

OTHERS_ROW_S = 30.0  # assumed: Yingshan's 10 / 10 / 20 rows for 5 / 5 / 10 min. Sets window lengths only.
OTHERS_PSEUDO_CO2_ROWS = (10, 19)  # "Only Baseline" sessions: rows treated as CO2 (Yingshan's usual protocol)
GROUPS = ["Baseline (no CO2)", "Light KX", "Deep KX", "Deep KX, redosed"]
IMAGERS = ["Qinwen", "Stella", "Yingshan"]
IMAGER_C = {"Qinwen": "#257de0", "Stella": "#f47230", "Yingshan": "#2a9d6f"}  # categorical slots 1-3


# ---------------------------------------------------------------- sessions


def session_group(co2, anes, redose):
    if not co2:
        return "Baseline (no CO2)"
    if anes == "Light KX":
        return "Light KX"
    return "Deep KX, redosed" if redose else "Deep KX"


def session_table(mice, imager_of):
    """One row per session, with Mike's group and why a session is left out."""
    s = mice.assign(mouse=mice.mouse.astype(str))
    s["imager"] = s.imager.map(imager_of)
    s["co2"] = ~s.CO2Determination.eq("Only Baseline")
    s["redose"] = s.mouse.str.contains("redose") | s.file.str.contains("redose")
    s["animal"] = s.imager + " " + s.mouse.str.split().str[0] + " (born " + s.DateOfBirth + ")"
    s["group"] = [session_group(c, a, r) for c, a, r in zip(s.co2, s.AnesthesiaClassification, s.redose)]
    why = np.select(
        [s.nvessels == 0, s.Dura != "Yes", ~s.AnesthesiaClassification.isin(["Light KX", "Deep KX"])],
        ["no vessel data", "Dura " + s.Dura.astype(str), "anesthesia: " + s.AnesthesiaClassification],
        "",
    )
    s["left_out"] = why
    born, imaged = (pd.to_datetime(s[c], format="%d-%b-%Y") for c in ("DateOfBirth", "DateOfImaging"))
    s["age_days"] = (imaged - born).dt.days
    return s


def qinwen_sessions(mice):
    s = session_table(mice, lambda _: "Qinwen")
    s["animal"] = "Qinwen " + s.mouse.map(cc.animal_id)
    anes = {m: cc.anes_group(f, m) for f, m in zip(s.file, s.mouse)}
    s["AnesthesiaClassification"] = s.mouse.map(lambda m: "Light KX" if anes[m] == "light" else "Deep KX")
    s["group"] = [session_group(c, a, r) for c, a, r in zip(s.co2, s.AnesthesiaClassification, s.redose)]
    for m, why in cc.EXCLUDE_MICE.items():
        s.loc[s.mouse == m, "left_out"] = why
    return s


# ---------------------------------------------------------------- vessels


def mean_column(x):
    """The column holding the mean diameter: the one equal to the average of the line columns after it (two to
    the right, past its SD). In 4 of Yingshan's vessel tables the headers are shifted against the data, so the
    column named 'Mean' holds frame numbers or the SD."""
    num = [c for c in x.columns if c != "Var1" and pd.api.types.is_numeric_dtype(x[c])]
    err = {
        c: np.nanmedian(np.abs(x[c] - x[num[j + 2 :]].mean(axis=1)))
        for j, c in enumerate(num[:4])
        if len(num) - (j + 2) >= 2  # needs line columns after it to compare against
    }
    return min(err, key=err.get)


def qinwen_vessels(export):
    """Per-vessel features and per-row traces for Qinwen's capillaries (timing from the sensor)."""
    mice, meta, cycles = cc.load_exports(export)
    S = qinwen_sessions(mice)
    D, _ = cc.build_long(meta, cycles, mice, export)
    D = cc.add_relative(D)
    D = D[D.base_um <= cc.MAX_CAPILLARY_UM]
    D = fx.add_vessel_times(D, meta, cycles)
    events = fx.event_times(cycles, cc.timing_table(cycles, export))
    F = fd.feature_table(D, events[events.mouse.isin(D.mouse.unique())])
    info = D.groupby("id")[["mouse", "base_um", "depth"]].first()
    F = F[["id", "base_cv", "responds", "peak_rel", "undershoot_rel"]].merge(
        info, left_on="id", right_index=True
    )
    F = F.merge(half_rate(D, events), on="id")
    first_co2 = D[D.dataset == 2].groupby("mouse").row.min()
    T = D.assign(row_from_on=D.row - D.mouse.map(first_co2), in_co2=D.dataset == 2)[
        ["id", "mouse", "row_from_on", "in_co2", "rel"]
    ]
    return S, F, T


def half_rate(D, events):
    """Qinwen's capillaries with every other stack only (~44 s apart, slower than the other imagers): peak and
    responding, averaged over the two ways of halving."""
    ev = events.set_index("mouse")
    out = []
    for i, g in D.sort_values("t_v").groupby("id"):
        e, t, r = ev.loc[g.mouse.iloc[0]], g.t_v.to_numpy(), g.rel.to_numpy()
        h = [fd.vessel_features(t[k::2], r[k::2], g.base_sd_rel.iloc[0], e.rise_s, e.off_s) for k in (0, 1)]
        out.append(dict(id=i, peak_half=np.mean([x["peak_rel"] for x in h]),
                        responds_half=np.mean([x["responds"] for x in h])))  # fmt: skip
    return pd.DataFrame(out)


def band_middle(file, depth):
    """Stella's files are per depth band ('... Depth 100-200um'), and each vessel's depth is the band's bottom:
    use the band's middle."""
    m = re.search(r"Depth (\d+)-(\d+)um", file)
    return (int(m[1]) + int(m[2])) / 2 if m else depth


def other_vessels(others):
    """The same for Stella's and Yingshan's capillaries: rows timed by OTHERS_ROW_S from their CO2 label."""
    mice, meta = pd.read_csv(others / "_mice.csv"), pd.read_csv(others / "_meta.csv")
    S = session_table(mice, lambda x: x)
    S["mouse"] = S.imager + " " + S.file.str.replace(".mat", "") + " #" + S.mouse_idx.astype(str)
    feats, traces, shifted = [], [], []
    for v in meta.itertuples():
        x = pd.read_csv(others / f"{cc.file_key(v.file)}__m{v.mouse_idx:02d}__v{v.vessel_idx:02d}.csv")
        x = x[x.Var1.notna()].reset_index(drop=True)
        col = mean_column(x)
        if not col.startswith("Mean"):
            shifted.append(f"{v.file} #{v.mouse_idx} v{v.vessel_idx}: mean found in '{col}'")
        diam = x[col].to_numpy(float)
        co2_rows = np.flatnonzero(x.Var1.astype(str).str.upper() != "AIR")
        k0, k1 = (co2_rows[0], co2_rows[-1]) if len(co2_rows) else OTHERS_PSEUDO_CO2_ROWS
        base = diam[:k0]
        base = base[~np.isnan(base)]
        if len(base) < 5 or base.mean() > cc.MAX_CAPILLARY_UM:
            continue
        rel = diam / base.mean()
        sd = np.std(base, ddof=1) / base.mean()
        rows = np.arange(len(x))
        f = fd.vessel_features(rows * OTHERS_ROW_S, rel, sd, k0 * OTHERS_ROW_S, k1 * OTHERS_ROW_S)
        sess = S[(S.file == v.file) & (S.mouse_idx == v.mouse_idx)].iloc[0]
        vid = f"{sess.mouse} v{v.vessel_idx}"
        feats.append(dict(id=vid, mouse=sess.mouse, base_um=base.mean(), depth=band_middle(v.file, v.depth), base_cv=sd,
                          responds=f["responds"], peak_rel=f["peak_rel"],
                          undershoot_rel=f["undershoot_rel"]))  # fmt: skip
        traces.append(pd.DataFrame(dict(id=vid, mouse=sess.mouse, row_from_on=rows - k0,
                                        in_co2=(rows >= k0) & (rows <= k1), rel=rel)))  # fmt: skip
    S.attrs["shifted"] = shifted
    return S, pd.DataFrame(feats), pd.concat(traces, ignore_index=True)


def load_all(export, others):
    S1, F1, T1 = qinwen_vessels(export)
    S2, F2, T2 = other_vessels(others)
    S = pd.concat([S1, S2], ignore_index=True)
    S.attrs["shifted"] = S2.attrs["shifted"]
    keep = S[S.left_out == ""].set_index("mouse")[
        ["imager", "animal", "group", "Sex", "Genotype", "age_days", "Weight"]
    ]
    F = pd.concat([F1, F2], ignore_index=True).join(keep, on="mouse", how="inner")
    T = pd.concat([T1, T2], ignore_index=True).join(keep, on="mouse", how="inner")
    return S, F, T


# ---------------------------------------------------------------- comparisons


def animal_table(F):
    """One row per animal and group: Mike's 'each data point is an animal'."""
    g = F.groupby(["group", "imager", "animal"])
    out = g.agg(
        sessions=("mouse", "nunique"),
        capillaries=("id", "size"),
        peak_median=("peak_rel", "median"),
        responding=("responds", "mean"),
        baseline_sd=("base_cv", "median"),
        baseline_um=("base_um", "median"),
        depth_median=("depth", "median"),
        sex=("Sex", "first"),
        genotype=("Genotype", "first"),
        age_days=("age_days", "median"),
    )
    return out.round(3).reset_index()


def imager_summary(F, A):
    """Per group and imager: animals, capillaries, and medians over animals."""
    out = A.groupby(["group", "imager"]).agg(
        animals=("animal", "size"),
        sessions=("sessions", "sum"),
        capillaries=("capillaries", "sum"),
        peak=("peak_median", "median"),
        peak_lo=("peak_median", "min"),
        peak_hi=("peak_median", "max"),
        responding=("responding", "median"),
        baseline_sd=("baseline_sd", "median"),
    )
    depth = F.groupby(["group", "imager"]).depth.agg(depth_min="min", depth_median="median", depth_max="max")
    out = out.join(depth).reset_index()
    out["group"] = pd.Categorical(out.group, GROUPS)
    return out.sort_values(["group", "imager"]).round(3)


def who_table(A):
    """Who the animals are, per group and imager: imager is confounded with these."""
    g = A.groupby(["group", "imager"])
    out = g.agg(
        animals=("animal", "size"),
        female=("sex", lambda x: (x == "Female").sum()),
        genotypes=("genotype", lambda x: ", ".join(f"{k} {v}" for k, v in x.value_counts().items())),
        age_min=("age_days", "min"),
        age_median=("age_days", "median"),
        age_max=("age_days", "max"),
    ).reset_index()
    out["group"] = pd.Categorical(out.group, GROUPS)
    return out.sort_values(["group", "imager"])


def checks(F, group="Light KX"):
    """Could sampling or depth explain imager differences? (1) Qinwen at half her sampling rate; (2) the peak
    model with depth added."""
    Q = F[(F.group == group) & (F.imager == "Qinwen")]
    a = Q.groupby("animal")[["peak_rel", "peak_half", "responds", "responds_half"]].agg(
        {"peak_rel": "median", "peak_half": "median", "responds": "mean", "responds_half": "mean"}
    )
    sampling = pd.DataFrame(
        dict(
            qinwen_sampling=["every stack (~22 s)", "every other stack (~44 s)"],
            peak_median_animal=[a.peak_rel.median(), a.peak_half.median()],
            responding_median_animal=[a.responds.median(), a.responds_half.median()],
        )
    ).round(3)
    L = F[F.group == group].assign(peak=lambda x: x.peak_rel - 1, depth100=lambda x: x.depth / 100)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        fit = smf.mixedlm("peak ~ C(imager, Treatment('Qinwen')) + depth100", L, groups=L["animal"]).fit(
            reml=True
        )
    ci = fit.conf_int()
    depth = pd.DataFrame(
        dict(term=fit.params.index[:-1], estimate=fit.params[:-1], ci_lo=ci[0][:-1], ci_hi=ci[1][:-1])
    ).round(3)
    return sampling, depth


def end_level(T, S):
    """CO2 sessions: how far the median capillary is from baseline over the session's last 10 stacks."""
    T = T[T.group != "Baseline (no CO2)"]
    co2_end = T[T.in_co2].groupby("mouse").row_from_on.max()
    last = T.groupby("mouse").row_from_on.max()
    late = T[T.row_from_on > T.mouse.map(last) - 10]
    lvl = late.groupby(["mouse", "id"]).rel.median().groupby("mouse").median()
    out = S.set_index("mouse").loc[lvl.index, ["imager", "group", "animal"]]
    out["co2_stacks"] = (co2_end + 1).reindex(lvl.index)
    out["stacks_after_co2"] = (last - co2_end).reindex(lvl.index)
    out["end_level"] = lvl.round(3)
    return out.reset_index().sort_values("end_level", ascending=False)


def imager_model(F, group="Light KX"):
    """All three imager pairs, capillaries nested in animals: y ~ imager + (1 | animal). Each pair comes from
    the same model refitted with a different reference, so the estimates are one model's contrasts. The overall
    row asks whether the imager belongs in the model at all (likelihood ratio)."""
    L = F[F.group == group].assign(peak=lambda x: x.peak_rel - 1, responds=lambda x: x.responds.astype(float))
    present = [i for i in IMAGERS if i in set(L.imager)]
    rows = []
    for y, label in (("peak", "peak (relative)"), ("responds", "share responding")):
        seen = set()
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            for ref in present[:-1]:
                fit = smf.mixedlm(f"{y} ~ C(imager, Treatment('{ref}'))", L, groups=L["animal"]).fit(
                    reml=True
                )
                ci = fit.conf_int()
                for k in fit.params.index:
                    if "imager" not in k:
                        continue
                    other = k.split("[T.")[1].rstrip("]")
                    if other in seen:
                        continue
                    rows.append(dict(measure=label, pair=f"{other} - {ref}", diff=fit.params[k],
                                     ci_lo=ci.loc[k, 0], ci_hi=ci.loc[k, 1], p=fit.pvalues[k]))  # fmt: skip
                seen.add(ref)
            full = smf.mixedlm(f"{y} ~ C(imager)", L, groups=L["animal"]).fit(reml=False)
            null = smf.mixedlm(f"{y} ~ 1", L, groups=L["animal"]).fit(reml=False)
        lr = 2 * (full.llf - null.llf)
        rows.append(dict(measure=label, pair="overall (imager in the model)", diff=np.nan, ci_lo=np.nan,
                         ci_hi=np.nan, p=stats.chi2.sf(lr, len(present) - 1)))  # fmt: skip
    return pd.DataFrame(rows).round(3)


def animal_level_tests(A, group="Light KX"):
    """The same question with the animal as the unit, which is the real replication: Kruskal-Wallis over the
    imagers, then each pair (Mann-Whitney), for both measures. Few animals, so this is the conservative read.
    """
    L = A[A.group == group]
    rows = []
    for col, label in (("peak_median", "peak"), ("responding", "share responding")):
        g = {k: v[col].to_numpy() for k, v in L.groupby("imager")}
        rows.append(dict(measure=label, comparison="all three (Kruskal-Wallis)",
                         n="/".join(str(len(v)) for v in g.values()), p=stats.kruskal(*g.values()).pvalue))  # fmt: skip
        names = list(g)
        for i, a in enumerate(names):
            for b in names[i + 1 :]:
                rows.append(dict(measure=label, comparison=f"{a} vs {b} (Mann-Whitney)",
                                 n=f"{len(g[a])}/{len(g[b])}", p=stats.mannwhitneyu(g[a], g[b]).pvalue))  # fmt: skip
    return pd.DataFrame(rows).round(3)


# ---------------------------------------------------------------- figures


def plot_animals(A, fig_dir):
    """Mike's slide 6: each dot an animal (median peak of its capillaries), colour = imager."""
    fig, ax = plt.subplots(figsize=(7.5, 3.6))
    rng = np.random.default_rng(1)
    for i, gname in enumerate(GROUPS):
        for j, im in enumerate(IMAGERS):
            a = A[(A.group == gname) & (A.imager == im)]
            x = i + (j - 1) * 0.22 + rng.uniform(-0.05, 0.05, len(a))
            ax.scatter(x, (a.peak_median - 1) * 100, s=16 + a.capillaries * 1.2, color=IMAGER_C[im], alpha=0.85,
                       edgecolor="white", lw=0.6)  # fmt: skip
            if len(a) > 1:
                m = (a.peak_median.median() - 1) * 100
                ax.plot(
                    [i + (j - 1) * 0.22 - 0.09, i + (j - 1) * 0.22 + 0.09], [m, m], color=IMAGER_C[im], lw=2
                )
    ax.axhline(0, color=cc.TEXT2, lw=0.6)
    ax.set_xticks(range(len(GROUPS)), GROUPS)
    ax.set_ylabel("peak dilation, median capillary (%)")
    dots = [plt.Line2D([], [], ls="", marker="o", ms=6, color=IMAGER_C[k]) for k in IMAGERS]
    ax.legend(dots, IMAGERS, frameon=False, fontsize=8, loc="upper right")
    fig.text(0.01, -0.06, "Each dot is an animal (Dura On): the median over its capillaries of the peak (highest 3-stack "
             "average, CO2 on to ~2 min after off). Dot size: number of capillaries. Bar: median over animals.",
             fontsize=8, color=cc.TEXT2)  # fmt: skip
    fig.tight_layout()
    cc._save(fig, fig_dir, "imagers_peak_per_animal")


def plot_traces(T, fig_dir):
    """Mike's slide 5, in rows: each line an animal (median capillary per row), thick while CO2 is labelled on."""
    fig, axs = plt.subplots(2, 2, figsize=(10, 5.6), sharex=True, sharey=True)
    for ax, gname in zip(axs.flat, GROUPS):
        G = T[T.group == gname]
        for (im, animal), a in G.groupby(["imager", "animal"]):
            m = a.groupby("row_from_on").agg(rel=("rel", "median"), co2=("in_co2", "mean"))
            m = m[m.index <= 45]
            ax.plot(m.index, (m.rel - 1) * 100, color=IMAGER_C[im], lw=0.9, alpha=0.8)
            c = m[m.co2 > 0.5]
            ax.plot(c.index, (c.rel - 1) * 100, color=IMAGER_C[im], lw=2.2, alpha=0.9)
        ax.axhline(0, color=cc.TEXT2, lw=0.6)
        ax.axvline(0, color=cc.TEXT2, lw=0.8, ls=":")
        n = G.groupby("imager").animal.nunique()
        ax.set_title(f"{gname} · " + ", ".join(f"{k} {v}" for k, v in n.items()), loc="left", fontsize=8.5)
    for ax in axs[1]:
        ax.set_xlabel("stacks from the first CO2 stack")
    fig.supylabel("diameter change, median capillary (%)", fontsize=9, color=cc.TEXT)
    handles = [plt.Line2D([], [], color=IMAGER_C[k], lw=2) for k in IMAGERS]
    axs[0, 0].legend(handles, IMAGERS, frameon=False, fontsize=8, loc="upper right")
    fig.text(0.01, -0.03, "Each line is an animal. Thick: stacks labelled CO2 (Qinwen: the CO2 run, 13 stacks of ~22 s). "
             "x is in stacks, not seconds: Stella's and Yingshan's stack interval is not known. Baseline animals: "
             "stack 0 is where CO2 would start.", fontsize=8, color=cc.TEXT2)  # fmt: skip
    fig.tight_layout()
    cc._save(fig, fig_dir, "imagers_traces")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--export", default=cc.DEFAULT_EXPORT, type=cc.Path, help="Qinwen's export")
    ap.add_argument("--others", default=cc.ROOT / "data" / "export_others", type=cc.Path,
                    help="Stella's and Yingshan's export (export_mat with the other files' patterns)")  # fmt: skip
    a = ap.parse_args()
    res_dir, fig_dir = cc.ROOT / "results", cc.ROOT / "figures"
    cc._style()

    S, F, T = load_all(a.export, a.others)
    A = animal_table(F)
    M = imager_summary(F, A)
    K = imager_model(F)
    P = animal_level_tests(A)
    W = who_table(A)
    C1, C2 = checks(F)
    E = end_level(T, S)
    sess_cols = ["imager", "file", "mouse", "animal", "AnesthesiaClassification", "Dura", "CO2Determination",
                 "group", "nvessels", "left_out"]  # fmt: skip
    S[sess_cols].to_csv(res_dir / "imagers_sessions.csv", index=False)
    A.to_csv(res_dir / "imagers_animals.csv", index=False)

    def block(title, df):
        return f"\n## {title}\n\n{df.to_string(index=False)}\n"

    s = [
        "# imagers.py summary (capillaries <= 6 um, Dura On; definitions: feature_definitions.py)\n",
        f"Stella's and Yingshan's rows: assumed {OTHERS_ROW_S:.0f} s apart (window lengths only).",
        "\nVessel tables with shifted headers (mean diameter located by content):\n  "
        + "\n  ".join(S.attrs["shifted"]),
        block("Sessions left out", S[S.left_out != ""][["imager", "file", "mouse", "left_out"]]),
        block("Per group and imager (medians over animals; peak, responding share and baseline SD)", M),
        block("Light KX, every imager pair: capillaries nested in animals (mixed model)", K),
        block("Light KX, the same with the animal as the unit (per-animal medians)", P),
        block("Who the animals are (age at imaging in days)", W),
        block("Check 1, sampling: Qinwen's light-KX CO2 capillaries at her rate and at half of it", C1),
        block("Check 2, depth: light-KX peak model with depth (per 100 um) added", C2),
        block("CO2 sessions: median capillary over the last 10 stacks (relative to baseline)", E),
        block("Per animal", A),
    ]
    (res_dir / "imagers_summary.txt").write_text("\n".join(s))
    plot_animals(A, fig_dir)
    plot_traces(T, fig_dir)
    print(f"Wrote {res_dir / 'imagers_summary.txt'} and the imagers_* figures")


if __name__ == "__main__":
    main()
