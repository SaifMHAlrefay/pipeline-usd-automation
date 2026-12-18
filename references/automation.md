# Automation patterns

## Blender background mode
```
blender -b scene.blend --python batch_export.py -- --format glb --out publish/
blender -b scene.blend -o //renders/s010_#### -s 1 -e 240 -a
```
Arguments after `--` reach the script via `sys.argv`.

## Batch processing many files
Loop in an outer shell/Python script that launches one Blender process per file (isolation,
memory freed), logging success/failure per file.

## Safe bpy patterns
- Data API (`bpy.data`, `bmesh`) over operators; operators need context (`temp_override`).
- Select only what you export; restore selection afterwards.
- Print a JSON summary; non-zero exit code on failure (`sys.exit(1)`) so batch runners notice.

## Unreal Python (Editor scripting)
- Enable the Python Editor Script Plugin; run from the Output Log or `-ExecutePythonScript=`.
- `unreal.AssetImportTask` for batch import; `unreal.EditorAssetLibrary` for saving/moving.
- UE 5.9 expands Python coverage (Sequencer, Niagara, materials, PCG, animation) and adds an
  experimental Unreal MCP — same safety rules as Blender: inspect, small steps, save.

## Render farms
- Pack the .blend (or collect files), relative paths, same Blender version on the farm, image
  sequences out, test one frame on the farm first. Check the farm's Blender version and add-on
  support. Cloud farms charge by GHz/GPU hours — estimate with one frame first.
