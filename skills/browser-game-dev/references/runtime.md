# Runtime architecture and time

## Match the renderer to the job

| Fit | Starting point | Constraint to check |
|---|---|---|
| Cards, turn-based grid, word or board game | DOM or SVG with semantic controls | Focus order and excessive node churn |
| Small arcade or procedural 2D | Canvas 2D with a logical world | Overdraw, text and high-DPI cost |
| Large sprite scenes with custom rules | PixiJS or existing sprite batcher | Atlas changes and interaction ownership |
| Scenes, tilemaps, arcade collisions and audio in 2D | Phaser or the project's engine | Engine update, scene shutdown and physics clocks |
| Bespoke 3D experience | Three.js with selected loaders and systems | Camera, asset lifecycle, animation and collision ownership |
| More integrated 3D scene tools | Babylon.js or project's engine | Feature support, physics plugin and build size |
| Existing Godot or Unity web export | Change source project and rebuild when available | Browser limits, generated files, compression and hosting |

Retain an existing stack for a small fix. On a blank project prefer the smallest setup that delivers the brief. Honour single-file, no-CDN, offline and framework constraints. For WebGPU detect availability, request a usable adapter and device, handle rejection and device loss, and verify the fallback with the feature unavailable. Keep capability checks separate from visual quality settings.

## State and ownership

- One session owns preferences and stable caches. A run owns world state, timers, RNG streams, score and subscriptions. A view owns render resources. A platform adapter owns DOM events, audio and persistence. These can be functions in a small file. Avoid a framework rewrite.
- Example state flow: boot → loading → ready → playing ↔ paused → results → playing. Include retry for failed loading. Validate transitions. Set terminal state once, disable further scoring, and commit the result once. A late asset promise from an old run must never mutate the current one. Abort or compare generation IDs.
- Use one simulation writer. Apply actions → update goals and AI → integrate → solve contacts → resolve damage, pickups and win rules → commit additions/removals → publish presentation events. Decide ties such as dying on the exit tile explicitly. Defer mutations when iterating. Keep visual randomness separate from gameplay RNG.
- Event identity lets sound, VFX, score UI and replays respond once. Use stable IDs and tick numbers. For rules tests, a serializable snapshot of player, world flags and counters is often enough. Never require a GPU for a score test.
- On restart, clear generated entities, per-run timers, effects, held input, pointers, hit sets, overlays and old callbacks. Reinitialize previous and current transforms together. Retain chosen settings. On unload, cancel frame requests, unsubscribe, stop voices, release owned GPU handles and leave shared caches valid. In component frameworks handle remounts and development double setup.

## Clock selection

Use event-driven transitions for turn-based play. Use elapsed seconds for simple visual motion. Use a bounded fixed step for collision-heavy local games. Respect engine callbacks and actual units. A browser animation timestamp is in milliseconds. Engine delta may already be seconds. Keep raw frame timing for diagnostics.

For a custom loop, see [loop.mjs](../assets/loop.mjs). Once imported, this sketch assumes application-owned functions and a single scheduled frame.

```js
const clock = fixedClock({ hz: 60, maxSteps: 5 });
const input = actionBuffer();
function frame(now) {
  if (mode === "playing" && !document.hidden) {
    const { alpha, droppedMs } = clock.frame(now, dt => {
      if (mode !== "playing") return;
      copyCurrentPoseToPrevious();
      simulate(dt, input);
      input.endTick();
    });
    recordDroppedTime(droppedMs);
    drawInterpolated(alpha);
  }
  frameId = requestAnimationFrame(frame);
}
```

- Start the loop once. Handle a transition to pause outside the simulation too, so a paused world can resume. On blur, hidden, resume or restart clear transient input and reset the clock. Snap previous pose to current on resume, spawn or teleport. Keep stalled tabs from simulating minutes on return. Render a paused menu independently where needed.
- Interpolate previous to current pose with the leftover fraction. Interpolation adds about one simulation tick of presentation delay. Consider current-state drawing for latency-sensitive local controls. Never feed an interpolated pose back into physics. Sample a following camera and target from the same presentation time.
- The example drops overdue ticks after a stall. Measure these drops. It intentionally slows local world time under overload. Use explicit resync for network play, a separate elapsed-time policy for timed challenges and tick-driven stepping for replays. Fixed stepping alone does not guarantee deterministic physics across machines.
- `take` consumes a press once. `held` stays true until all sources release. `endTick` clears remaining edges only after a simulation update. Use a timestamped queue instead for rhythm, rapid typing and ordered multi-tap games. Use a separate gameplay grace timer for buffered jumps.
- Run `node --test assets/loop.test.mjs` from the skill folder with modern Node to check the helper. A project integration still needs browser testing. [Browser animation timing](https://developer.mozilla.org/en-US/docs/Web/API/Window/requestAnimationFrame) describes refresh behaviour.
