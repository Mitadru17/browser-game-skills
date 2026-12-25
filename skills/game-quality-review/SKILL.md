---
name: game-quality-review
license: MIT
description: "Audit a playable game or supplied footage for broken loops, unfair rules, accessibility defects, generic art direction and quality regressions. Rank findings and provide targeted acceptance checks."
---

# Evidence-based game review

Establish what kind of evidence is available. A screenshot supports composition findings. A clip supports timing observations. A source file supports a code hypothesis. A reproducible run supports a behavioural defect. Record which one applies to each finding. Respect intentional difficulty, style, unfinished prototype scope and constraints on modifying the project.

## Review in player order

1. Start from a clean launch. Identify first action, apparent goal and feedback. Test only visible controls initially. Time the path to the first meaningful decision. Record where the player needs information unavailable on screen. Separate a deliberate mystery from an unusable prompt.
2. Try a valid strategy, a plausible mistake and an unusual boundary action. Inspect empty resources, overlapping pickups, late jump, blocked path, simultaneous win and death, back navigation and repeated confirmation. Verify the reachable recovery path after each. A test shortcut that bypasses play can establish rules but cannot prove usability.
3. Test pause, tab switch, sound blocked, resize, low quality and a complete retry. Confirm the next run has one active loop, clean input, retained preferences and correct progress. Compare state before and after a failed save with disposable data.
4. Review visual hierarchy, silhouette, contrast, camera obstruction and consistency of collision and animation. Check muted play, alternative controls, motion reduction and smallest layout. Tie artistic critiques to a player consequence. For example, a bright sign draws attention away from the exit before a timed turn.
5. Record the same dense route before and after a performance change. Include frame intervals, loading spikes and memory trend over restarts. Separate a slow testing tool from a game defect by comparing runs with and without instrumentation.

## Rank and resolve

Classify blockers by whether a player can proceed or recover. Escalate repeatable loss of progress and inaccessible mandatory actions above cosmetic issues. Rank frequency and reach inside each severity. Keep uncertain reports separate until reproduced. For a review request give file or scene, shortest steps, expected, observed, evidence, impact, smallest useful fix and verification condition. For a repair request implement the smallest supported fix, run the original route and a neighbouring regression, and document what remains unverified.

Example finding: after completing a run, the finishing tap also starts a new game. On a touch device the results disappear before the score can be read. Require a new press after the transition, then test a long hold, a fresh tap and keyboard retry.

## Reproducible check

[Model and example assertions](assets/check.mjs) isolates one decision from this workflow. Run `node assets/check.mjs` in this skill folder with Node 20+ or translate the calculation into an engine test. The assertions verify the model only. Validate the integrated result in play.
