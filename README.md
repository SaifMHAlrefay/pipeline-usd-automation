# Pipeline, USD and Automation

**File formats, axis and scale, OpenUSD, naming and versioning, and batch automation with Blender and Unreal Python.**

A [Claude Agent Skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
(3D pipeline). Built from current primary sources — standards bodies, official documentation,
peer-reviewed research and recognised practitioners — and checked in December 2026.
Time-sensitive facts are dated inside the files; re-verify anything you rely on.

Scripts tested against Blender 5.2 LTS.

## What's inside

```
pipeline-usd-automation/
├── SKILL.md        # when to use it, method, rules (loaded first)
├── scripts/        # small standard-library Python calculators (run with --help)
└── references/     # detailed reference files, loaded only when needed
```

| File | Contents |
|---|---|
| `references/automation.md` | Automation patterns |
| `references/axis-scale.md` | Axis and unit conventions |
| `references/formats.md` | Formats and exporter settings |
| `references/naming-folders.md` | Naming, folders and versioning |
| `references/sources.md` | Sources |
| `references/usd-primer.md` | OpenUSD primer |

| Script | What it does |
|---|---|
| `scripts/batch_export.py` | Batch export each collection (or each object) to GLB / FBX / USD / OBJ / STL / ABC with presets. |
| `scripts/naming_lint.py` | Lint file names against proj_asset_task_v###_artist.ext (and flag spaces, case, bad characters). |
| `scripts/ue_batch_import.py` | Unreal Editor Python: batch import FBX / glTF / USD files into content folders. |
| `scripts/version_bump.py` | Next version path for any file (name_v012.ext -> name_v013.ext) and a version listing. |

Every script uses only the Python standard library, makes no network calls and has a `--selftest` flag.

## Install

**Claude Code (all projects)**
```bash
git clone https://github.com/SaifMHAlrefay/pipeline-usd-automation ~/.claude/skills/pipeline-usd-automation
```

**Claude Code (one project)**
```bash
git clone https://github.com/SaifMHAlrefay/pipeline-usd-automation .claude/skills/pipeline-usd-automation
```

**Claude.ai / Claude desktop app**: download [`dist/pipeline-usd-automation.skill`](dist/pipeline-usd-automation.skill) (a ready-made
skill package) and upload it under Settings → Capabilities → Skills (the exact menu may change).

## Example prompts

> FBX, glTF or USD for getting this into Unreal?

> My import is 100x too big — why?

> Batch export every collection to GLB.

> Set up a naming and versioning scheme for a 3D project.

## Sources

Every claim traces to `references/sources.md`. Corrections and updates are welcome via issues
or pull requests.

## License

MIT © 2026 SaifMHAlrefay
