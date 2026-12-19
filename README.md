# Game Asset Modeling

A Claude Code skill for creating general-purpose 3D game assets in Blender, reviewing them against reference images, and preparing them for Godot.

This is **not Roblox-specific**. It supports creatures, characters, props, buildings, modular environment pieces, and other game-ready assets.

## What it does

- Turns an uploaded reference image and a written brief into a modelling plan.
- Builds and edits assets in Blender through an available Blender MCP/bridge connection.
- Captures consistent review views and compares them with the supplied reference.
- Produces a difference report and performs focused correction passes.
- Organizes objects, materials, origins, transforms, and modifiers.
- Exports Godot-friendly GLB/glTF assets and checks the result.

## Install

Copy this repository's `.claude/skills/game-asset-modeling/` folder into your project's `.claude/skills/` directory, or into your user-level Claude Code skills directory:

```text
your-project/
└── .claude/
    └── skills/
        └── game-asset-modeling/
            └── SKILL.md
```

Claude Code should then be able to use the skill when you ask it to model a game asset, create a Blender model from a picture, or review a model against a reference.

## Requirements

- Claude Code
- Blender 4.x (newer versions may work)
- A way for Claude Code to control Blender, such as a compatible Blender MCP server/bridge
- Godot 4.x for the target-engine import check (optional)

The skill can also create Blender Python scripts for you to run manually if no live Blender bridge is connected. It must not pretend it can control Blender when no connection is available.

## Reference-image review loop

1. Inspect the uploaded image and extract visible shape, proportions, silhouette, materials, colours, and distinctive details.
2. Build a first pass in Blender.
3. Capture front, side, rear (when useful), three-quarter, and close-up views using repeatable framing.
4. Compare the screenshots with the reference and list the largest visible mismatches.
5. Correct the highest-impact mismatches first.
6. Capture the same views again and repeat until the user approves or the remaining differences are clearly reported.

The skill does not require local image-to-3D generation. Modelling is performed in Blender, so it avoids requiring a high-VRAM image-to-3D model.

## Output conventions

Unless the user specifies otherwise, create a clean asset folder containing:
- `blend/` — editable Blender source
- `exports/` — final GLB/glTF
- `textures/` — external textures, if any
- `renders/review/` — review screenshots
- `README.md` — asset notes, scale, materials, and known limitations

See [the skill](.claude/skills/game-asset-modeling/SKILL.md) for the full workflow.


## Codex and local API models

The skill is editor/agent agnostic: it can be used by Codex and other coding agents that load skill folders. It does not depend on Claude Code or a specific model provider. When using a smaller model through a local API gateway such as FreeLLMAPI, follow the short-step workflow in the skill instead of asking the model to generate a complete asset in one pass.

For Codex, copy the skill folder into your user-level skills directory:

```bash
mkdir -p ~/.codex/skills
cp -r .claude/skills/game-asset-modeling ~/.codex/skills/
```

Then start a new Codex session and ask it to use the game-asset-modeling skill.

## Download reference models and Blender examples

From the repository root:

```bash
python3 scripts/fetch_reference_assets.py
```

This downloads a CC0 primitive Asset Browser library and selected CC BY 4.0 editable examples and preview images from Lowpoly Vault. For the larger optional Blender Asset Browser library:

```bash
python3 scripts/fetch_reference_assets.py --include-blenderassets
```

See [ASSET-LIBRARY.md](references/ASSET-LIBRARY.md) and [THIRD-PARTY-NOTICES.md](references/THIRD-PARTY-NOTICES.md) for sources, licenses, and attribution requirements. Third-party assets are kept separate from user projects and are not automatically inserted into a scene.
