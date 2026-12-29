"""Fast checks on synthetic inputs; they do not read the real data."""

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import capillary_co2 as cc  # noqa: E402


def test_sustained_needs_consecutive_run():
    assert cc.sustained([1, 1, 1], k=3)
    assert not cc.sustained([1, 1, 0, 1, 1, 0, 1, 1], k=3)
    assert cc.sustained([0, 1, 0, 1, 1, 1, 0], k=3)


def test_co2_timing_is_first_and_last_reading_at_9_pct():
    t = np.arange(0, 1200.0)
    c = np.full_like(t, 0.04)
    c[(t >= 300) & (t < 330)] = np.linspace(0, 10, 30)  # 30-s rise: 9% is reached at 327 s
    c[(t >= 330) & (t < 640)] = 10.0
    r = cc.co2_timing(t, c, ds1_end=290, ds2_start=300, ds2_end=600)
    assert r["co2_on_s"] == 327 and r["co2_off_s"] == 639
    assert abs(r["plateau_pct"] - 10) < 1e-9 and r["washout_s"] == 1 and r["max_pct"] == 10
    assert r["co2_rise_s"] == 301 and r["rise_to_9_s"] == 26  # first reading >= 0.1% of the climb


def test_co2_clear_is_first_reading_below_1_pct_after_9_pct():
    t = np.arange(0, 1200.0)
    c = np.full_like(t, 0.04)
    c[(t >= 300) & (t < 640)] = 10.0
    fall = t >= 640
    c[fall] = 0.04 + 10 * np.exp(-(t[fall] - 640) / 20)  # 10% -> 1% takes 20 * ln(10 / 0.96) = 46.9 s
    r = cc.co2_timing(t, c, ds1_end=290, ds2_start=300, ds2_end=600)
    assert r["co2_off_s"] == 642 and r["co2_clear_s"] == 687 and r["washout_s"] == 45
    assert cc.co2_note(r["plateau_pct"], r["max_pct"], r["rise_to_9_s"]) == ""
    assert cc.co2_note(10.4, 13.0, 94) == "slow rise: 94 s from rise start to 9%"


def test_co2_rise_start_is_the_unbroken_climb_to_9_pct():
    t = np.arange(0, 1200.0)
    c = np.full_like(t, 0.04)
    c[100:103] = 0.5  # a brief blip back to room air is not the rise
    c[(t >= 310) & (t < 360)] = 7.0  # a shelf at 7% before 9% is part of the climb
    c[(t >= 360) & (t < 640)] = 10.0
    r = cc.co2_timing(t, c, ds1_end=290, ds2_start=300, ds2_end=600)
    assert r["co2_rise_s"] == 310 and r["co2_on_s"] == 360 and r["rise_to_9_s"] == 50


def test_co2_timing_just_under_10_pct_is_kept_with_a_note():
    t = np.arange(0, 1200.0)
    c = np.full_like(t, 0.04)
    c[(t >= 320) & (t < 640)] = 9.7
    r = cc.co2_timing(t, c, ds1_end=290, ds2_start=300, ds2_end=600)
    assert r["co2_on_s"] == 320 and r["co2_off_s"] == 639
    assert cc.co2_note(r["plateau_pct"], r["max_pct"]) == "sensor peaks at 9.7%"


def test_co2_timing_never_at_9_pct():
    t = np.arange(0, 1200.0)
    c = np.full_like(t, 0.04)
    c[(t >= 320) & (t < 640)] = 6.8
    r = cc.co2_timing(t, c, ds1_end=290, ds2_start=300, ds2_end=600)
    assert np.isnan(r["co2_on_s"]) and np.isnan(r["co2_off_s"]) and np.isnan(r["washout_s"])
    assert r["co2_rise_s"] == 320  # still marked: CO2 did arrive
    assert "no ~10% period" in cc.co2_note(r["plateau_pct"], r["max_pct"])
    assert cc.co2_note(13.4, 13.6) == "plateau 13.4%"


