#!/usr/bin/env python3
"""Lint file names against proj_asset_task_v###_artist.ext (and flag spaces, case, bad characters).

    python naming_lint.py path/to/folder [--recursive]
    python naming_lint.py --names "Car Final.blend" dxb_car_model_v001_sa.blend
    python naming_lint.py --selftest
"""
import argparse
import os
import re
import sys

PATTERN = re.compile(r"^[a-z0-9]+(?:_[a-z0-9]+)*_v\d{3,4}(?:_[a-z0-9]+)?(?:_\#{2,}|_\d{4})?\.[a-z0-9]+$")
WORK_EXT = {".blend", ".ma", ".mb", ".max", ".hip", ".hipnc", ".c4d", ".spp", ".uasset", ".psd", ".kra"}


def check(name):
    issues = []
    stem, ext = os.path.splitext(name)
    if " " in name:
        issues.append("spaces")
    if name != name.lower():
        issues.append("uppercase")
    if re.search(r"[^A-Za-z0-9_.#\-]", name):
        issues.append("special characters")
    if re.search(r"(final|new|latest|copy|\(\d\))", stem, re.I):
        issues.append("vague word (final/new/copy) — use a version number")
    if ext.lower() in WORK_EXT and not re.search(r"_v\d{3,4}", stem):
        issues.append("no _v### version")
    if not issues and ext.lower() in WORK_EXT and not PATTERN.match(name):
        issues.append("does not match proj_asset_task_v###[_artist].ext")
    return issues


def selftest():
    assert check("dxb_hypercar_model_v012_sa.blend") == []
    assert "spaces" in check("Car Final.blend") and "no _v### version" in check("Car Final.blend")
    assert any("vague" in i for i in check("tower_final_v002.blend"))
    assert check("s010_beauty_v003_0001.exr") == []
    print("selftest ok: convention names pass; spaces, case, 'final' and missing versions flagged")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("folder", nargs="?")
    ap.add_argument("--recursive", action="store_true")
    ap.add_argument("--names", nargs="*")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    names = list(a.names or [])
    if a.folder:
        for root, _, files in os.walk(a.folder):
            names += [os.path.join(os.path.relpath(root, a.folder), f) for f in files]
            if not a.recursive:
                break
    bad = 0
    for n in names:
        iss = check(os.path.basename(n))
        if iss:
            bad += 1
            print(f"{n}: {', '.join(iss)}")
    print(f"{len(names) - bad}/{len(names)} names OK")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
