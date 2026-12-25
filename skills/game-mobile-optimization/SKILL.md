---
name: game-mobile-optimization
license: MIT
description: "Optimize games for phones and tablets. Diagnose thermal slowdown, touch latency, memory pressure, orientation changes, browser suspension and poor frame pacing."
---

# Mobile performance and touch

Start with the weakest supported target and a short, repeatable route. Record device, operating system, browser, refresh, battery mode, physical or emulated status, viewport, drawing buffer, quality and duration. Include a cold start, busy scene and a repeat after sustained play. Separate compilation hitches from persistent load and from degradation as the device warms.

## Diagnose before cutting content

1. Log visible frame intervals and simulation steps, including dropped time. Compare median and high percentiles. Exclude suspended tabs from active measurements. If half resolution helps, inspect transparent coverage, post effects and bandwidth. If simulation freeze helps, sample collisions, AI and garbage collection. If the second run is worse, inspect resource counts and duplicate listeners.
2. Estimate memory for each resident texture, full-resolution target, depth buffer and history. Include decoded source images and transient uploads. Compare actual backing dimensions to CSS bounds. An internal DPR of 3 draws nine times as many pixels as 1 at fixed CSS size. Keep aiming and HUD size independent of scene resolution.
3. Select a degradation order for the measured bottleneck. Reduce reflection extent or secondary effects first when fragment-bound. Reduce expensive perception frequency and batch repeated props when CPU-bound. Preserve hit timing, collision shapes, warning cues and input sampling. Keep a manual quality lock and an accessible low-motion option.
4. For adaptive quality collect stable windows. Trial three over-budget windows to step down and eight well-under-budget windows to step up. Use separate thresholds, a cooldown after resizing and one change per decision. Clear stale samples on resume. Test oscillating load near the boundary before enabling automatic recovery.
5. For touch, capture pointer IDs separately, support simultaneous movement and action, handle cancellation and browser edge gestures. Recompute layout and inverse picking after rotation, fullscreen, browser bar movement and keyboard changes. Respect safe areas. Keep pause and mute reachable without covering the main threat.

## Failure exercise

Start a swipe, rotate, lift outside the control, background the tab, return and restart while muted. Confirm a clean input state, no sound leak or time jump, and no duplicate render targets. Test audio denial, graphics restoration, slow decode and unavailable storage. Report playable tier, sustained frame distribution, remaining hot path and limitations of simulated touch.

## Reproducible check

[Model and example assertions](assets/check.mjs) isolates one decision from this workflow. Run `node assets/check.mjs` in this skill folder with Node 20+ or translate the calculation into an engine test. The assertions verify the model only. Validate the integrated result in play.
