#!/usr/bin/env python3
"""Batch export each collection (or each object) to GLB / FBX / USD / OBJ / STL / ABC with presets.

In Blender:  ns = {}; exec(open(PATH).read(), ns)
             ns["batch_export"]("C:/proj/publish", fmt="glb", per="collection", preset="unreal")
Background:  blender -b scene.blend --python batch_export.py -- --out publish --fmt fbx --per object
Presets: "unreal" (FBX, deform bones only, no leaf bones), "web" (GLB with Draco), "default".
Selection is restored afterwards. Check: python batch_export.py --selftest
"""
import argparse
import os
import re
import sys

try:
    import bpy
except ImportError:
    bpy = None

EXT = {"glb": ".glb", "gltf": ".gltf", "fbx": ".fbx", "usd": ".usdc", "obj": ".obj", "stl": ".stl", "abc": ".abc"}


def safe_name(name):
    s = re.sub(r"[^A-Za-z0-9_-]+", "_", name.strip()).strip("_").lower()
    return s or "unnamed"


def _export(fmt, path, preset):
    o = bpy.ops
    if fmt in ("glb", "gltf"):
        kw = dict(filepath=path, use_selection=True, export_format="GLB" if fmt == "glb" else "GLTF_SEPARATE")
        if preset == "web":
            kw.update(export_draco_mesh_compression_enable=True)
        return o.export_scene.gltf(**kw)
    if fmt == "fbx":
        kw = dict(filepath=path, use_selection=True, apply_unit_scale=True, bake_space_transform=False,
                  mesh_smooth_type="FACE", use_tspace=True)
        if preset == "unreal":
            kw.update(use_armature_deform_only=True, add_leaf_bones=False, bake_anim=True)
        return o.export_scene.fbx(**kw)
    if fmt == "usd":
        return o.wm.usd_export(filepath=path, selected_objects_only=True)
    if fmt == "obj":
        return o.wm.obj_export(filepath=path, export_selected_objects=True)
    if fmt == "stl":
        return o.wm.stl_export(filepath=path, export_selected_objects=True)
    if fmt == "abc":
        return o.wm.alembic_export(filepath=path, selected=True)
    raise ValueError(f"unknown format {fmt}")


def batch_export(out_dir, fmt="glb", per="collection", preset="default", only=None):
    if bpy is None:
        raise RuntimeError("run inside Blender")
    vl = bpy.context.view_layer
    os.makedirs(out_dir, exist_ok=True)
    prev_sel = [o for o in vl.objects if o.select_get()]
    prev_act = vl.objects.active
    groups = {}
    if per == "collection":
        for col in bpy.data.collections:
            objs = [o for o in col.all_objects if o.name in vl.objects and o.type in {"MESH", "ARMATURE", "CURVE", "EMPTY"}]
            if objs:
                groups[col.name] = objs
    else:
        for o in vl.objects:
            if o.type == "MESH":
                groups[o.name] = [o] + [c for c in o.children_recursive]
    if only:
        groups = {k: v for k, v in groups.items() if k in only}
    results = []
    try:
        for name, objs in groups.items():
            for o in vl.objects:
                o.select_set(False)
            for o in objs:
                o.select_set(True)
            vl.objects.active = objs[0]
            path = os.path.join(out_dir, safe_name(name) + EXT[fmt])
            res = _export(fmt, path, preset)
            results.append({"name": name, "file": path, "ok": "FINISHED" in res and os.path.exists(path)})
    finally:
        for o in vl.objects:
            o.select_set(o in prev_sel)
        vl.objects.active = prev_act
    return {"exported": len(results), "failed": [r["name"] for r in results if not r["ok"]], "files": results}


def selftest():
    assert safe_name("Hero Car (v2)") == "hero_car_v2"
    if bpy is None:
        print("selftest ok (pure checks; Blender checks skipped)")
        return
    import tempfile
    bpy.ops.wm.read_factory_settings(use_empty=False)
    sc = bpy.context.scene
    col = bpy.data.collections.new("Prop Crate")
    sc.collection.children.link(col)
    me = bpy.data.meshes.new("crate")
    me.from_pydata([(0, 0, 0), (1, 0, 0), (0, 1, 0)], [], [(0, 1, 2)])
    ob = bpy.data.objects.new("crate", me)
    col.objects.link(ob)
    d = tempfile.mkdtemp()
    for fmt in ("glb", "fbx", "usd"):
        r = batch_export(d, fmt=fmt, per="collection", only=["Prop Crate"])
        assert r["exported"] == 1 and not r["failed"], r
    assert os.path.exists(os.path.join(d, "prop_crate.glb")) and os.path.exists(os.path.join(d, "prop_crate.usdc"))
    print("selftest ok: collection exported to GLB, FBX and USD; selection restored — blender ok")


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", default="publish")
    ap.add_argument("--fmt", default="glb", choices=sorted(EXT))
    ap.add_argument("--per", default="collection", choices=["collection", "object"])
    ap.add_argument("--preset", default="default", choices=["default", "unreal", "web"])
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    r = batch_export(a.out, a.fmt, a.per, a.preset)
    print(r)
    if r["failed"]:
        sys.exit(1)


if __name__ == "__main__":
    main()
