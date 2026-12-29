"""When Stella's and Yingshan's z-stacks were taken, read from the microscope's own TIFF files (Mike, 2026-12-29).

Mike copied four images per recording (first and last plane of the first timepoint, first plane of the second, last
plane of the last), keeping the imagers' folders. Each image's header (ThorImage, OME) holds DeltaT, its time in s from
the start of the recording, and its plane and timepoint. Per recording folder this gives:

- stack_s: first to last plane of the first stack;
- interval_s: start of one stack to the start of the next, averaged over the whole recording:
  (last image - its place in the stack) / (timepoints - 1). The mean, not the first interval, because it stays right
  over the whole recording: in four of Yingshan's recordings the first interval misses the total by 17-33 s;
- first_interval_s and drift_s: the first interval, and how far the recording's end is from what it predicts.

SESSIONS says which .mat session each folder belongs to (matched on mouse, date and depth; the number of timepoints
must equal the session's rows). Folders in no .mat file are listed with the session left empty. Only headers are read.

Writes results/tiff_timing.csv, which imagers.py uses for Stella's sessions.

Usage: python tiff_timing.py [--tiffs DIR] [--others DIR]
"""

import argparse
import re
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
from PIL import Image

import capillary_co2 as cc

TIFFS = cc.ROOT.parents[1] / "Mike_G" / "Capillary Diameter CO2"
S_100, Y_LIGHT = "Capillary Imaging in Depth 100-200um.mat", "Shallow kx summary.mat"
# Recording folder (its start is enough) -> .mat file, mouse_idx. When more of Stella's arrive, add them here.
SESSIONS = {
    "Stella/100-200um/M738 THY1": (S_100, 1),
    "Stella/100-200um/M736 THY1": (S_100, 2),
    "Stella/100-200um/M236 PROX1": (
        S_100,
        3,
    ),  # 11 Jun 2026 by the images and the folder; the .mat says 30 Jun
    "Stella/100-200um/M130 PROX1": (S_100, 4),
    "Stella/100-200um/M131 PROX1": (S_100, 5),
    "Yingshan/Baseline/F6 24062026": ("Baseline only.mat", 1),
    "Yingshan/Light CO2/F6/F6 02062026": (Y_LIGHT, 1),
    "Yingshan/Light CO2/F6/F6 14062026": (Y_LIGHT, 2),
    "Yingshan/Light CO2/M4/0-100um": (Y_LIGHT, 3),
    "Yingshan/Light CO2/M4/100-200um": (Y_LIGHT, 3),
    "Yingshan/Light CO2/M7": (Y_LIGHT, 4),
    "Yingshan/Light CO2/M8": (Y_LIGHT, 5),
    "Yingshan/Light CO2/F5/F5 02062026": (Y_LIGHT, 6),
    "Yingshan/Light CO2/F5/F5 14062026": (Y_LIGHT, 7),
    "Yingshan/Light CO2/F3/F3 27042026 0-100um": (Y_LIGHT, 8),
    "Yingshan/Light CO2/F3/F3 27042026 100-200um": (Y_LIGHT, 8),
    "Yingshan/Light CO2/F3/F3 20260601": (Y_LIGHT, 9),
    "Yingshan/Light CO2/F4": (Y_LIGHT, 10),
}


def parse_header(desc):
    """Plane and timepoint (from 0), time from the recording's start (s) and date of one image, from its header."""
    get = lambda k: re.search(rf'\b{k}="([^"]*)"', desc)
    if not get("DeltaT"):  # e.g. a projection made afterwards
        return None
    return dict(plane=int(get("TheZ")[1]), timepoint=int(get("TheT")[1]), t_s=float(get("DeltaT")[1]),
                planes=int(get("SizeZ")[1]), date=get("AcquiredDate")[1][:10])  # fmt: skip


def read_header(path):
    if path.stat().st_size == 0:  # two of M5's images were copied empty
        return None
    with Image.open(path) as im:
        h = parse_header(str(im.tag_v2.get(270, "")))
    return h and dict(h, folder=path.parent)


def recording_timing(H):
    """Timing of one recording from its image headers (parse_header rows; the four images are enough)."""
    t = H.set_index(["plane", "timepoint"]).t_s
    planes, last = int(H.planes.iloc[0]), int(H.timepoint.max())
    p1 = H[H.timepoint == 0].plane.max()  # the last plane copied
    pn = H[H.timepoint == last].plane.max()
    per_plane = t[p1, 0] / p1
    first = t[0, 1]
    end = t[pn, last]
    interval = (end - per_plane * pn) / last
    return dict(date=H.date.iloc[0], planes=planes, timepoints=last + 1, stack_s=per_plane * (planes - 1),
                interval_s=interval, first_interval_s=first, total_s=end,
                drift_s=end - (last * first + per_plane * pn))  # fmt: skip


def session_of(folder):
    hit = [s for k, s in SESSIONS.items() if folder.startswith(k)]
    assert len(hit) <= 1, folder
    return hit[0] if hit else ("", np.nan)


def check_rows(R, others):
    """The recording's timepoints must be the rows of its session's vessel tables."""
    meta = pd.read_csv(others / "_meta.csv")
    for r in R[R.file != ""].itertuples():
        rows = set(meta[(meta.file == r.file) & (meta.mouse_idx == r.mouse_idx)].nrows)
        assert r.timepoints in rows, f"{r.folder}: {r.timepoints} timepoints, the .mat has {rows} rows"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tiffs", default=TIFFS, type=cc.Path, help="Mike's folder with Stella/ and Yingshan/")
    ap.add_argument("--others", default=cc.ROOT / "data" / "export_others", type=cc.Path,
                    help="Stella's and Yingshan's export (to check the number of rows)")  # fmt: skip
    a = ap.parse_args()
    paths = sorted(p for who in ("Stella", "Yingshan") for p in (a.tiffs / who).rglob("*.tif"))
    with ThreadPoolExecutor(8) as pool:
        H = pd.DataFrame([h for h in pool.map(read_header, paths) if h])
    rows = []
    for folder, h in H.groupby("folder"):
        rel = folder.relative_to(a.tiffs).as_posix()
        file, idx = session_of(rel)
        rows.append(
            dict(folder=rel, imager=rel.split("/")[0], file=file, mouse_idx=idx, **recording_timing(h))
        )
    R = pd.DataFrame(rows).astype({"mouse_idx": "Int64"})
    missing = [k for k in SESSIONS if not R.folder.str.startswith(k).any()]
    assert not missing, f"no images for {missing}"
    check_rows(R, a.others)
    R.round(2).to_csv(cc.ROOT / "results" / "tiff_timing.csv", index=False)
    print(R[R.file != ""].drop(columns="folder").round(2).to_string(index=False))


if __name__ == "__main__":
    main()
