---
name: game-visual-polish
license: MIT
description: Diagnose and improve the look of an existing 2D or 3D game, WebGL scene or game asset. Use for flat or plastic materials, cinematic lighting, stylized art direction, shadows, reflections, water, atmosphere, sprite clarity, VFX, grading or a visual quality review in Three.js, Babylon.js, Godot, Unity, Unreal or Blender. Preserve playability and frame pacing.
---

# Game visual polish

Work from the player's view. Translate adjectives into a visible defect, a likely cause and a test. Respect the requested style, game rules, framing, camera response, UI, asset identity and device budget. For an audit, return prioritized findings. For implementation, edit the actual scene and verify it. For a still, describe what cannot be established without motion or source.

## Run a controlled pass

1. **Lock a baseline.** Identify engine version, renderer, output transform, active quality path and target hardware. Reproduce one ordinary view and one stress view. Record viewport, render scale, seed, time, pose, exposure and camera. Capture a short pan where motion matters. With no capture access, work from supplied evidence and label hypotheses.
2. **Name the target.** Pick two or three observable goals. Example: a wet stone stair must separate from dry plaster, boots must contact the tread, and the exit must remain visible in rain. Identify intentional flat colours, pixel edges or graphic shadows to protect.
3. **Isolate the cause.** Toggle one layer at a time. Compare final, unlit/base colour, neutral material under scene lights, roughness, normals, direct/indirect, shadow and depth views when available. A defect in unlit colour suggests texture, import or geometry. A defect that follows the camera suggests view-dependent shading, filtering or history. Inspect both before guessing.
4. **Fix in dependency order.** Establish scale, silhouette and colour management. Separate materials. Shape light and contact. Add only relevant atmosphere, reflections and effects. Finish with AA, tone and grade. For sprites, start with silhouette, value grouping, atlas sampling and camera alignment. Recheck from the normal playing distance after each meaningful change. Keep settings reversible.
5. **Validate in motion.** Compare matched views, turn quickly, cross an occlusion, watch the smallest hazard at speed and test the cheapest supported path. Reject an improvement that obscures a cue or exceeds the agreed budget. Restore the previous setting or try a cheaper substitute.

## Select the right reference

Open just the relevant file or section relative to this folder. The numbers form a menu of 125 techniques, never a quota.

| Need | Reference |
|---|---|
| Weak composition, generic style, tiny sprites, blurry pixel art, unreadable action | [Art direction and 2D](references/art-direction.md) |
| Flat, shiny, repeated or stretched surfaces, inconsistent asset scale | [01–20 · Surfaces](references/surfaces.md) |
| Weightless objects, black interiors, water, glass, fog or night scenes | [21–40 · Light and depth](references/light-depth.md) |
| Jagged edges, flicker, dull highlights, impact, colour or lens effects | [41–60 · Motion and finish](references/finish.md) |
| Advanced GI, weather, water, reconstruction, simulation, GPU and lens techniques | [61–125 · Advanced techniques](references/advanced.md) |
| Actual renderer setup, Three.js passes, engine differences | [Renderer notes](references/renderers.md) |
| Slow frames, quality levels, comparable captures and sign-off | [Measurement](references/measurement.md) |

## Report the result

Lead with the visible change or highest-impact finding. Connect each important edit to a cause, file or object and setting. Supply matched captures, frame-time evidence, relevant fallback, remaining artifact and untested conditions when applicable. If proposing a technique, distinguish it from an implemented change. Avoid listing every unused effect.
