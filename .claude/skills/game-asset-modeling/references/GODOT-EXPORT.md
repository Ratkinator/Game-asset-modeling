# Godot Asset Export

Use this guide when preparing Blender assets for Godot 4.x.

## Preferred formats

- **GLB (.glb):** preferred for a self-contained asset with meshes, materials, and supported embedded data.
- **glTF (.gltf):** useful when a separate, inspectable file structure is preferred.
- **.blend:** keep as the editable source. Godot can import Blender files when Blender is installed and configured, but a GLB export is easier to share as a standalone asset.

## Scene preparation

Before export:

1. Put exportable objects in a clearly named collection.
2. Remove or exclude reference images, cameras, lights, helper objects, and temporary geometry unless intentionally required.
3. Give objects and materials descriptive names.
4. Check object origins and pivots. Place pivots where the object should rotate or attach in-game.
5. Check scale and orientation. Use a consistent convention and document dimensions.
6. Check normals, shading, and modifiers.
7. Make sure required textures are packed or exported correctly.
8. Check transparency and material settings; not every Blender shader feature maps identically to Godot.
9. Keep collision geometry separate from render geometry when collision is required.

## Export

Use Blender's glTF 2.0 exporter and export the intended objects/collection only. Prefer GLB unless the project has a reason to use separate glTF files.

Do not blindly apply every modifier or transform. Decide based on whether the asset needs later editing, deformation, or a specific pivot. Save the editable source before destructive operations.

## Godot-side verification

When the Godot project is available:

1. Copy the GLB into the project's asset directory.
2. Let Godot import it.
3. Open the imported scene.
4. Check scale, orientation, materials, textures, and object hierarchy.
5. Check that the asset is positioned sensibly at the origin.
6. If it is a character or animated asset, verify skeleton and animation tracks.
7. If collision is required, create or verify collision separately.

Do not claim the import has been tested unless Godot was actually used to inspect it.

## Suggested output layout

```text
asset-name/
├── blend/
│   └── asset-name.blend
├── exports/
│   └── asset-name.glb
├── textures/
├── renders/
│   └── review/
└── README.md
```
