"""Does the imager change the CO2 response? Qinwen vs. Stella vs. Yingshan (Mike's first goal, 2026-12-13).

Write-up: reports/imager_comparison.md. Features come from feature_definitions.vessel_features (the
definitions fixed on 2026-12-13); nothing is redefined here.

Sessions: Dura On only, sorted by the metadata's AnesthesiaClassification into Mike's four groups (his slide 6):
Baseline (no CO2), Light KX, Deep KX, Deep KX redosed. Sessions still labelled "No Anesthesia" or Dura "Unknown" are
listed and left out. Where the imager has corrected the metadata, OTHERS_FIX applies the imager's answer first. Qinwen's sessions keep
capillary_co2's exclusions and anesthesia groups. Recordings in which the mouse woke up are left out (OTHERS_WOKE),
as Qinwen's waking mouse is; the summary repeats the light-KX comparison with them kept.

Stella's and Yingshan's rows have no times, only an Air / CO2_10 label (the gas switch, noted by hand; Mike's
ppt). Their rows are given an interval (row_seconds): Yingshan's are confirmed by Yingshan (2026-12-18: 30 s, 25 s on
25 Apr 2026), so Yingshan's time features are in seconds, each capillary timed at its planes within the stack
(plane_fraction). Stella's vary by session. Five of the 12 are read from the microscope's TIFFs (tiff_timing.py, Mike
2026-12-29) and have time features too, each capillary timed at the middle of its stack because its planes aren't
recorded. The other seven have no TIFFs yet: they are taken as 30 s, which only sets the length of the peak and
undershoot windows (check 8 repeats the comparison at 45 s), and their time features are left empty.

An animal can have several sessions in a group (same name and birth date, same imager); its vessels are pooled.
Names are not matched across imagers, except where the imagers confirmed one mouse (SAME_ANIMAL).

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

OTHERS_ROW_S = 30.0  # s per row: Yingshan's 10 / 10 / 20 rows for 5 / 5 / 10 min (Yingshan confirmed); assumed for Stella's  # sessions without TIFFs
STELLA_ROW_S_MAX = 45.0  # the longest interval Stella gives (2026-12-27)
TIFF_TIMING = cc.ROOT / "results" / "tiff_timing.csv"  # written by tiff_timing.py
OTHERS_ROW_S_DATE = {
    ("Yingshan", "25-Apr-2026"): 25.0
}  # 12 / 12 / 26-27 rows; more averaging elsewhere (Yingshan)
STELLA_0_100, STELLA_100_200, STELLA_200_300 = (
    f"Capillary Imaging in Depth {band}um.mat" for band in ("0-100", "100-200", "200-300")
)
# Metadata corrections from the imagers, keyed by (file, mouse_idx). Yingshan (2026-12-18): the five sessions labelled
# "No Anesthesia" got KX, and "F6 redose" is the same female F6. Stella (2026-12-22): every session was Dura On and
# light KX, and 236 got CO2; 738 was born on 5 Jan and 131 on 9 Feb (2026-12-27).
OTHERS_FIX = {
    ("Shallow kx summary.mat", 1): {"AnesthesiaClassification": "Light KX"},  # F6, 2 Jun 2026
    ("Shallow kx summary.mat", 7): {"AnesthesiaClassification": "Light KX"},  # F5, 14 Jun 2026
    ("Shallow kx summary.mat", 10): {"AnesthesiaClassification": "Light KX"},  # F4, 27 Apr 2026
    ("Deep KX summary.mat", 4): {"AnesthesiaClassification": "Deep KX"},  # M2, 20 Aug 2026, not redosed
    ("Deep KX summary.mat", 5): {"AnesthesiaClassification": "Deep KX"},  # M4, 20 Aug 2026, not redosed
    ("Deep KX summary.mat", 1): {"DateOfBirth": "09-Feb-2026"},  # 131 redose, 7 Sep 2026: 28 Mar in the file
    ("Deep KX summary.mat", 2): {"Sex": "Female"},  # F6 redose, 1 Sep 2026
    (STELLA_0_100, 4): {"Dura": "Yes"},  # 742, 19 Jul 2026
    (STELLA_100_200, 1): {"DateOfBirth": "05-Jan-2026"},  # 738, 12 Jun 2026: 1 May in the file
    (STELLA_100_200, 2): {"AnesthesiaClassification": "Light KX"},  # 736, 12 Jun 2026
    (STELLA_100_200, 3): {
        "Dura": "Yes",
        "CO2Determination": "Written CO2 in Vasometric Files",
        "DateOfImaging": "11-Jun-2026",
    },  # 236; 30 Jun in the file, 11 Jun by its images and folder
    (STELLA_100_200, 4): {"Dura": "Yes"},  # 130, 10 Jun 2026
    (STELLA_100_200, 5): {"Dura": "Yes"},  # 131, 10 Jun 2026
    (STELLA_200_300, 1): {"Dura": "Yes"},  # 131, 22 Jun 2026
    (STELLA_200_300, 2): {"AnesthesiaClassification": "Light KX"},  # 131, 23 Jul 2026
}
# One mouse imaged by two imagers: Yingshan's 131 is Stella's (Stella, 2026-12-22).
SAME_ANIMAL = {"Yingshan 131 (born 09-Feb-2026)": "Stella 131 (born 09-Feb-2026)"}
# Recordings in which the mouse woke up (Yingshan's animal roster, 2026-12-18), keyed by (file, mouse_idx): the
# whole session, or only the recording of one depth band (named in the vessel's folder). When they woke wasn't
# recorded; M7 25 Apr and F3 1 Jun stayed stable throughout (Yingshan, 2026-12-21) but stay out too (the user's call).
OTHERS_WOKE = {
    ("Shallow kx summary.mat", 3): "100-200",  # M4, 25 Apr 2026
    ("Shallow kx summary.mat", 4): None,  # M7, 25 Apr 2026
    ("Shallow kx summary.mat", 6): None,  # F5, 2 Jun 2026
    ("Shallow kx summary.mat", 8): "100-200",  # F3, 27 Apr 2026
    ("Shallow kx summary.mat", 9): None,  # F3, 1 Jun 2026
}
# Sessions that end 8% or more above baseline though the gas was off and the mouse isn't known to have woken: peak and
# responding only, their undershoot is left empty (the user's calls, 2026-12-22). In Stella's five the capillaries
# narrow after CO2, then widen again (mice perhaps close to waking, Stella says of the first three); Yingshan's M8
# never comes below +6%. This selects sessions by how they end, so what is left leans towards those that came back.
PEAK_ONLY = {
    (STELLA_0_100, 3),  # 736, 19 Jul 2026
    (STELLA_100_200, 1),  # 738, 12 Jun 2026
    (STELLA_200_300, 3),  # 736, 23 Jul 2026
    (STELLA_100_200, 2),  # 736, 12 Jun 2026
    (STELLA_100_200, 4),  # 130, 10 Jun 2026
    ("Shallow kx summary.mat", 5),  # Yingshan's M8, 25 Apr 2026
}
SUSPECT_ROI_MOUSE = (
    "20260921M7"  # v2 and v4 widen ~1.9x and ~2.9x under CO2: ROIs asked about (data overview)
)
OTHERS_PSEUDO_CO2_ROWS = (10, 19)  # "Only Baseline" sessions: rows treated as CO2 (Yingshan's usual protocol)
GROUPS = ["Baseline (no CO2)", "Light KX", "Deep KX", "Deep KX, redosed"]
IMAGERS = ["Qinwen", "Stella", "Yingshan"]
TIMES = ["onset_s", "peak_t_s", "recovery_s", "dilated_s", "undershoot_t_s"]
STACK_PLANES, PLANE_UM = 51, 2.0  # Yingshan's stacks: 51 planes, 2 um apart (the vessel sheet)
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
    s["animal"] = s.animal.replace(SAME_ANIMAL)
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


def unshift_rows(x, col):
    """Rows whose recorded mean lies outside their own lines: the row sits one column to the left (the last row of 4 of
    Stella's tables, whose mean column then holds the SD and whose SD column holds line 1). Their mean is recomputed
    from the lines. Returns the table and the (0-based) rows changed."""
    num = [c for c in x.columns if c != "Var1" and pd.api.types.is_numeric_dtype(x[c])]
    j = num.index(col)
    lines = x[num[j + 2 :]]
    bad = (x[col] < lines.min(axis=1) - 0.01) | (x[col] > lines.max(axis=1) + 0.01)
    x = x.copy()
    for i in np.flatnonzero(bad):
        row = x.loc[i, num[j + 1 :]].dropna().to_numpy(float)  # line 1 is in the SD column
        x.loc[i, num[j + 1 :]] = np.nan
        x.loc[i, num[j + 2 : j + 2 + len(row)]] = row
        x.loc[i, col], x.loc[i, num[j + 1]] = row.mean(), row.std(ddof=1)
    return x, np.flatnonzero(bad)


def plane_fraction(path, depth):
    """Where in the stack (0 = first plane, 1 = last) one of Yingshan's capillaries was imaged: the middle of its plane
    range, from the vessel's folder ('16-30-02062026'), or its depth when the folder holds no range."""
    m = re.match(r"(\d+)-(\d+)(-|$)", str(path).split("\\")[-2])
    plane = (int(m[1]) + int(m[2])) / 2 if m else depth / PLANE_UM + 1
    return float(np.clip((plane - 0.5) / STACK_PLANES, 0, 1))


def qinwen_vessels(export, stat="mean"):
    """Per-vessel features and per-row traces for Qinwen's capillaries (timing from the sensor)."""
    mice, meta, cycles = cc.load_exports(export)
    S = qinwen_sessions(mice)
    D, _ = cc.build_long(meta, cycles, mice, export, stat)
    D = cc.add_relative(D)
    D = D[D.base_um <= cc.MAX_CAPILLARY_UM]
    D = fx.add_vessel_times(D, meta, cycles)
    events = fx.event_times(cycles, cc.timing_table(cycles, export))
    F = fd.feature_table(D, events[events.mouse.isin(D.mouse.unique())])
    info = D.groupby("id")[["mouse", "base_um", "depth"]].first()
    F.loc[F.mouse.isin(list(cc.ONSET_NOT_IMAGED)), ["onset_s", "dilated_s"]] = np.nan
    F = F[["id", "base_cv", "responds", "responds_2sd", "peak_rel", "undershoot_rel", *TIMES]].merge(
        info, left_on="id", right_index=True
    )
    F["undershoot_any"] = F.undershoot_rel  # before PEAK_ONLY, which holds none of Qinwen's
    F = F.merge(half_rate(D, events), on="id")
    first_co2 = D[D.dataset == 2].groupby("mouse").row.min()
    ev = events.set_index("mouse")
    T = D.assign(
        row_from_on=D.row - D.mouse.map(first_co2),
        in_co2=D.dataset == 2,
        t_rise=D.t_v - D.mouse.map(ev.rise_s),
        t_rec=D.t_v - D.mouse.map(ev.rec_s),
    )[["id", "mouse", "row_from_on", "in_co2", "rel", "t_rise", "t_rec"]]
    return S, F, T


def half_rate(D, events):
    """Qinwen's capillaries with every other stack only (~44 s apart, slower than the other imagers): peak and
    responding, averaged over the two ways of halving."""
    ev = events.set_index("mouse")
    out = []
    for i, g in D.sort_values("t_v").groupby("id"):
        e, t, r = ev.loc[g.mouse.iloc[0]], g.t_v.to_numpy(), g.rel.to_numpy()
        b = g.dataset.to_numpy() == 1
        h = [fd.vessel_features(t[k::2], r[k::2], b[k::2], e.rise_s, e.cone_s, e.rec_s) for k in (0, 1)]
        out.append(dict(id=i, peak_half=np.mean([x["peak_rel"] for x in h]),
                        responds_half=np.mean([x["responds"] for x in h])))  # fmt: skip
    return pd.DataFrame(out)


def band_middle(file, depth):
    """Stella's files are per depth band ('... Depth 100-200um'), and each vessel's depth is the band's bottom:
    use the band's middle."""
    m = re.search(r"Depth (\d+)-(\d+)um", file)
    return (int(m[1]) + int(m[2])) / 2 if m else depth


def fix_metadata(mice):
    """Apply the imagers' corrections (OTHERS_FIX) to the exported session metadata."""
    mice = mice.copy()
    for (file, idx), cols in OTHERS_FIX.items():
        hit = (mice.file == file) & (mice.mouse_idx == idx)
        assert hit.sum() == 1, (file, idx)
        for c, v in cols.items():
            mice.loc[hit, c] = v
    return mice


def row_seconds(imager, date):
    return OTHERS_ROW_S_DATE.get((imager, date), OTHERS_ROW_S)


def stella_intervals():
    """Seconds per row of Stella's sessions with TIFFs, by (file, mouse_idx)."""
    r = pd.read_csv(TIFF_TIMING)
    r = r[(r.imager == "Stella") & r.file.notna()]
    return {(f, int(i)): s for f, i, s in zip(r.file, r.mouse_idx, r.interval_s)}


def woke_recording(file, idx, path):
    """Was this vessel imaged in a recording in which the mouse woke up (OTHERS_WOKE)?"""
    if (file, idx) not in OTHERS_WOKE:
        return False
    band = OTHERS_WOKE[(file, idx)]
    return band is None or f"-{band}" in str(path).split("\\")[-2]


def other_vessels(others, stat="mean", stella_s=OTHERS_ROW_S):
    """The same for Stella's and Yingshan's capillaries: rows timed by row_seconds from their CO2 label. The recovery
    starts with the first row after CO2, and CO2 off is taken as the same moment (one continuous recording).
    stella_s: seconds per row for Stella's sessions without TIFFs, which get no time features.
    """
    tiff = stella_intervals()
    mice, meta = fix_metadata(pd.read_csv(others / "_mice.csv")), pd.read_csv(others / "_meta.csv")
    S = session_table(mice, lambda x: x)
    S["mouse"] = S.imager + " " + S.file.str.replace(".mat", "") + " #" + S.mouse_idx.astype(str)
    feats, traces, shifted, moved = [], [], [], []
    for v in meta.itertuples():
        x = pd.read_csv(others / f"{cc.file_key(v.file)}__m{v.mouse_idx:02d}__v{v.vessel_idx:02d}.csv")
        x = x[x.Var1.notna()].reset_index(drop=True)
        col = mean_column(x)
        if not col.startswith("Mean"):
            shifted.append(f"{v.file} #{v.mouse_idx} v{v.vessel_idx}: mean found in '{col}'")
        x, rows_moved = unshift_rows(x, col)
        moved += [f"{v.file} #{v.mouse_idx} v{v.vessel_idx}: row {i + 1} of {len(x)}" for i in rows_moved]
        diam = cc.row_diameter(x, col, stat)
        co2_rows = np.flatnonzero(x.Var1.astype(str).str.upper() != "AIR")
        k0, k1 = (co2_rows[0], co2_rows[-1]) if len(co2_rows) else OTHERS_PSEUDO_CO2_ROWS
        base = diam[:k0]
        base = base[~np.isnan(base)]
        if len(base) < 5 or base.mean() > cc.MAX_CAPILLARY_UM:
            continue
        rel = diam / base.mean()
        sd = np.std(base, ddof=1) / base.mean()
        rows = np.arange(len(x))
        sess = S[(S.file == v.file) & (S.mouse_idx == v.mouse_idx)].iloc[0]
        if sess.imager == "Stella":
            timed, place = (
                v.file,
                v.mouse_idx,
            ) in tiff, 0.5  # its planes aren't recorded: middle of the stack
            dt = tiff.get((v.file, v.mouse_idx), stella_s)
        else:
            timed, place = True, plane_fraction(v.path, v.depth)
            dt = row_seconds(sess.imager, sess.DateOfImaging)
        t = (rows + place) * dt
        rise, rec = k0 * dt, (k1 + 1) * dt
        f = fd.vessel_features(t, rel, rows < k0, rise, rec, rec)
        if not timed:
            f.update({c: np.nan for c in TIMES})
        if (v.file, v.mouse_idx) in PEAK_ONLY:
            f.update(recovery_s=np.nan, dilated_s=np.nan, undershoot_t_s=np.nan)
        vid = f"{sess.mouse} v{v.vessel_idx}"
        woke = woke_recording(v.file, v.mouse_idx, v.path)
        feats.append(dict(id=vid, mouse=sess.mouse, base_um=base.mean(), depth=band_middle(v.file, v.depth), base_cv=sd,
                          responds=f["responds"], responds_2sd=f["responds_2sd"],
                          peak_rel=f["peak_rel"], **{c: f[c] for c in TIMES},
                          undershoot_rel=np.nan if (v.file, v.mouse_idx) in PEAK_ONLY else f["undershoot_rel"],
                          undershoot_any=f["undershoot_rel"], timed=timed, woke=woke))  # fmt: skip
        traces.append(pd.DataFrame(dict(id=vid, mouse=sess.mouse, row_from_on=rows - k0,
                                        in_co2=(rows >= k0) & (rows <= k1), rel=rel, woke=woke,
                                        t_rise=t - rise if timed else np.nan, t_rec=t - rec if timed else np.nan)))  # fmt: skip
    S.attrs["shifted"], S.attrs["moved"] = shifted, moved
    return S, pd.DataFrame(feats), pd.concat(traces, ignore_index=True)


def load_all(export, others, keep_woke=False, stat="mean", stella_s=OTHERS_ROW_S):
    """Sessions, per-capillary features and per-row traces of all three imagers. Recordings in which the mouse
    woke up are dropped unless keep_woke (then a 'woke' column marks them). stat: each stack's diameter is the mean
    over the measuring lines, or their median. stella_s: seconds per row for Stella's sessions without TIFFs.
    """
    S1, F1, T1 = qinwen_vessels(export, stat)
    S2, F2, T2 = other_vessels(others, stat, stella_s)
    S = pd.concat([S1, S2], ignore_index=True)
    S.attrs.update(S2.attrs)
    keep = S[S.left_out == ""].set_index("mouse")[
        ["imager", "animal", "group", "Sex", "Genotype", "age_days", "Weight"]
    ]
    F = pd.concat([F1, F2], ignore_index=True).join(keep, on="mouse", how="inner")
    T = pd.concat([T1, T2], ignore_index=True).join(keep, on="mouse", how="inner")
    F["timed"] = F.timed.fillna(True).astype(bool)  # Qinwen's all are
    F["woke"], T["woke"] = F.woke.fillna(False).astype(bool), T.woke.fillna(False).astype(bool)
    if not keep_woke:
        F, T = F[~F.woke].drop(columns="woke"), T[~T.woke].drop(columns="woke")
    return S, F, T


# ---------------------------------------------------------------- comparisons


def animal_table(F):
    """One row per animal and group: Mike's 'each data point is an animal'."""
    g = F.groupby(["group", "imager", "animal"])
    out = g.agg(
        sessions=("mouse", "nunique"),
        capillaries=("id", "size"),
        timed=("timed", "sum"),
        peak_median=("peak_rel", "median"),
        responding=("responds", "mean"),
        responding_2sd=("responds_2sd", "mean"),
        **{c: (c, "median") for c in TIMES},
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
        responding_2sd=("responding_2sd", "median"),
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
    """Could sampling or depth explain imager differences? (1) Qinwen at half his sampling rate; (2) the peak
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


def responding_checks(F, group="Light KX"):
    """Is the lower share responding of one imager just noise or peak size? (1) The share per imager over all
    capillaries; (2) the Stella - Yingshan gap with baseline noise, then also peak, added to the model; (3) peak
    against depth within each imager (Spearman, capillaries)."""
    L = F[F.group == group].assign(
        responds=lambda x: x.responds.astype(float),
        peak=lambda x: x.peak_rel - 1,
        noise=lambda x: x.base_cv * 100,
    )
    share = L.groupby("imager").agg(capillaries=("id", "size"), responding=("responds", "mean"))
    share["peak_depth_spearman_r"] = [
        stats.spearmanr(g.depth, g.peak_rel).statistic for _, g in L.groupby("imager")
    ]
    rows = []
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        for extra in ("", " + noise", " + noise + peak"):
            fit = smf.mixedlm(f"responds ~ C(imager, Treatment('Stella')){extra}", L, groups=L["animal"]).fit(
                reml=True
            )
            k = "C(imager, Treatment('Stella'))[T.Yingshan]"
            ci = fit.conf_int().loc[k]
            rows.append(dict(model="responds ~ imager" + extra, yingshan_minus_stella=fit.params[k],
                             ci_lo=ci[0], ci_hi=ci[1], p=fit.pvalues[k]))  # fmt: skip
    return share.round(3).reset_index(), pd.DataFrame(rows).round(3)


def end_level(T, S):
    """CO2 sessions: how far the median capillary is from baseline over the session's last 10 stacks, over its last
    3, and at its lowest after CO2 (a session can come back and then widen again)."""
    T = T[T.group != "Baseline (no CO2)"]
    co2_end = T[T.in_co2].groupby("mouse").row_from_on.max()
    last = T.groupby("mouse").row_from_on.max()
    late = T[T.row_from_on > T.mouse.map(last) - 10]
    lvl = late.groupby(["mouse", "id"]).rel.median().groupby("mouse").median()
    out = S.set_index("mouse").loc[lvl.index, ["imager", "group", "animal"]]
    out["co2_stacks"] = (co2_end + 1).reindex(lvl.index)
    out["stacks_after_co2"] = (last - co2_end).reindex(lvl.index)
    out["end_level"] = lvl.round(3)
    after = T[T.row_from_on > T.mouse.map(co2_end)].groupby(["mouse", "row_from_on"]).rel.median()
    out["last_3"] = after.groupby("mouse").apply(lambda x: x.iloc[-3:].median()).round(3)
    out["lowest_after_co2"] = after.groupby("mouse").min().round(3)
    return out.reset_index().sort_values("end_level", ascending=False)


def imager_model(F, group="Light KX"):
    """All three imager pairs, capillaries nested in animals: y ~ imager + (1 | animal). Each pair comes from
    the same model refitted with a different reference, so the estimates are one model's contrasts. The overall
    row asks whether the imager belongs in the model at all (likelihood ratio)."""
    L = F[F.group == group].assign(peak=lambda x: x.peak_rel - 1, responds=lambda x: x.responds.astype(float),
                                         responds_2sd=lambda x: x.responds_2sd.astype(float))  # fmt: skip
    present = [i for i in IMAGERS if i in set(L.imager)]
    rows = []
    for y, label in (("peak", "peak (relative)"), ("responds", "share responding"),
                     ("responds_2sd", "share responding, 2-SD rule")):  # fmt: skip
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
    imagers (when there are three), then each pair (Mann-Whitney), for both measures. Few animals, so this is the conservative read.
    """
    L = A[A.group == group]
    rows = []
    for col, label in (("peak_median", "peak"), ("responding", "share responding"),
                       ("responding_2sd", "share responding, 2-SD rule")):  # fmt: skip
        g = {k: v[col].to_numpy() for k, v in L.groupby("imager")}
        if len(g) > 2:
            rows.append(dict(measure=label, comparison="all three (Kruskal-Wallis)",
                             n="/".join(str(len(v)) for v in g.values()), p=stats.kruskal(*g.values()).pvalue))  # fmt: skip
        names = list(g)
        for i, a in enumerate(names):
            for b in names[i + 1 :]:
                rows.append(dict(measure=label, comparison=f"{a} vs {b} (Mann-Whitney)",
                                 n=f"{len(g[a])}/{len(g[b])}", p=stats.mannwhitneyu(g[a], g[b]).pvalue))  # fmt: skip
    return pd.DataFrame(rows).round(3)


def interval_check(F, F_other):
    """Stella's peak and undershoot sizes under two stack intervals: the interval sets how many rows the windows
    after CO2 hold, so a longer one can only move an extreme that falls in the rows cut off."""
    a, b = (f[f.imager == "Stella"].set_index("id") for f in (F, F_other))
    med = [f.groupby("animal")[["peak_rel", "undershoot_rel"]].median() for f in (a, b)]
    rows = []
    for col in ("peak_rel", "undershoot_rel"):
        d = (b[col] - a[col]).abs().dropna() * 100
        lo, hi = ((m[col].median() - 1) * 100 for m in med)
        rows.append(dict(feature=col, capillaries=len(d), changed=(d > 1e-9).sum(), largest_change=round(d.max(), 1),
                         largest_animal_change=round((med[1][col] - med[0][col]).abs().max() * 100, 1),
                         median_animal=round(lo, 1), median_animal_other=round(hi, 1)))  # fmt: skip
    return pd.DataFrame(rows)


def times_table(A):
    """The time features in seconds (Stella's: the sessions with TIFFs): median and range over animals."""
    rows = []
    for (g, im), a in A[A.group.isin(["Light KX", "Deep KX"])].groupby(["group", "imager"]):
        for c in TIMES:
            v = a[c].dropna()
            rows.append(
                dict(
                    group=g,
                    imager=im,
                    feature=c,
                    animals=len(v),
                    median=v.median(),
                    low=v.min(),
                    high=v.max(),
                )
            )
    return pd.DataFrame(rows).round(0)


def stella_times(F):
    """Stella's sessions with TIFFs, one row each: the time features' medians over capillaries."""
    f = F[(F.imager == "Stella") & F.timed]
    return f.groupby(["mouse", "animal"])[TIMES].median().round(0).reset_index()


def times_tests(A):
    """Each pair of imagers on each time feature, the animal as the unit (Mann-Whitney)."""
    rows = []
    for g in ("Light KX", "Deep KX"):
        for x, y in (("Qinwen", "Yingshan"), ("Qinwen", "Stella"), ("Stella", "Yingshan")):
            for c in TIMES:
                a, b = (A[(A.group == g) & (A.imager == im)][c].dropna() for im in (x, y))
                if len(a) and len(b):
                    p = stats.mannwhitneyu(a, b).pvalue
                    rows.append(dict(group=g, pair=f"{x} vs {y}", feature=c, n=f"{len(a)}/{len(b)}", p=p))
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
             "x is in stacks, not seconds: seven of Stella's sessions have no stack interval yet. Baseline animals: "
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

    S, F_all, T_all = load_all(a.export, a.others, keep_woke=True)
    F, T = F_all[~F_all.woke].drop(columns="woke"), T_all[~T_all.woke].drop(columns="woke")
    woke = F_all[F_all.woke].groupby(["imager", "group", "animal", "mouse"]).size().rename("capillaries")
    A = animal_table(F)
    M = imager_summary(F, A)
    K = imager_model(F)
    P = animal_level_tests(A)
    K_deep, P_deep = imager_model(F, "Deep KX"), animal_level_tests(A, "Deep KX")
    K_deep_m7 = imager_model(F[~F.mouse.str.contains(SUSPECT_ROI_MOUSE)], "Deep KX")
    rising = S[
        [(f, i) in PEAK_ONLY and im == "Stella" for f, i, im in zip(S.file, S.mouse_idx, S.imager)]
    ].mouse
    F_flat = F[~F.mouse.isin(rising)]
    K_flat, P_flat = imager_model(F_flat), animal_level_tests(animal_table(F_flat))
    _, F_45, _ = load_all(a.export, a.others, stella_s=STELLA_ROW_S_MAX)
    K_45, P_45, D_45 = imager_model(F_45), animal_level_tests(animal_table(F_45)), interval_check(F, F_45)
    W = who_table(A)
    C1, C2 = checks(F)
    C3, C4 = responding_checks(F)
    E = end_level(T_all, S)
    E["woke"] = E.mouse.map(T_all.groupby("mouse").woke.mean().round(2))
    A_all = animal_table(F_all)
    M_all = imager_summary(F_all, A_all).query("group == 'Light KX'")
    K_all, P_all = imager_model(F_all), animal_level_tests(A_all)
    sess_cols = ["imager", "file", "mouse", "animal", "AnesthesiaClassification", "Dura", "CO2Determination",
                 "group", "nvessels", "left_out"]  # fmt: skip
    S[sess_cols].to_csv(res_dir / "imagers_sessions.csv", index=False)
    A.to_csv(res_dir / "imagers_animals.csv", index=False)

    def block(title, df):
        return f"\n## {title}\n\n{df.to_string(index=False)}\n"

    s = [
        "# imagers.py summary (capillaries <= 6 um, Dura On; definitions: feature_definitions.py)\n",
        f"Rows {OTHERS_ROW_S:.0f} s apart (Yingshan's confirmed; 25 Apr 2026: 25 s). Stella's, from the TIFFs: "
        + "; ".join(
            f"{f.replace('.mat', '')} #{i} {s:.1f} s" for (f, i), s in sorted(stella_intervals().items())
        )
        + f". Stella's other sessions are taken as {OTHERS_ROW_S:.0f} s, for window lengths only (check 8).",
        "\nPeak only, undershoot left out (end 8-17% above baseline): "
        + "; ".join(f"{f.replace('.mat', '')} #{i}" for f, i in sorted(PEAK_ONLY)),
        "\nVessel tables with shifted headers (mean diameter located by content):\n  "
        + "\n  ".join(S.attrs["shifted"]),
        "\nRows shifted one column to the left (mean recomputed from the lines):\n  "
        + "\n  ".join(S.attrs["moved"]),
        block("Sessions left out", S[S.left_out != ""][["imager", "file", "mouse", "left_out"]]),
        block("Capillaries left out: the mouse woke up during their recording", woke.reset_index()),
        block("Per group and imager (medians over animals; peak, responding share and baseline SD)", M),
        block("Light KX, every imager pair: capillaries nested in animals (mixed model)", K),
        block("Light KX, the same with the animal as the unit (per-animal medians)", P),
        block(
            "Deep KX, Qinwen vs. Yingshan (Stella has none): capillaries nested in animals (mixed model)",
            K_deep,
        ),
        block("Deep KX, the same with the animal as the unit (per-animal medians)", P_deep),
        block(
            f"Check 6, deep KX without {SUSPECT_ROI_MOUSE} (v2, v4 widen 1.9x and 2.9x; ROIs under question)",
            K_deep_m7,
        ),
        block(
            "Time features in s (medians and range over animals; Stella: sessions with TIFFs)", times_table(A)
        ),
        block("Time features, every imager pair, animals as the unit (Mann-Whitney)", times_tests(A)),
        block("Time features in s, Stella's capillaries by session (medians)", stella_times(F)),
        block("Who the animals are (age at imaging in days)", W),
        block("Check 1, sampling: Qinwen's light-KX CO2 capillaries at his rate and at half of it", C1),
        block("Check 2, depth: light-KX peak model with depth (per 100 um) added", C2),
        block(
            "Check 3, light KX per imager: share responding over capillaries; peak vs. depth (Spearman)", C3
        ),
        block(
            "Check 4, light-KX share responding: Yingshan - Stella with baseline noise (%) and peak added", C4
        ),
        block("Check 5, waking recordings kept: light KX per imager", M_all),
        block("Check 5, waking recordings kept: light KX, every imager pair (mixed model)", K_all),
        block("Check 5, waking recordings kept: light KX, animal as the unit", P_all),
        block("Check 7, Stella's five late-rising sessions left out: light KX, every imager pair", K_flat),
        block("Check 7, Stella's five late-rising sessions left out: light KX, animal as the unit", P_flat),
        block(
            f"Check 8, Stella's sessions without TIFFs {STELLA_ROW_S_MAX:.0f} s per row instead of {OTHERS_ROW_S:.0f}: what changes, over "
            "Stella's capillaries (points of baseline)",
            D_45,
        ),
        block(f"Check 8, Stella's rows {STELLA_ROW_S_MAX:.0f} s apart: light KX, every imager pair", K_45),
        block(f"Check 8, Stella's rows {STELLA_ROW_S_MAX:.0f} s apart: light KX, animal as the unit", P_45),
        block(
            "CO2 sessions, waking recordings included: median capillary over the last 10 stacks, over the "
            "last 3, and at its lowest after CO2 (relative to baseline); woke = share of its capillaries from a waking recording",
            E,
        ),
        block("Per animal", A),
    ]
    (res_dir / "imagers_summary.txt").write_text("\n".join(s))
    plot_animals(A, fig_dir)
    plot_traces(T, fig_dir)
    print(f"Wrote {res_dir / 'imagers_summary.txt'} and the imagers_* figures")


if __name__ == "__main__":
    main()
