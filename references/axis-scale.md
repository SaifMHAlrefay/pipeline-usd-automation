# Axis and unit conventions

| App | Up | Handedness | Units |
|---|---|---|---|
| Blender | Z | Right | metres (scale 1.0) |
| Unreal Engine | Z | Left | centimetres |
| Unity | Y | Left | metres |
| Maya | Y (default) | Right | centimetres (default) |
| 3ds Max | Z | Right | system units (often cm/in) |
| Roblox Studio | Y | Right | studs (≈0.28 m per stud for avatars; check current docs) |
| three.js / glTF | Y | Right | metres |
| USD | metadata `upAxis`, `metersPerUnit` | Right | per stage |

## Rules
- Model at real size in metres; let the exporter convert.
- Apply rotation and scale before rigging and before export.
- Pivot/origin where the engine expects it: characters at the feet centre; props at the base;
  doors at the hinge; vehicles at the centre between wheels on the ground plane.
- Check by importing a 1 m cube and a 1.8 m human reference next to your asset.
