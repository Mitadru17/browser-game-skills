# Prove that the game works

Choose the checks that match the change. For a small defect record the shortest failing sequence, expected state and observed state. Turn it into a regression test and replay the same sequence after the fix. For a new build validate a complete session and a fresh second run.

## Test at three levels

1. **Rules.** Step known inputs through the simulation without rendering. Check invariants after each tick. Examples include score credited once, nonnegative inventory, no tunnelling, cooldown cannot fire early, invalid moves leave the board unchanged, every generated start has a reachable goal.
2. **Integration.** Exercise real event handlers, transitions, asset readiness, storage and cleanup. Repeat restart several times and compare listener, timer, active entity and resource counts. Check two simultaneous inputs. Confirm pause freezes only intended clocks.
3. **Player view.** Use the available browser or automation tool to launch the actual build. Inspect console, failed requests, canvas pixels and state after meaningful input. A visible canvas may be blank, frozen or decorative. Verify cause and effect, including a second action after a transition.

## Repeatable browser route

| Stage | Action | Evidence |
|---|---|---|
| Cold start | Open from a clean session, wait for real readiness | First playable frame, loading failure path, no broken asset |
| Learn | Use the indicated controls without inspecting code | Player can identify goal and first action |
| Interact | Tap, hold, release, combine movement and action | Expected displacement or decision and one response per press |
| Challenge | Trigger hazard, reward, boundary and goal | Correct state change and understandable feedback |
| Interrupt | Hold movement, switch tabs, return, rotate or resize | No stuck input, catch-up burst, stretched layout or unmapped pointer |
| Recover | Lose or finish, retry, repeat the first encounter | Fresh run state, one active loop, retained preferences |
| Persist | Save, reload and repeat a known move | Correct schema, progress and no duplicate reward |
| Stress | Repeat a dense encounter and several restarts | Pacing distribution, bounded memory and stable cues |

Use a representative desktop viewport and a narrow touch layout when in scope. Include portrait and landscape where supported. Test a high-DPI screen, keyboard navigation, muted sound, reduced motion, lowest tier and a missing capability. Real touch hardware, browser emulation, headless rendering and tests of pure logic establish different things.

## Make failures reproducible

A development-only test adapter may expose a read-only snapshot and controlled tick advance, with the live scheduler suspended during manual stepping. Keep it out of production builds. Example contract:

```json
{"mode":"playing","tick":120,"seed":14,"player":{"x":80,"y":40,"grounded":true},"score":0,"entities":7,"units":"px, origin top left, +y down"}
```

For a pickup test, place a known collectible just ahead of spawn. Assert it exists. Press right, advance until overlap with a bounded timeout, release, assert score change and removal. Step through another overlap and verify no second credit. Restart and compare to the original snapshot except intentional counters. Repeat via actual UI with the live scheduler.

- Wait on observable state such as a loaded scene or visible result instead of fixed sleeps. Capture page errors and request failures from before navigation. Save a screenshot at the action and a short sequence for motion. Compare screenshots under controlled seed, camera, time, viewport and device scale.
- Record build ID, seed, input edges by tick, viewport, device and first divergent tick. Replay with cosmetic randomness separated. Reduce the level, entity count or input sequence until one cause remains.
- For balance, watch a fresh player when possible. Record time to first useful input, first voluntary retry and the first unexplained failure. Separate observations from guesses. Automated completion cannot demonstrate enjoyment.

## Failure triage

| Symptom | Localize first |
|---|---|
| Black view, HUD works | Canvas dimensions, actual camera and layers, context failure, shader logs, final render path |
| Game doubles speed after retry | Duplicate frame requests, scene listeners, timers or engine instances |
| Speed changes on a new monitor | Per-frame movement or millisecond/second mismatch |
| Tap lost on fast display | Edge cleared during a render with zero simulation steps |
| Pointer offset only on mobile | Letterbox origin, CSS transform, DPR applied twice or stale resize data |
| Stutter at first impact | Shader variant compilation, asset decode, allocation or synchronous storage |
| Saves revert after a win | Out-of-order writes, stale tab, quota failure or post-result reset |
| Build works only in development | Case mismatch, base path, missing workers, stale cache or server fallback |

## Handoff

Name the launch command or local artifact, controls, result, scenarios actually run and any unresolved issue. For an untested target specify the exact remaining check. Include relevant captures and measurements only when collected. Keep proposed improvements separate from delivered work.