def test_heatmap_cells_leave_the_run_breaks_empty():
    c = pd.DataFrame(
        dict(dataset=[1, 1, 2, 2], stack=[1, 2, 1, 2], t_start_s=[0, 22, 60, 82], t_end_s=[20, 42, 80, 102])
    )
    edges, vals = cc._cell_edges(c, np.array([[1.0, 2.0, 3.0, 4.0]]))
    assert list(edges) == [0, 22, 42, 60, 82, 102]
    assert np.isnan(vals[0, 2]) and list(vals[0, [0, 1, 3, 4]]) == [1, 2, 3, 4]


def test_relative_diameter_is_one_over_baseline():
    rows = []
    for ds, n in ((1, 13), (2, 13), (3, 26)):
        for s in range(1, n + 1):
            rows.append(dict(id="m_v1", dataset=ds, stack=s, diam=4.0 if ds != 2 else 4.8))
    D = cc.add_relative(pd.DataFrame(rows))
    assert np.allclose(D[D.dataset == 1].rel, 1)
    assert np.allclose(D[D.dataset == 2].rel, 1.2)
    assert set(D.phase) == {"B", "C_early", "C_late", "R_early", "R_mid", "R_late"}


def test_phase_labels():
    assert cc.phase_label(1, 13) == "B"
    assert cc.phase_label(2, 4) == "C_early" and cc.phase_label(2, 5) == "C_late"
    assert (
        cc.phase_label(3, 8) == "R_early"
        and cc.phase_label(3, 9) == "R_mid"
        and cc.phase_label(3, 17) == "R_late"
    )


def test_animal_id_and_control_check():
    assert cc.animal_id("20260921M7") == "M7" and cc.animal_id("20260831M3") == "M3"
    mice = pd.DataFrame(
        dict(
            mouse=["20260831M3", "20260921M7", "20260920M2", "20260920M1"],
            file="f",
            CO2Determination=[
                "Only Baseline",
                "CO2 Sensor - Tiff Avg",
                "Only Baseline",
                "CO2 Sensor - Tiff Avg",
            ],
            nvessels=1,
        )
    )
    assert cc.control_check(mice).mouse.tolist() == ["20260921M7", "20260920M2"]


def test_first_run_and_band_center():
    import features as ft

    t = np.arange(6.0)
    assert ft.first_run(t, [0, 1, 0, 1, 1, 0], 1) == 1 and ft.first_run(t, [0, 1, 0, 1, 1, 0], 2) == 3
    assert np.isnan(ft.first_run(t, [0, 0, 0, 0, 0, 0], 1))
    assert ft.band_center(r"Z:\x\roi\31-60\5.csv") == 45.5 and np.isnan(ft.band_center("no band"))
    assert ft.band_center(r"Z:\x\roi\45\1.csv") == 45.0  # 20260921M8's single-number band folders


def test_file_decides_anes_and_onset_mask():
    assert cc.anes_group("Qh_deep KX_.mat", "20260920M4") == "deep"
    assert cc.anes_group("Qh_deep KX_.mat", "20260920M1") == "deep"
    import features as ft

    F = pd.DataFrame(dict(mouse=["20260921M6", "x"], group="deep/CO2", co2=True, onset_z2x2_s=[40.0, 50.0],
                          onset_z2_s=40.0, onset_fit_s=30.0, dilated_s=300.0, peak_rel=1.2, peak_z=5.0,
                          peak_after_off_s=0.0, recovery_after_off_s=60.0, recovery2_after_off_s=60.0))  # fmt: skip
    M = ft.mouse_medians(F).set_index("mouse")
    assert np.isnan(M.loc["20260921M6", "onset_z2_s"]) and M.loc["20260921M6", "peak_rel"] == 1.2
    assert M.loc["x", "onset_z2x2_s"] == 50.0


def test_fit_onset_recovers_synthetic_response():
    import features as ft

    t = np.arange(-300, 900, 22.0)
    y = ft.response_model(t, 0.15, 30.0, 60.0, 40.0, 300.0)
    r = ft.fit_onset(t, y + np.random.default_rng(0).normal(0, 0.005, len(t)), 300.0)
    true_onset = 30 - 60 * np.log(1 - 0.1 * (1 - np.exp(-300 / 60)))
    assert abs(r["fit_peak"] - 0.15 * (1 - np.exp(-5))) < 0.02 and abs(r["onset_fit_s"] - true_onset) < 15


