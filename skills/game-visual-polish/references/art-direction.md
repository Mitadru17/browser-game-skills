# Art direction at gameplay scale

## Build a specific visual language

Define the player's priority order and a few rules that can be checked. For example, in a moonlit courier game the rider has a wedge silhouette, delivery gates use amber chevrons and sleeping shop fronts form broad blue rectangles. Reserve one exception, such as a red rotating arm for danger. Repeat the rules across scenery, enemies and UI. Preserve supplied character proportions, marks and intentional palette constraints.

- **Shape language and negative space.** Read the player, goal and danger as solid silhouettes. Separate tangent edges that merge them. Reserve quiet space ahead of movement. A larger shape or calmer background often works better than a brighter outline.
- **Value grouping.** Reduce the image to a small grayscale thumbnail. Group foreground framing, playable plane and distance into a few clear value masses. Put fine contrast near decisions. If every stone competes with the player, simplify the stones first.
- **Visual hierarchy.** Use leading lines, repeated directional motifs, landmarks and controlled temperature shifts. Test a real branch in the route. Do players turn correctly before seeing an arrow? Keep urgent signals distinguishable by shape, motion or pattern as well as hue.
- **Scale and rhythm.** Establish door, hand, wheel or tile size. Alternate large masses, secondary forms and a few small meaningful details. Cluster prop variations around likely use. Leave paths and collision boundaries clear. Scatter with a reproducible seed and masks for slope, clearance and density.
- **Style coherence.** Compare edge hardness, shadow shape, saturation, projection, line weight and detail frequency across assets. A stylized world can use flat ramps, deliberate hard terminators and hand-painted bounce. Remove inconsistent detail before adding realism.

## Pick a style-specific treatment

| Direction | Keep | Diagnose first |
|---|---|---|
| Pixel art | Integer logical grid, controlled palette, deliberate clusters and readable poses | Uneven logical pixels, camera crawl, atlas bleeding |
| Illustrated 2D | Consistent line joins, light direction, material-specific edges | Thin strokes lost on small screens, muddy layers |
| Isometric | Ground anchors, footprint and elevation conventions, readable tile edges | Incorrect overlap, inaccessible hidden tiles, cursor picking |
| Cel shading | Stable ramp bands, selective outlines, expressive key poses | Band flicker, internal line noise, ink width over distance |
| Low-poly | Designed facets, bevel highlights, broad colour planes | Accidental smoothing, excessive ambient fill, scale mismatch |
| Grounded 3D | Reference scale, material response and motivated bounce | Wrong colour space, weightless contact, repetitive textures |

## 2D implementation checks

1. **Logical viewport.** Choose a design resolution for pixel art. For a 320×180 game in 1000×640 available physical pixels, a 3× integer image occupies 960×540 with 20 and 50 pixels of margin per side. Convert CSS and backing pixels consistently. When 1× cannot fit, choose a smaller logical view or an explicit fractional compromise. Invert the exact layout for input and reject letterbox clicks.
2. **Sampling.** For deliberate pixel art disable smoothing on relevant contexts after resize and choose nearest texture sampling. Apply CSS pixelated scaling when appropriate. Preserve subpixel simulation. Snap the final camera-relative draw position once. Compare slow pans at fractional device pixel ratios. Use smooth sampling for painted art.
3. **Atlas hygiene.** Extrude borders, keep padding for expected mips, trim with stored pivot offsets and check rotation flags. A jumping foot during idle usually indicates inconsistent origins or trim metadata. Draw origins and shadow anchors on every animation frame.
4. **Depth.** Sort top-down actors by ground-contact Y with a stable tie-break. Separate ground, trunk and canopy where simple sorting fails. In isometric games use the projected foot position plus explicit layer constraints for bridges and multi-tile objects. Fade occluders locally when they hide the player.
5. **Parallax.** Derive each layer from the same camera origin and a depth factor. Use a positive modulo for wrapped backgrounds moving left or right. Overdraw enough to cover shake and zoom. Keep the collision plane at the correct speed and reduce decorative drift in reduced-motion mode.
6. **Tile seams.** Check the world with filtering off, a flat background and debug tile bounds. Use shared rounded edges or draw a single offscreen chunk instead of rounding widths independently. Refresh adjacent chunks when autotile neighbours change. Verify negative coordinates and chunk crossings.
7. **2D light and feedback.** Layer local pools and cast shapes with an intentional blend mode. Preserve readable values outside the lit area. Animate a small anticipation, decisive contact frame and asymmetric recovery. Put particles behind the contact silhouette where possible. Keep essential indicators legible with every optional effect disabled.

## Acceptance exercise

Capture the opening view, busiest encounter and failure state at the smallest supported width. Hide instructions briefly. Identify the player, next useful action and immediate threat. Repeat with sound muted and in grayscale. If the player can only answer from the HUD, strengthen the world cue. If the game is deliberately abstract or text-led, test the equivalent decision in its own visual language.
