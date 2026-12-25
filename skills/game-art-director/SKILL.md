---
name: game-art-director
license: MIT
description: "Define a coherent game art direction across environments, characters, UI and lighting. Use for mixed asset styles, unclear visual priorities, palettes or a visual style guide."
---

# Art direction at gameplay scale

Start with a player decision and the smallest supported screen. Ask what must be recognizable within one glance. Use the supplied references to infer controllable properties such as projection, edge treatment and value masses. Preserve required marks, proportions and accessibility cues.

## Build a visual language from evidence

1. Capture an ordinary view, the most crowded moment and a dark or bright transition. Hold camera, exposure and internal resolution fixed during comparisons. Mark the player, goal, hazard and background on each frame. Record where a silhouette merges, where the eye goes first and whether that helps the next action.
2. Assign a shape family to each role. For example, cut corners suggest machinery, leaning triangles mark acceleration, and a broken ring indicates a usable charger. Repeat a motif across world, HUD and animation. Reserve exceptions for information that deserves attention.
3. Draw three value groups. Start in grayscale and shrink to a thumbnail. Choose which plane can carry high-frequency detail. Give the playable plane stronger local separation than the horizon. Introduce hue only after the silhouettes work. Use colour plus a glyph, outline or motion for team and hazard distinctions.
4. Define a small swatch table with role, light and shade variant, forbidden pairing and measured sample location. Record whether values are display colours or linear inputs. Compare rendered samples after tone mapping. The contrast helper operates on opaque sRGB swatches, so sample the final composite for translucent panels. A numeric result cannot prove a moving target is visible.
5. Specify line width at final scale, texel density at the dominant distance, shadow edge hardness, highlight shape, material clusters and allowed motion accents. Build a representative corner using one playable character, a prop, a wall, a pickup and a UI label before touching the whole world.

## Example · twilight courier

Try ink violet for distant buildings, cool pale cyan for the rider and warm amber diamonds for charge. Place a dark backing behind pale UI. A warm skyline can swallow amber pickups. Mask the brightest sky behind the path or add an ink keyline before increasing saturation. If the rider disappears on ice, test a local outline that respects body occlusion. Retain a single red-and-striped warning family even when the palette changes with weather.

## Review and deliver

Compare the opening, busiest and final views with effects disabled, in motion and at reduced resolution. Have someone locate the next useful action before revealing the objective. If the UI and world disagree, fix the cue with the earlier decision deadline. Deliver role swatches, a small set of repeatable construction rules, a deliberately excluded treatment, matched evidence and the first asset to revise. For a production request apply the guide to actual assets and verify it survived import.

## Reproducible check

[Model and example assertions](assets/check.mjs) isolates one decision from this workflow. Run `node assets/check.mjs` in this skill folder with Node 20+ or translate the calculation into an engine test. The assertions verify the model only. Validate the integrated result in play.
