# External Blender reference and example asset library

This library is assembled from other creators' public repositories. It gives the modelling agent real Blender projects, reusable primitives, preview images, and examples to inspect instead of asking a small LLM to invent every technique.

Run from the repository root:

    python3 scripts/fetch_reference_assets.py

Downloads are stored under assets/reference_models/.

## Included by default

### Primitive Assets Library — CC0

Source: https://github.com/pesaksintondji/primitive-assets-library

- One Blender Asset Browser library with 19 reusable assets.
- Base primitives, capsules, rounded shapes, tubes, stairs, wedges, gears, springs, and a simple rigged bean.
- Includes thumbnails and topology previews.
- License: CC0 1.0 Universal.

Local folder: assets/reference_models/primitive-assets-library/

Use this to learn how reusable parametric components are organized and to speed up blockouts. Inspect the Geometry Nodes groups before modifying them.

### Lowpoly Vault — CC BY 4.0

Source: https://github.com/s010s/lowpoly-vault

Selected editable Blender examples and preview images:
- Natural Arch — geology / environment form.
- Conifer Tree — stylized plant.
- Bothriolepis — stylized prehistoric animal.

Each downloaded model is accompanied by its original preview image. The source project publishes per-file SHA-256 values in assets/manifest.json.

Creator: Leon Made This / s010s  
License: CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/  
Attribution: “Lowpoly Vault” by Leon Made This / s010s — https://github.com/s010s/lowpoly-vault — licensed under CC BY 4.0. Include the specific asset name and describe modifications if you modify it.

Local folder: assets/reference_models/lowpoly-vault/

### Optional: Dragons-Labs BlenderAssets

Source: https://github.com/dragons-labs/BlenderAssets

Run:

    python3 scripts/fetch_reference_assets.py --include-blenderassets

This is a larger Blender Asset Browser collection. Its README says the repository's own resources are MIT, with CC BY 4.0 also offered for art resources. Check the repository README and any asset-specific notices before redistributing individual files.

Local folder: assets/reference_models/dragons-labs-BlenderAssets/

## How the agent should use these

1. Open a sample .blend separately first; inspect its object hierarchy, modifiers, materials, dimensions, topology, and collections.
2. Use preview images as visual references, not as proof that the sample geometry is technically suitable.
3. For a new asset, identify which parts can be learned from the samples: primitive construction, repeated components, organic silhouette, bevel treatment, material setup, or scene organization.
4. Build the user's requested design. Do not copy a sample wholesale unless the user explicitly asks to reuse that asset.
5. Keep attribution and license files beside any sample that is copied, modified, or redistributed.
6. Do not add sample objects to the user's active scene until the user approves; inspect them in a separate file or collection.

## Important licensing distinction

A model being publicly downloadable does not automatically make it public domain. The default downloads here are either CC0 (Primitive Assets Library) or CC BY 4.0 (Lowpoly Vault). Preserve the Lowpoly Vault attribution. Optional sources may have different terms. Do not strip license files or imply that third-party models were authored by the user.
