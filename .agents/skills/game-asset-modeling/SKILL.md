---
name: game-asset-modeling
description: Build original, editable 3D game assets from text or reference images in Blender 4.1 via MCP. Use for multipart props, creatures, vegetation, architecture, reference matching, mesh review, Roblox FBX and Godot GLB export.
---

# Game asset modeling

Do the visual analysis and design in the agent. Write bespoke Blender Python for each brief and execute it through the connected Blender bridge. No local inference, downloaded meshes, model libraries or image-to-3D services. Keep the workflow compatible with Blender 4.1 and low-memory PCs.

## Establish the target

- Inspect the active scene, mode, selection, units and existing collections before editing. Start a uniquely named asset collection. Preserve unrelated work, cameras, lighting and files. Track created objects explicitly across passes.
- Read every supplied view. Record width/height, major landmarks as fractions of height, negative spaces, palette and distinctive contours. Infer hidden surfaces conservatively. With text alone choose a coherent original design. Follow the requested style. Default to restrained stylized forms with natural proportions.
- Plan a part list, scale, facing direction and pivots. Use the user's target engine and budget. If unspecified use one Blender unit per meter and GLB for game export. Keep independently recolorable, movable or replaceable components separate. One file can contain many named objects.

## Build in passes

1. Block out the largest masses. Compare the silhouette at thumbnail size in front, side and three-quarter views. Fix proportions before detail.
2. Shape actual cross sections using custom vertex rings, inset faces, deliberate edge loops and local bevels. Primitives are temporary scaffolding. Spend triangles on outline changes and important transitions. Avoid uniform bevels, stacks of spheres, straight tube limbs and unmodified boxes.
3. For plants, vary taper, lean, branch forks and canopy gaps. For creatures, define joints, cheek and muzzle planes, eyelids and weight-bearing contact. For buildings, model roof thickness, reveals, supports and believable joins. Use the brief to decide which details matter.
4. Add named materials with distinct value groups. Keep viewport diffuse and Principled base colors consistent. Use small textures only where useful. Reuse shared meshes for repeated details when appropriate. For variants use deterministic seeds and vary structural features before color.
5. On limited hardware prefer solid material-color viewport captures. Avoid heavy remesh, high subdivision, simulations and large renders. Batch Python by pass and inspect results between passes.

## Included Python tools

Read scripts/asset.py relative to this skill. Load with runpy.run_path using its resolved absolute path in Blender, or send the source through MCP if paths differ. No pip dependencies. Example for a curved section, with c and mat already created:

    api = runpy.run_path(helper_path)
    stem = api["loft"](c, "Stem", [(0,0,0,.24,.21), (.08,0,.8,.16,.14),
        (.05,.12,1.4,.07,.06)], mat, sides=10)
    print(api["audit"]([stem]))

Loft uses world-space centers and two radii along transported cross-section axes. Use gentle bends and check for self-intersection. Build custom topology for shapes that need it. Place origins deliberately after construction. Audit counts evaluated triangles and flags potential defects. Inspect open edges in context, since a leaf card may intentionally be open.

## Review and deliver

- Inspect actual screenshots or renders from multiple angles. Compare landmarks, silhouette, thickness, ground contact, seams and color against the brief. Correct visible issues and capture again. Report any missing views honestly.
- Audit all intended meshes. Resolve degenerate geometry, unexpected boundaries, inverted normals, loose vertices, accidental duplicates and excessive triangle counts. Check pivots and dimensions. Preserve editable originals when applying modifiers or transforms.
- Save an editable Blender copy in a new asset folder when requested. For static models call api["export"](parts, absolute_path) with an existing parent directory and a fresh filename. Include intended parents and children explicitly. Exclude preview props. Use a separate animation-aware export for animated assets.
- Roblox uses FBX here. Keep parts named by function and color region. When Studio work is requested, list connected studios first, identify the intended place, inspect available import tools and use supported import paths. Verify scale against an avatar, pivot, material assignment, collision and part count after import. If manual import is necessary, give the FBX path and Studio import steps. Never claim placement from an export alone.
- Godot uses GLB. Keep meaningful node names and a consistent root. Check orientation, scale and materials in the imported scene when accessible. Keep collision geometry separate from visuals.
- Report output paths, mesh and triangle totals, review evidence and any unverified engine steps. If MCP is offline use an available background Blender process with a clean scene or provide a standalone runnable script. Distinguish generated code from executed work.
