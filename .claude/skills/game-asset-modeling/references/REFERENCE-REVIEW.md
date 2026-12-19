# Reference Image Review

This guide defines a repeatable visual review process. The goal is to compare the actual Blender result to the user's supplied image and make targeted improvements.

## Before the first model pass

Create a visual checklist from the reference:

| Area | What to inspect |
|---|---|
| Silhouette | Outer contour, width/height, distinctive protrusions |
| Proportions | Relative size and spacing of major parts |
| Structure | Main volumes and how they connect |
| Pose | Direction, stance, limb placement, asymmetry |
| Details | Distinctive features that make the subject recognizable |
| Colour | Large colour regions, contrast, accents |
| Materials | Roughness, metallic appearance, transparency, surface style |
| View | Camera angle, perspective, visible/hidden surfaces |

Record uncertain or hidden areas separately. Do not invent certainty about the back or underside of an object from a single front-facing image.

## Screenshot protocol

Capture the model itself, not just a description of it.

Recommended set:
1. Similar-angle view — match the reference's camera direction as closely as possible.
2. Front orthographic — useful for width and height proportions.
3. Side orthographic — useful for depth and profile.
4. Three-quarter perspective — useful for volume and overall readability.
5. Detail crops — only for important distinctive features.

Use a neutral background and simple lighting for geometry checks. For material checks, use a separate material preview or rendered view. Keep the same camera and lighting between iterations so changes are easy to judge.

When possible, capture the reference and model at similar framing and subject size. Avoid comparing a tiny model in a large viewport with a tightly cropped reference.

## Comparison rubric

For each view, report:

- **Match:** what already looks correct.
- **Difference:** the visible mismatch.
- **Impact:** high, medium, or low.
- **Action:** the exact modelling or material change that should address it.

Prioritize:
1. Silhouette and overall proportions.
2. Major volume placement and pose.
3. Distinctive secondary features.
4. Colour and material distribution.
5. Small details and polish.

A useful comparison is specific. For example: "The head is too narrow relative to the torso in the front view; widen the cranium slightly while keeping the jaw width unchanged." Avoid vague notes such as "make it look more like the image."

## Iteration log

Keep a short log for each pass:

| Pass | Changes made | Improvements | Remaining differences |
|---|---|---|---|
| 1 | Initial blockout | Establishes major volumes | Silhouette needs refinement |
| 2 | Adjusted head and torso proportions | Better front-view match | Side depth still differs |

Replace the example row with actual observations; never claim a change was made unless it was made.

## Important limits

- A single 2D image does not fully specify a 3D object.
- Perspective, focal length, lighting, and occlusion can make dimensions appear different.
- A screenshot comparison is a visual judgement, not a guaranteed geometric measurement.
- If exact dimensions matter, ask for measurements or additional orthographic references.
- Do not overfit unseen surfaces or details that are not supported by the references.
