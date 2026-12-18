# Formats and exporter settings

## FBX (Blender → Unreal/Unity)
- Apply transforms; armature and mesh at scale 1.
- Unreal: keep Blender's default FBX axes (the importer converts them); apply rotation and scale
  in Blender first and test one asset. Blender metres + "Apply Unit" arrive in Unreal at the
  right size (Unreal works in centimetres).
- Mesh: smoothing "Face", tangent space on for normal maps, triangulate optional (engine does it).
- Armature: "Only Deform Bones" on, "Add Leaf Bones" off; bake animation; NLA strips or all actions.
- Unity: same; scale 1; Unity is Y-up left-handed — the importer converts.

## glTF 2.0 / GLB
- Metallic-roughness PBR; Principled BSDF maps directly; procedural nodes must be baked.
- GLB embeds textures (one file). Use Draco or Meshopt geometry compression and KTX2/Basis textures
  for web (e.g. with gltf-transform).
- Animations: actions → glTF animations; shape keys supported; one skin per mesh.
- Units metres, +Y up (exporter converts).
- Gaussian splats: `KHR_gaussian_splatting` extension ratified in 2026 — tool support varies.

## USD
- `.usda` (text), `.usdc` (binary), `.usdz` (packaged, AR on Apple).
- Blender's USD exporter writes meshes, materials (UsdPreviewSurface), cameras, lights, armatures,
  shape keys, hair curves; import supports more each release.
- Unreal imports USD stages (USD Stage actor) or USD files as assets.

## Alembic
- Point caches for sims and deforming meshes; per-frame vertex positions; no materials (assign by
  face sets/names). Keep topology constant for motion blur.

## OBJ / STL / 3MF
- OBJ: static, separate MTL. STL: triangles only, no units (agree on mm). 3MF: units, colours,
  multiple parts — preferred for printing when supported.

## STEP and CAD
- Blender has no native STEP importer. Convert with FreeCAD or the CAD tool (export glTF/OBJ with
  a controlled chordal deviation); keep part names and hierarchy (`engineering-cad-fabrication`).

## OpenEXR
- Multilayer EXR for passes; half float (16-bit) unless you need data precision (position/depth: 32-bit).
- DWAA/DWAB for small beauty files, ZIP/PIZ lossless for data.
