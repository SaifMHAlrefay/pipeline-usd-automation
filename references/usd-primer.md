# OpenUSD primer

- **Stage:** the composed scene. **Prim:** a node (mesh, xform, material). **Attribute:** data.
- **Layers** stack; stronger layers override weaker ones ("opinions"). Typical stack: shot layer →
  sequence layer → set/layout → assets.
- **References:** bring an asset file into a prim (instanced, lightweight edits on top).
- **Payloads:** references that can be unloaded for speed (heavy assets).
- **Variants:** switchable versions inside one asset (e.g. car paint colours, LODs, damage states).
- **Composition strength order:** LIVRPS — Local, Inherits, VariantSets, References, Payloads,
  Specializes.
- **Units and up-axis** are stage metadata (`metersPerUnit`, `upAxis`) — set them.

## When to use USD
Many assets assembled into scenes, collaboration between apps (Blender ↔ Unreal ↔ Houdini ↔
Omniverse), variants for configurators, non-destructive layout edits. For a single game asset, FBX
or glTF is simpler.

## Blender and Unreal
- Blender exports/imports USD (`wm.usd_export`, `wm.usd_import`); materials as UsdPreviewSurface.
- Unreal: USD Stage actor for live stages; import as assets for shipping; Python can script both.
