---
name: game-asset-modeling
description: Create, refine, and review general-purpose 3D game assets in Blender from text briefs or uploaded reference images, compare Blender screenshots against references, and export clean assets for Godot. Use for creatures, characters, props, buildings, and environment assets. Not Roblox-specific.
---

# Game Asset Modeling

Create production-minded 3D assets in Blender, using the user's reference images as visual targets and Godot as the default game-engine destination.

## Core rules

- Work from the user's actual uploaded reference image(s). Do not silently substitute a different design.
- Treat the reference as the visual source of truth for visible features. If a feature is hidden or ambiguous, ask or make a clearly stated conservative assumption.
- Do not claim a model matches the reference until you have inspected actual Blender screenshots or renders of the model.
- Prefer deliberate, editable Blender geometry and materials over opaque one-shot generation.
- Do not require Hunyuan3D, another local image-to-3D model, or a powerful GPU. The normal workflow is Blender modelling controlled by Claude.
- Use the available Blender MCP/bridge if connected. If it is not connected, explain that limitation and generate a self-contained Blender Python script for the user to run; do not pretend commands were executed.
- Never overwrite the user's existing project, scene, or export without checking first. Save working files to a dedicated asset folder unless asked otherwise.
- Keep the process efficient on modest hardware: use simple geometry first, modest subdivision, Eevee for previews, limited texture sizes, and avoid expensive simulations unless needed.
- Ask a concise clarification only when a missing choice materially changes the model. Otherwise state assumptions and proceed.

## Supported asset types

Creatures, characters, props, tools, furniture, vehicles, buildings, rocks, plants, modular environment pieces, and stylized or realistic game assets.

## Workflow

### 1. Inspect the brief and references

When the user uploads one or more images:

1. Inspect every image before modelling.
2. Identify the subject, overall silhouette, major volumes, proportions, pose, orientation, colour blocks, material appearance, and distinctive details.
3. Separate directly visible facts from uncertain interpretations.
4. If multiple views are supplied, reconcile them into one consistent design. Do not treat different views as different designs.
5. Note the intended style (for example low-poly, stylized, hand-painted, or realistic). If not stated, infer cautiously from the reference and tell the user.
6. Establish intended use: static prop, animated creature/character, modular environment asset, or another use.
7. Make a short modelling plan ordered from primary forms to secondary details.

Do not infer unseen geometry as fact. For a single image, use a reasonable design for hidden surfaces and label those assumptions.

### 2. Prepare Blender

- Check Blender version, current scene, active collection, and whether a Blender bridge is actually available.
- Create a dedicated collection for the asset.
- Use clear object names and sensible origins.
- Set units and scale intentionally. For Godot, use a consistent convention and document the asset's approximate dimensions.
- Save an initial working `.blend` file before major edits.
- Keep the reference image available in the workspace or as an image plane when practical, without accidentally including it in exports.

### 3. Build the model

Build in this order:

1. Primary silhouette and large masses.
2. Correct proportions and major transitions.
3. Secondary forms and distinctive features.
4. Small details that are visible at the intended in-game distance.
5. Materials and textures.
6. Cleanup, pivots, and export preparation.

Use appropriate modelling methods: mesh editing, curves, bevels, modifiers, sculpting, or procedural geometry. Keep topology appropriate to the asset and intended use. Do not add detail that harms the silhouette or makes the asset unnecessarily expensive.

For characters and creatures:
- Keep major body parts logically organized.
- Consider deformation needs before applying modifiers.
- Keep joints and likely deformation areas clean if animation is requested.
- Do not rig unless requested or clearly required.

For environment assets:
- Consider modular dimensions, consistent pivots, collision needs, and repeatability.
- Avoid excessive geometry for details that can be represented by materials or textures.

### 4. Style and geometry standards

- Interpret style labels accurately. **Low-poly describes a deliberate visual style, not permission to make the model crude, unfinished, or extremely primitive.**
- A low-poly asset can still have a strong silhouette, carefully designed proportions, intentional facets, clean transitions, and distinctive details.
- Match the requested level of stylization and detail. Do not default every asset to a handful of cubes, spheres, cones, or flat-shaded primitives.
- Use primitives as starting volumes when useful, then edit, combine, reshape, or replace them so the result reads as one intentionally designed asset.
- Avoid loosely assembled overlapping primitives unless that construction is genuinely part of the design.
- Give important forms enough geometry to achieve their intended curvature and silhouette. Do not add subdivisions automatically; use only what improves the result.
- Avoid arbitrary bevels, random surface noise, excessive tiny details, and decorative geometry that does not support the design.
- Keep topology, shading, normals, and transitions clean. Watch for visible intersections, accidental holes, stretched faces, z-fighting, and shading artifacts.
- Use materials and colour blocking deliberately. Do not rely on lighting tricks to hide weak geometry.
- Judge the model at its intended in-game viewing distance as well as close up. Details that disappear in-game should not consume unnecessary geometry.

### 5. Build from scratch; no premade asset shortcuts

- Create the requested asset's geometry specifically for the user's brief and design.
- Do not download, import, copy, or reuse premade models, asset-pack meshes, sample assets, or unrelated example projects as the basis of the requested model.
- Do not search for a ready-made version of the requested asset and present it as a Blender-made result.
- Do not use a reference-asset library or sample-model collection as a required modelling step.
- The user's supplied reference images are allowed and should guide the design. They are visual references, not geometry to copy from an existing mesh.
- Built-in Blender primitives, modifiers, procedural nodes, and geometry created by the modelling script are allowed. They must be shaped and assembled intentionally for the specific asset.
- If the user explicitly asks to use an existing model or asset, follow that request and clearly identify what was reused.