def test_single_noisy_stack_and_undershoot():
    import feature_definitions as fd

    t = np.arange(-286.0, 900.0, 22.0)  # one row every 22 s (0, 22, 44, ...); CO2 rise start 0, CO2 off 300
    rel, base = np.ones_like(t), t < 0
    rel[(t >= 66) & (t <= 286)] = 1.2
    rel[t == 154] = 1.0  # one low stack during CO2: not a recovery
    rel[(t >= 506) & (t <= 550)] = 0.94  # 3 low stacks in the recovery recording
    f = fd.vessel_features(t, rel, base, 0.0, 300.0, 310.0)
    assert f["responds"] and f["responds_2sd"] and f["onset_s"] == 44 and f["peak_t_s"] == 88
    assert f["recovery_s"] == 330 - 310  # first average with no dilated stack
    assert abs(f["undershoot_rel"] - 0.94) < 1e-9 and f["undershoot_t_s"] == 528 - 310


def test_time_features_empty_without_a_response():
    import feature_definitions as fd

    t = np.arange(-286.0, 900.0, 22.0)
    rel, base = np.where(t < 0, 1.0, 0.99), t < 0
    f = fd.vessel_features(t, rel, base, 0.0, 300.0, 310.0)
    assert not f["responds"] and all(
        np.isnan(f[k]) for k in ("onset_s", "peak_t_s", "recovery_s", "dilated_s")
    )


def test_mean_column_found_by_content_and_band_middle():
    import imagers as im

    good = pd.DataFrame(
        dict(Var1="AIR", Frame=[1, 2], Mean=[3.0, 4.0], SD=[0.1, 0.2], Line1=[2.0, 3.0], Line2=[4.0, 5.0])
    )
    assert im.mean_column(good) == "Mean"
    # headers one place left of the data, as in 4 of Yingshan's tables: the mean sits under 'Frame'
    shifted = pd.DataFrame(
        dict(Var1="AIR", Frame=[3.0, 4.0], Mean=[0.1, 0.2], SD=[2.0, 3.0], Line1=[4.0, 5.0], Line2=[4.0, 5.0])
    )
    assert im.mean_column(shifted) == "Frame"
    assert im.band_middle("Capillary Imaging in Depth 100-200um.mat", 200) == 150
    assert im.band_middle("Shallow kx summary.mat", 120) == 120


def test_session_group_follows_metadata_not_the_file():
    import imagers as im

    assert im.session_group(True, "Light KX", False) == "Light KX"
    assert im.session_group(True, "Deep KX", True) == "Deep KX, redosed"
    assert im.session_group(False, "Deep KX", False) == "Baseline (no CO2)"  # no CO2 wins over the anesthesia


def test_exact_spearman_is_not_the_asymptotic_one():
    import correlations as co

    r, p = co.exact_spearman([1, 2, 3, 4], [1, 2, 3, 4])  # a perfect ordering of 4 points
    assert r == 1.0 and abs(p - 2 / 24) < 1e-9  # exact two-sided p = 0.083, not the asymptotic 0
    r, p = co.exact_spearman([1, 2, 3, 4, 5, 6], [2, 1, 4, 3, 6, 5])
    assert r > 0.8 and 0.01 < p < 0.1
    assert np.isnan(co.exact_spearman([1, 2], [1, 2])[1])  # too few points to say anything


def test_within_animal_centring_removes_between_animal_differences():
    import correlations as co

    F = pd.DataFrame(dict(group="Light KX", imager="X", animal=["a"] * 3 + ["b"] * 3,
                          peak_rel=1.1, undershoot_rel=0.95, base_um=[3.0, 4.0, 5.0, 8.0, 9.0, 10.0],
                          depth=90.0, Weight=25.0))  # fmt: skip
    D = co.prepare(F)
    assert list(D.x_baseline_diameter_within) == [-1.0, 0.0, 1.0, -1.0, 0.0, 1.0]  # animal b's offset is gone
    assert abs(D.peak.iloc[0] - 10.0) < 1e-9 and abs(D.undershoot.iloc[0] + 5.0) < 1e-9


