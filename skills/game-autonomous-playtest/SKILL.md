---
name: game-autonomous-playtest
license: MIT
description: "Run repeatable game playtests, isolate a failing path, make scoped repairs when requested and replay the shipped build. Use for autonomous iteration, input regressions or a reproducible QA loop."
---

# Bounded playtest and repair

Define a bounded mission with the requested build, actions, result, stop condition and available time. Use the project's test runner or web-game-playtest for browser execution. For an unfamiliar game read visible controls and the source state transitions before generating actions. Work in an isolated profile or disposable save. Avoid shared rankings, purchases, production writes and real player sessions.

## Create a replay contract

Record build ID, launch command, viewport, refresh context, renderer, input method, seed, start state, schedule and expected assertions. Use real keyboard, pointer, controller or touch events when testing interaction. A test adapter may observe stable state and expose a deterministic fixture. Directly writing victory, movement or score cannot validate the public controls.

1. Wait for a meaningful ready state with a deadline. Capture initial state and a frame. Confirm the player can act. On failure collect console, network, asset and graphics evidence before changing code.
2. Choose an active journey, a negative case and recovery. For a pickup, verify initial presence, reach it, confirm removal and score once, pass through again, then retry and verify the reset. Use state transitions instead of arbitrary delays. Record raw input timing if the defect depends on refresh.
3. Capture screenshots at key states, a short sequence for motion defects and the first divergent tick for rules. Verify postconditions and runtime errors independently. A screenshot that differs after a click could just be an idle animation.
4. Minimize a failure by shrinking the input prefix, entities or level while preserving the seed. Reproduce twice if practical. Categorize harness issues such as missing video tools separately. When edits are authorized, change a single cause and add the smallest useful regression. Never silently relax a failing assertion.
5. Replay the original journey without privileged controls, one adjacent boundary and a fresh start. For delivery test the distributable artifact from the actual hosting layout. Keep each run's artifacts separate and scrub private paths, tokens and unrelated screen content.

## Stop and report

Stop after the requested tests pass, the agreed time or attempt bound is reached, or the next step needs missing access. If repeated attempts yield the same evidence, switch to diagnosis and report the blocker. State attempts, original failure, changed files, replay outcome and any remaining manual check. An automated win establishes completion for that route only.

## Reproducible check

[Model and example assertions](assets/check.mjs) isolates one decision from this workflow. Run `node assets/check.mjs` in this skill folder with Node 20+ or translate the calculation into an engine test. The assertions verify the model only. Validate the integrated result in play.