### 4. Capture a review set

After the first pass, produce real screenshots or renders from Blender. Use a neutral, readable material/lighting setup for shape review, plus a material preview when colour and surface appearance matter.

Use consistent views and framing:
- Front or closest matching reference view.
- Three-quarter view.
- Side view.
- Rear view when useful or when the reference provides it.
- Close-ups of distinctive details.

Keep camera distance, focal length, lighting, and object scale consistent between review rounds. Save review images under `renders/review/` when file access is available.

If the reference is a single perspective image, make at least one comparison from a similar angle. Orthographic views are useful for checking proportions but should not replace a perspective match when perspective is important.

### 5. Compare against the reference

Read `references/REFERENCE-REVIEW.md` before doing a detailed review.

Compare the actual model screenshots with the original reference. Evaluate:

- Overall silhouette and recognizability.
- Relative proportions and spacing.
- Major volume placement.
- Pose and orientation.
- Distinctive shapes and details.
- Colour distribution and material appearance.
- Visible surface features.
- Whether details are appropriately scaled for the intended game camera.

Write a concise difference list. Rank mismatches by visual impact:
- **High:** silhouette, proportions, pose, or major missing forms.
- **Medium:** secondary shapes, placement, or important colour blocks.
- **Low:** small details, subtle material differences, or polish.

Do not waste time polishing low-impact details while high-impact mismatches remain.

### 6. Iterate

For each correction pass:

1. Pick the most important few mismatches.
2. Modify the Blender scene to address those mismatches.
3. Capture the same review views again.
4. Compare the new screenshots with the same reference.
5. Record what improved and what remains.

Avoid random changes. Each edit should address an identified mismatch. Keep a short review log so the user can see what changed between passes.

Stop when the user approves, the visible target is closely matched, or further changes have diminishing returns. Explain any remaining differences honestly.

### 7. Prepare and export for Godot

Read `references/GODOT-EXPORT.md`.

- Keep the editable `.blend` source.
- Prefer GLB/glTF for portable Godot asset delivery unless the user requests another format.
- Apply or preserve transforms deliberately; ensure the model's orientation and scale are correct.
- Use meaningful object and material names.
- Check normals, missing textures, unapplied modifiers, unwanted cameras/lights, and hidden helper objects.
- Export only intended asset collections/objects.
- Include collision meshes only when requested or clearly needed, and name them consistently.
- Import the GLB into Godot when the project is accessible, then inspect the imported scene for scale, materials, orientation, and object hierarchy.
- Never claim the Godot import was verified unless it was actually opened or checked.

### 8. Deliver

Provide:
- The editable Blender file.
- The Godot-ready export.
- Review screenshots.
- A short summary of the model, dimensions/scale, materials, and any assumptions.
- A short list of known limitations or remaining reference differences.

## Blender bridge and fallback behavior

Tool names and APIs differ between Blender MCP implementations. First inspect the connected tools and their instructions. Use only operations actually exposed by the active bridge; do not invent tool names or assume a specific MCP protocol.

If no bridge is available:
- Create a complete Blender Python script that builds or modifies the scene.
- Make the script safe to rerun where practical.
- Tell the user exactly how to run it in Blender.
- If the user can provide a screenshot after running it, continue the reference-review loop from that screenshot.

## Quality bar

A successful result is not merely a mesh that exists. It should be recognizable, intentionally proportioned, cleanly organized, appropriately optimized for its intended use, visually reviewed against the reference, and exported in a format Godot can import.

## Quality bar: do not finish until it looks intentional

A successful result is not merely a mesh that exists or a script that ran without errors. Before calling the asset finished, inspect the actual model and ask:

- Is the silhouette immediately recognizable as the requested subject?
- Do the proportions and major forms look deliberate rather than arbitrary?
- Does the geometry feel designed, not like unrelated primitives piled together?
- Are important transitions, intersections, normals, and shading clean?
- Are distinctive features present and readable from the intended camera distance?
- Does the model match the requested style without looking crude or unfinished?
- Does it hold up from front, side, rear, and three-quarter views where relevant?
- Is it reasonably optimized for its intended game use?

If any major answer is no, keep improving the model. Do not declare success just because Blender created the objects. Fix the highest-impact problems first. If you cannot inspect a real screenshot or render, state that visual quality has not yet been verified.

**Low-poly style is not low effort.** Aim for deliberate shapes, strong silhouettes, clean geometry, and purposeful detail while keeping the asset efficient.

## Codex and smaller local-LLM mode

This workflow is designed to work with Codex and models served through local API gateways such as FreeLLMAPI. A smaller model should not be asked to invent a complete asset in one giant script.

- Work in short stages: inspect → blockout → primary forms → details → materials → review → export.
- Inspect the active Blender MCP tool list first. Community MCP servers expose different tool names; never guess them.
- Build the requested asset's geometry specifically for that design; do not treat unrelated sample assets or premade models as templates to copy.
- Keep scripts focused and short. After each script, inspect the scene and verify expected object names, counts, and dimensions.
- If a step fails, read the traceback and repair only that step. Do not clear the scene and restart.
- Keep a checklist and mark a stage complete only after verifying it.
- Never claim visual review unless an actual screenshot or render was returned and examined.
