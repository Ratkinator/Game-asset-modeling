# Game Asset Modeling

A Codex and Claude Code skill for designing original multipart assets with Blender 4.1. The selected model handles visual reasoning and writes Python. Blender runs geometry, previews and exports on the machine hosting the bridge. No Hunyuan3D, local AI weights or paid generation API required. The skill does not select or bundle a GPT model.

## Install on Linux

Run these commands from a terminal. They use a temporary clone so an existing working checkout stays untouched. The copy updates matching installed skill files.

```bash
src=$(mktemp -d) &&
git clone --depth 1 https://github.com/Ratkinator/Game-asset-modeling.git "$src/repo" &&
mkdir -p ~/.agents/skills/game-asset-modeling &&
cp -R "$src/repo/.agents/skills/game-asset-modeling/." ~/.agents/skills/game-asset-modeling/
```

For Claude Code use ~/.claude/skills as the destination instead. Both repo copies have identical contents. Keep only one installed copy per agent. Restart the app, connect Blender MCP and select your model in your client. Roblox Studio MCP is optional for placement checks.

## Try it

> Use $game-asset-modeling to build a weathered forest lookout from scratch in Blender. Separate the roof, braces, ladder and platform. Check front and side screenshots, refine the silhouette and export a single multipart Roblox FBX.

Attach reference views for a specific design. Ask for GLB for Godot. The static exporter skips animation. Studio import depends on the connected tools and may require a manual import.

## Test

From the repository root with Blender on PATH, run

```bash
blender -b -noaudio -t 1 --factory-startup --python-exit-code 1 --python .agents/skills/game-asset-modeling/scripts/smoke.py
```

The test builds two temporary meshes, checks topology and selection restoration, then round-trips FBX and GLB in Blender. It does not open your project or test an engine importer. The examples directory contains historical examples only. The skill never loads those files.