def test_light_deep_pairs_animals_and_reports_sizes_as_percent():
    import light_deep as ld

    M = pd.DataFrame(
        dict(
            group=["light/CO2", "deep/CO2", "deep/CO2"],
            mouse=["20260908M1", "20260920M1", "20260921M9"],
            peak_rel=[1.20, 1.10, 1.05],
            responding_share=[0.9, 0.7, 0.5],
            onset_s=[40.0, 90.0, np.nan],
        )
    )
    M["animal"] = M.mouse.str[-2:]
    S = ld.same_animals(M)
    assert list(S.animal) == ["M1"]  # M9 has only one group
    assert S.peak_rel_light.iloc[0] == 1.20 and S.peak_rel_deep.iloc[0] == 1.10
    for col in ["recovery_s", "dilated_s", "undershoot_rel", "peak_t_s"]:
        M[col] = 1.0
    G = ld.group_summary(M).set_index(["group", "feature"])
    assert G.loc[("light/CO2", "peak (% above baseline)"), "median"] == 20.0
    assert G.loc[("deep/CO2", "onset (s from rise start)"), "mice"] == 1  # NaN onset left out


def test_stella_corrections_and_shared_mouse():
    import imagers as im

    cols = dict(nvessels=5, CO2Determination="Only Baseline", Dura="Unknown", AnesthesiaClassification="Light KX",
                DateOfBirth="24-Feb-2025", DateOfImaging="30-Jun-2026", imager="Stella", mouse="x", Sex="Female")  # fmt: skip
    mice = pd.DataFrame([dict(cols, file=f, mouse_idx=i) for f, i in im.OTHERS_FIX])
    y131 = (mice.file == "Deep KX summary.mat") & (mice.mouse_idx == 1)
    mice.loc[y131, ["imager", "mouse", "DateOfBirth"]] = ["Yingshan", "131 redose", "28-Mar-2026"]
    s = im.session_table(im.fix_metadata(mice), lambda x: x)
    m236 = s[(s.file == im.STELLA_100_200) & (s.mouse_idx == 3)].iloc[0]
    assert (m236.group, m236.left_out) == ("Light KX", "")  # a Dura On CO2 session, not a control
    assert s[y131].animal.iloc[0] == "Stella 131 (born 09-Feb-2026)"
    m738 = s[(s.file == im.STELLA_100_200) & (s.mouse_idx == 1)].iloc[0]
    assert m738.DateOfBirth == "05-Jan-2026"  # not 1 May, as in the file


def test_stella_interval_only_changes_stella():
    import imagers as im

    F = pd.DataFrame(dict(id=["a", "b", "q"], imager=["Stella", "Stella", "Qinwen"], animal=["1", "2", "3"],
                          peak_rel=[1.10, 1.20, 1.5], undershoot_rel=[0.95, np.nan, 0.9]))  # fmt: skip
    G = F.assign(peak_rel=[1.10, 1.17, 9.0])
    c = im.interval_check(F, G).set_index("feature")
    assert (c.changed["peak_rel"], c.largest_change["peak_rel"]) == (1, 3.0)
    assert (c.capillaries["undershoot_rel"], c.changed["undershoot_rel"]) == (1, 0)


def test_onset_is_the_first_average_above_every_baseline_average():
    import feature_definitions as fd

    t = np.arange(40) * 20.0
    base = np.arange(40) < 13
    rel = np.where(np.arange(40) % 2, 1.01, 0.99)
    rel[4] = 1.10  # one noisy baseline stack lifts the line, but only as part of its 3-stack average
    rel[15:28] = 1.20
    f = fd.vessel_features(t, rel, base, rise=260.0, end=530.0, rec=540.0)
    assert np.isclose(f["line_rel"], (1.01 + 1.10 + 1.01) / 3)
    assert f["responds"] and f["onset_s"] == t[14] - 260  # its average already holds one dilated stack
    assert np.isclose(f["peak_rel"], 1.20)
    assert f["recovery_s"] == t[29] - 540 and f["dilated_s"] == t[29] - t[14]


