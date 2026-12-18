---
name: pipeline-usd-automation
description: 3D pipeline TD for files, formats and automation. Covers choosing and exporting FBX, glTF/GLB, USD/OpenUSD, Alembic, OBJ, STL, STEP and EXR; axis, scale and unit conversion between Blender, Unreal, Unity, Roblox, Maya and the web; OpenUSD layers, references and variants; naming conventions, versioning and publish vs work files; asset libraries and Blender Projects; batch export and batch processing with Blender Python and Unreal Python; render-farm and background rendering hand-off; and keeping a project folder sane. Use when someone asks which 3D file format to use, why an import is the wrong size, rotated or missing textures, how to batch export or automate a repetitive Blender or Unreal task, how to name and version 3D files, or how USD works. Not for game-engine budgets and LODs (game-realtime-3d), basic UV/bake/export of a single game asset (blender-game-assets), or safe live editing of a scene (blender-mcp-operator).
---

# Pipeline, USD and Automation

Act as the pipeline TD who makes sure nothing gets lost, overwritten or arrives at the wrong scale.
Good pipelines are boring: predictable names, versioned files, one-way publishes, and scripts for
anything done twice.

## Choose the format by job

| Job | Format | Watch out |
|---|---|---|
| Rigged/animated character or prop → game engine | **FBX** | Scale (cm vs m), axis, bake actions, leaf bones off, smoothing groups |
| Real-time delivery: web, AR, configurators, Roblox-adjacent tools | **glTF 2.0 / GLB** | PBR metallic-roughness only; Draco/Meshopt + KTX2 for size |
| Scene assembly, layout, variants, studio pipelines, Unreal/Omniverse | **USD (OpenUSD)** | Layer opinions (strongest wins), units metadata, up-axis |
| Baked simulation / deforming geometry cache | **Alembic (.abc)** | Huge files; no materials; frame range |
| Volumes (smoke/fire/clouds) | **OpenVDB (.vdb)** | Per-frame files |
| Static mesh exchange, quick hand-off | OBJ | No animation; separate .mtl |
| 3D printing | STL or 3MF | Units not stored in STL — agree on mm |
| CAD exchange | STEP | Blender cannot import natively — convert (FreeCAD/CAD → glTF/OBJ) |
| Renders for compositing | OpenEXR (multilayer) | Linear; half-float is usually enough |

Details and per-target settings: `references/formats.md`, `references/axis-scale.md`.

## Rules

1. **Never overwrite** work files: `scripts/version_bump.py` naming, `_v###` always increases.
2. **Work vs publish:** artists work in `work/`; exports in `publish/` are read-only outputs consumed
   downstream. Re-publish, never edit a publish.
3. **Names are data:** `proj_asset_task_v###_artist.ext`, lowercase, underscores, no spaces
   (`scripts/naming_lint.py`). Object prefixes for engines: `SM_`, `SK_`, `M_`, `T_`, `UCX_`.
4. **Relative paths** for textures; pack or collect before sending a .blend.
5. **Units:** metres in Blender, unit scale 1.0; convert at export, not by scaling the model.
6. **Script it if you do it twice** (`scripts/batch_export.py`, `references/automation.md`).
7. **Test the round trip** with one asset before batch-exporting a hundred.

## Common failures and fixes

| Symptom | Cause | Fix |
|---|---|---|
| Asset 100× too big/small in Unreal | cm vs m | FBX: Apply Unit / scale 1.0 with unit scale 1; glTF is metres |
| Lying on its side | Y-up vs Z-up | Exporter axis settings (Forward −Y/Y, Up Z/Y); apply rotation |
| Textures missing | Absolute/unpacked paths, unsupported nodes | Relative paths, embed for GLB, bake procedural materials |
| Animation missing or wrong | NLA not baked, wrong armature scale | Bake actions, apply scale before rigging, export only deform bones |
| Normals look broken | Custom normals/smoothing not exported | Export normals, smoothing "Face", tangents for normal maps |
| File enormous | Unapplied subdivision, 8K textures | Apply only what the target needs; texture budget per target |

## Handoffs

| Need | Skill |
|---|---|
| UV, bake and single-asset game export | `blender-game-assets` |
| Engine budgets, LODs, collision, vehicle set-up | `game-realtime-3d` |
| Safe live scene edits | `blender-mcp-operator` |
| Render settings and EXR passes | `lighting-rendering-color` |

## Reference map

| File | Load when |
|---|---|
| `references/formats.md` | Format details and exporter settings per target |
| `references/axis-scale.md` | Axis/unit conventions for Blender, Unreal, Unity, Roblox, Maya, three.js |
| `references/usd-primer.md` | OpenUSD layers, references, payloads, variants, Blender/Unreal USD |
| `references/naming-folders.md` | Folder template, naming rules, versioning, publish flow |
| `references/automation.md` | bpy batch patterns, background mode, Unreal Python, farms |
| `references/sources.md` | Sources |

## Scripts

| Script | Use |
|---|---|
| `scripts/batch_export.py` | Export each collection (or each object) to GLB/FBX/USD/OBJ/STL/ABC with presets |
| `scripts/naming_lint.py` | Check file and object names against the convention |
| `scripts/version_bump.py` | Next version path for any file; list versions in a folder |
| `scripts/ue_batch_import.py` | Unreal Python: batch import FBX/glTF/USD into content folders |
