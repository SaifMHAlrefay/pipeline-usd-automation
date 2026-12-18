# Naming, folders and versioning

## Folder template
```
PROJECT/
  00_brief/  01_ref/  02_concept/
  03_assets/<asset>/{work,publish,textures,ref}
  04_shots/<shot>/{work,publish,renders,comp}
  05_edit/  06_audio/  07_deliveries/<date>_<client>/
  _archive/
```

## File names
`proj_asset_task_v###_artist.ext` — e.g. `dxb_hypercar_model_v012_sa.blend`
- lowercase, underscores, no spaces or special characters, zero-padded versions.
- Renders: `proj_s010_beauty_v003_####.exr`.

## Object and data prefixes (engine-friendly)
`SM_` static mesh · `SK_` skeletal mesh · `M_` material · `MI_` material instance · `T_` texture
(suffix `_D` base colour, `_N` normal, `_ORM` occlusion/roughness/metal) · `UCX_` convex collision ·
`A_`/`AN_` animation · `CAM_` camera · `L_` light · `COL_` collection.

## Versioning rules
- Save up, never over. Every published file is immutable.
- A change log line per version (what changed, why).
- Keep the last good version marked (`_approved`) or tracked in a text manifest.
- Backups: 3-2-1 (3 copies, 2 media, 1 off-site/cloud).