def test_flat_vessel_has_no_onset():
    import feature_definitions as fd

    n = np.arange(40)
    rel = 1 + 0.01 * np.where(n < 13, np.sin(n), 0)
    f = fd.vessel_features(n * 20.0, rel, n < 13, rise=260.0, end=530.0, rec=540.0)
    assert not f["responds"] and np.isnan(f["recovery_s"]) and np.isfinite(f["peak_rel"])


def test_row_shifted_left_gets_its_mean_back():
    import imagers as im

    x = pd.DataFrame(dict(Var1="AIR", Frame=[1, 2, 3], Mean_UM_=[3.0, 3.1, 0.2], SD=[0.1, 0.1, 2.9],
                          Line1=[2.9, 3.0, 3.1], Line2=[3.0, 3.1, 3.3], Line3=[3.1, 3.2, np.nan]))  # fmt: skip
    y, rows = im.unshift_rows(x, "Mean_UM_")
    assert list(rows) == [2] and np.isclose(y.Mean_UM_[2], 3.1)
    assert y.loc[2, ["Line1", "Line2", "Line3"]].tolist() == [2.9, 3.1, 3.3]
    assert np.isclose(cc.row_diameter(y, "Mean_UM_", "median")[2], 3.1)


def test_plane_fraction_from_folder_or_depth():
    import imagers as im

    assert np.isclose(im.plane_fraction(r"D:\x\16-30-02062026\Results_ROI1.xlsx", 0), 22.5 / 51)
    assert np.isclose(im.plane_fraction(r"D:\x\Measurements\Results_ROI1.xlsx", 50), 25.5 / 51)


def test_sensor_is_cut_where_the_nose_cone_comes_off():
    """The sensor trace in the per-mouse figures stops at the CO2 recording's last frame: after that the mouse is
    breathing room air (Qinwen, 2026-12-22) whatever the sensor still reads."""
    c = pd.DataFrame(
        dict(
            dataset=[1, 2, 3],
            t_start_s=[0.0, 300.0, 650.0],
            t_end_s=[290.0, 600.0, 1200.0],
        )
    )
    assert cc.cone_off_s(c) == 600.0
    S = pd.DataFrame(dict(t_s=np.arange(0, 1200.0, 10), pct=1.0))
    B = cc.breathed(S, c)
    assert B.t_s.max() == 600.0 and len(B) == 61
    assert cc.cone_off_s(c[c.dataset != 2]) == np.inf


def _recording(interval, n, planes=51, per_plane=0.5, speedup=0.0):
    """Mike's four images of one recording; speedup: s the recording gains on its first interval by the end."""
    at = lambda p, k: p * per_plane + k * interval - (speedup if k > 1 else 0)
    ends = [(0, 0), (planes - 1, 0), (0, 1), (planes - 1, n - 1)]
    return pd.DataFrame(
        [dict(plane=p, timepoint=k, t_s=at(p, k), planes=planes, date="2026-06-10") for p, k in ends]
    )


def test_tiff_timing_from_four_images():
    import tiff_timing as tt

    r = tt.recording_timing(_recording(35.2, 30))
    assert (r["timepoints"], r["stack_s"]) == (30, 25.0)
    assert np.isclose(r["interval_s"], 35.2) and np.isclose(r["drift_s"], 0)
    # a recording that speeds up: the interval follows the total, not the first two stacks
    r = tt.recording_timing(_recording(26.0, 50, speedup=33.0))
    assert np.isclose(r["interval_s"], 26.0 - 33.0 / 49) and np.isclose(r["drift_s"], -33.0)
    desc = '<Image AcquiredDate="2026-06-10T14:49:49"><Pixels SizeZ="66"/><Plane DeltaT="35.16" TheZ="0" TheT="1"/>'
    assert tt.parse_header(desc) == dict(plane=0, timepoint=1, t_s=35.16, planes=66, date="2026-06-10")
    assert tt.parse_header("a projection") is None


def test_only_stellas_tiff_sessions_get_an_interval():
    import imagers as im

    t = im.stella_intervals()
    assert set(t) == {(im.STELLA_100_200, i) for i in range(1, 6)}
    assert 50 < t[im.STELLA_100_200, 2] < 52  # 736, the slowest (more averaging)
