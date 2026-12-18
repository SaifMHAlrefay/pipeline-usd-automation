#!/usr/bin/env python3
"""Next version path for any file (name_v012.ext -> name_v013.ext) and a version listing.

    python version_bump.py work/dxb_car_model_v012_sa.blend      # prints next free path
    python version_bump.py --list work/                          # latest version per asset
    python version_bump.py --selftest
"""
import argparse
import os
import re
import sys

VER = re.compile(r"^(?P<pre>.*?)(?P<sep>[_-])v(?P<num>\d{2,4})(?P<post>(?:_[A-Za-z0-9]+)?)$")


def bump(path, existing=()):
    folder, name = os.path.split(path)
    stem, ext = os.path.splitext(name)
    m = VER.match(stem)
    if m:
        pre, post, num, width = m["pre"], m["post"], int(m["num"]), len(m["num"])
    else:
        pre, post, num, width = stem, "", 0, 3
    taken = set(existing) | (set(os.listdir(folder)) if folder and os.path.isdir(folder) else set())
    n = num + 1
    while any(t.startswith(f"{pre}_v{n:0{width}d}") for t in taken):
        n += 1
    return os.path.join(folder, f"{pre}_v{n:0{width}d}{post}{ext}")


def latest(names):
    best = {}
    for n in names:
        stem, ext = os.path.splitext(n)
        m = VER.match(stem)
        if not m:
            continue
        key = (m["pre"], ext)
        if key not in best or int(m["num"]) > int(VER.match(os.path.splitext(best[key])[0])["num"]):
            best[key] = n
    return sorted(best.values())


def selftest():
    assert bump("w/car_model_v012_sa.blend", existing=[]) == "w/car_model_v013_sa.blend"
    assert bump("w/car_model_v012_sa.blend", existing=["car_model_v013_jd.blend"]) == "w/car_model_v014_sa.blend"
    assert bump("tower.blend", existing=[]) == "tower_v001.blend"
    assert latest(["a_v001.blend", "a_v010.blend", "a_v002.blend", "b_v003.fbx"]) == ["a_v010.blend", "b_v003.fbx"]
    print("selftest ok: v012 -> v013 (skips taken versions), unversioned -> v001, latest per asset")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("path", nargs="?")
    ap.add_argument("--list", metavar="FOLDER")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if a.list:
        print("\n".join(latest(os.listdir(a.list))))
    elif a.path:
        print(bump(a.path))


if __name__ == "__main__":
    sys.exit(main())
