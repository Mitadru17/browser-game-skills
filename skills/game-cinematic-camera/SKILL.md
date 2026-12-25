---
name: game-cinematic-camera
license: MIT
description: "Direct interactive camera moves, in-engine cutscenes, action framing, camera collision, occlusion recovery and seamless player handoff."
---

# Cinematic gameplay cameras

Define the subject, next decision, screen region that must remain visible, allowed loss of control and how the shot ends. Inspect aspect ratios, camera stack, gameplay aiming convention, motion preference and input ownership. For ordinary follow mechanics start with camera-systems.

## Compose a sequence

1. Block a wide geography shot, a motivated move and a short handoff. For each record subject, composition, duration, exit trigger and skip state. Avoid crossing the line of action without reestablishing direction. Use foreground occluders intentionally. Check the full character and predicted landing region at the narrowest aspect.
2. Specify vertical versus horizontal field of view. For a centred vertical subject of height H at distance d, screen fraction is approximately H divided by twice d times the tangent of half the vertical FOV. Use projected bounds for an off-centre target. Zooming changes apparent size. A dolly changes spatial relationships and potential collisions.
3. Build rails from position and look targets separately. Reparameterize a spline by sampled arc length for constant speed. Blend tangent direction across segment joins. Guard against look target and eye coincidence. Use an explicit up vector policy near vertical shots and avoid unintended roll.
4. Sweep from a safe pivot to the desired eye with a volume covering the near-plane corners. Ignore the controlled body's intended colliders. Pull inward promptly, then recover slowly with hysteresis. Test pillars, narrow doorways, a low beam and a moving obstruction. If forced too close fade the obstruction or switch to a deliberate fallback composition.
5. Evaluate damping in seconds on the same presentation pose as the subject. Add impulse and recoil once, then ensure final eye safety. Keep the aiming ray consistent. Avoid applying camera shake to text. For reduced motion shorten or cut the move while preserving orientation and essential cues.

## Handoff contract

A courier reveals the exit by crossing a bridge. On entry store control mode and camera pose. At the reveal set the mission flag once. Natural completion and skip both call the same idempotent finalizer. Set the gameplay yaw and pitch from the final look direction, clear held skip input, reset temporal histories on cuts and restore the correct control owner. Test skip at start, mid-event and end, then respawn during the reveal. Check for doubled rewards, trapped input, a one-frame camera snap and repeated audio.

## Reproducible check

[Model and example assertions](assets/check.mjs) isolates one decision from this workflow. Run `node assets/check.mjs` in this skill folder with Node 20+ or translate the calculation into an engine test. The assertions verify the model only. Validate the integrated result in play.
