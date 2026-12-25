---
name: browser-game-dev
license: MIT
description: Design, build, debug, optimize and playtest playable 2D and 3D browser games in JavaScript or TypeScript, Canvas, SVG, WebGL, WebGPU, Phaser, PixiJS, Three.js, Babylon.js or web engine exports. Use for gameplay mechanics, game feel, levels, controls, physics, touch, animation, game audio, saves, multiplayer, game rendering, mobile performance and browser game release checks.
---

# Browser game development

Deliver the kind of work requested. A playable build needs working rules, feedback and recovery. A bug report needs a reproducible failing path and a targeted fix. A design brief or code review can stay on paper. Preserve the existing engine, package manager, styling, saved progress and public APIs unless the task requires a change.

## Start with the player

1. Inspect project instructions, entry point, engine and version, run scripts, assets, tests, scene lifecycle and the current playable state. Reproduce an existing defect before editing where possible. Keep unrelated changes intact.
2. State the play promise in one sentence: “The player [verb] to [goal] while [pressure], learning [skill] from [feedback].” For a sandbox, define a satisfying action and the world's response. For a small fix, identify just the invariant that broke.
3. Choose the target inputs, viewport, device and success test. Use the brief and repo first. If details are open, choose reversible defaults, make significant assumptions visible and build. Ask only when an answer materially changes the work.
4. For a new game, implement one end-to-end playable encounter early. Show what to do in the opening view. Wire input → decision → simulation → visible response → consequence → next attempt. Demonstrate the hook before expanding content. Keep a game canvas or playfield central. A landing page, feature cards or inert menu cannot substitute for play.
5. Separate rules and time from rendering, sound and persistence where useful. Give one owner to each loop, listener and resource. Use existing engine facilities before adding another scheduler or dependency. Keep tunable values together with units and purpose.
6. Play the result, observe where the player hesitates, refine the highest-impact problem, and repeat. Test the actual built artifact when deployment or resource loading matters. Never claim device results from emulation alone.

## Choose the relevant chapters

Paths are relative to the skill folder. Read only the chapters needed for the current change. Each can be used without plugins. If working from the combined Markdown edition, find the matching filename heading.

| Question | Open |
|---|---|
| What should the player do, learn and want to repeat? How should levels or enemies work? | [Design, levels and AI](references/design.md) |
| Which engine, scene structure, timestep or restart model fits? | [Runtime architecture](references/runtime.md) |
| How do input, jumping, collisions, cameras and animation feel precise? | [Controls and motion](references/motion.md) |
| How should menus, touch controls, sound and accessibility work? | [Interface and sound](references/interface.md) |
| How do assets, saves, offline play and deployment survive real browsers? | [Loading and release](references/delivery.md) |
| How should two players share a world or recover from disconnects? | [Multiplayer](references/multiplayer.md) |
| What makes the art coherent at game scale, including pixel art? | [Art direction and 2D](references/art-direction.md) |
| How do I fix plastic materials or repetitive terrain? | [01–20 · Surfaces](references/surfaces.md) |
| Which light, shadow, water or atmospheric technique fits? | [21–40 · Light and depth](references/light-depth.md) |
| How do I improve effects, anti-aliasing and the grade? | [41–60 · Motion and finish](references/finish.md) |
| Advanced GI, weather, water, reconstruction, simulation, GPU and lens techniques | [61–125 · Advanced techniques](references/advanced.md) |
| How should colour management or post-processing be wired? | [Renderer notes](references/renderers.md) |
| Why is the game stuttering, and what can I reduce? | [Measurement](references/measurement.md) |
| How can I demonstrate the game works and prevent regressions? | [Playtest protocol](references/playtest.md) |

For a custom local simulation, adapt the optional [fixed-step clock and action buffer](assets/loop.mjs) and [executable contract tests](assets/loop.test.mjs). Use them as examples in engines that own the loop. Plain Markdown guidance works without Node or any helper.

## Add a specialist only when available

For a new engine integration consult its installed skill, for example `threejs-gltf-loading` or `phaser-core`. For one browser replay use `web-game-playtest`. For test, edit and replay use `game-autonomous-playtest`. Use `game-mobile-optimization` for a phone-specific slowdown and `game-visual-polish` for isolated art review. The bundled chapters cover each core workflow when installed alone. See [browser engineering](references/browser-engineering.md) for worker ownership, WASM, GPU fallback and pressure testing.

## Finish the task

- New game: verify first intentional input, core challenge, win/loss or meaningful progression, pause/resume where relevant and a clean second attempt. Check the requested input methods. A deliberate endless game can end on a score or personal best.
- Existing change: exercise the reported path, its nearest edge case and a connected feature. For visual work, preserve gameplay, lock a reference camera, isolate layers and compare matched views in motion. For performance, measure a repeatable route before and after.
- Use available build, test, browser, console and inspection tools. If a step is impossible, run the independent checks, explain the gap and give the shortest remaining reproduction. Avoid unverified success claims.
- Hand over the playable link or run command when available, controls and goal, key changes, checks and remaining limits. Keep debug overlays out of normal play. Publish only if requested.
