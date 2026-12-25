---
name: game-vfx
license: MIT
description: "Author game VFX for impacts, magic, smoke, weather, fire and destruction. Coordinate particles, decals, lights, distortion and trails with gameplay and performance budgets."
---

# Readable game effects

Identify what the effect communicates, who needs to see it and when the player can still react. Tie it to a confirmed gameplay event with a unique ID, position, normal, source velocity and material. Use a separate cosmetic seed. Replay the effect at real speed, without sound and at the smallest supported size.

## Author in layers

- Start with a single graphic shape showing direction and extent. A damaging area needs a stable perimeter across every quality level. Draw the telegraph before the damage window. Shrinking anticipation or making a cheap effect more opaque can change difficulty.
- Add a leading impulse, form, residue and decay. For an example stone landing, try a small contact flash for 40 ms, chips travelling outward for 250 ms, a low dust fan for 600 ms and a persistent scuff with a bounded lifetime. Align emission to the surface normal, inherit a fraction of actor velocity and reject positions behind walls.
- Choose simulation space deliberately. A torch flame can follow a socket while smoke detaches into world space. Sample sword ribbons by distance and break them on teleport. Turn off emission independently of clearing live particles. A pool needs to reset previous pose, colour, clocks, random state and any attached light.
- For alpha smoke, inspect sorting, premultiplication, intersections, lighting and depth fade. For additive sparks, isolate overbright overlaps before bloom. Sample flipbooks with padded cells and consistent pivots. Hard cutouts or precomposed cards can replace a dense cloud on low tier.
- For destruction, let the authoritative state own the new collision shape and navigation updates. Separate cosmetic fragments from objects that affect play. Cap bounce count and lifetime. Restore initial objects and clear debris on retry.

## Stress the worst case

Estimate simultaneous particles as continuous emission rate times maximum lifetime plus overlapping bursts. Multiply by visible emitters, then measure projected coverage and pass cost. Four large smoke cards can dominate hundreds of tiny sparks. Trigger several nearby impacts with the camera against a wall. Cut overdraw, lights, distortion and secondary debris before reducing warning clarity. Clamp rapid flashes and offer reduced motion. Compare a single impact and a sustained burst, including pause, death, restart and first use after loading. Record the event timing, visible layers, pool ceiling, quality substitutions and any extra frame cost.

## Reproducible check

[Model and example assertions](assets/check.mjs) isolates one decision from this workflow. Run `node assets/check.mjs` in this skill folder with Node 20+ or translate the calculation into an engine test. The assertions verify the model only. Validate the integrated result in play.
