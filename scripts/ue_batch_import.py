#!/usr/bin/env python3
"""Unreal Editor Python: batch import FBX / glTF / USD files into content folders.

Run inside Unreal (Output Log → Python, or -ExecutePythonScript):
    import ue_batch_import as u; u.run(r"D:/proj/publish", "/Game/Imports/Props")
Plain Python: python ue_batch_import.py --plan D:/proj/publish /Game/Imports   (prints the plan)
Check:        python ue_batch_import.py --selftest
Folder mapping: SM_/SK_ prefixes keep their names; one file -> one asset folder by its file stem.
"""
import argparse
import os
import sys

try:
    import unreal
except ImportError:
    unreal = None

EXTS = (".fbx", ".glb", ".gltf", ".usd", ".usda", ".usdc", ".obj")


def plan(src_dir, dest_root, names=None):
    names = names if names is not None else sorted(os.listdir(src_dir))
    jobs = []
    for n in names:
        stem, ext = os.path.splitext(n)
        if ext.lower() not in EXTS:
            continue
        sub = stem.split("_v")[0]
        jobs.append({"file": os.path.join(src_dir, n), "dest": f"{dest_root.rstrip('/')}/{sub}", "name": stem})
    return jobs


def run(src_dir, dest_root, replace=False, save=True):
    if unreal is None:
        raise RuntimeError("run inside the Unreal Editor with the Python plugin enabled")
    tasks = []
    for j in plan(src_dir, dest_root):
        t = unreal.AssetImportTask()
        t.set_editor_property("filename", j["file"])
        t.set_editor_property("destination_path", j["dest"])
        t.set_editor_property("automated", True)
        t.set_editor_property("replace_existing", replace)
        t.set_editor_property("save", save)
        tasks.append(t)
    unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks(tasks)
    return [p for t in tasks for p in t.get_editor_property("imported_object_paths")]


def selftest():
    jobs = plan("/p", "/Game/Imports/", names=["sm_crate_v003.fbx", "readme.txt", "car_v010.glb"])
    assert [j["dest"] for j in jobs] == ["/Game/Imports/sm_crate", "/Game/Imports/car"], jobs
    print("selftest ok: plan maps files to /Game/Imports/<asset>; non-3D files skipped "
          "(Unreal import itself runs only inside the editor)")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--plan", nargs=2, metavar=("SRC", "DEST"))
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if a.plan:
        for j in plan(*a.plan):
            print(j)


if __name__ == "__main__":
    sys.exit(main())
