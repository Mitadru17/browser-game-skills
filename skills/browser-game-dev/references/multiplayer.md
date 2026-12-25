# Multiplayer when the brief calls for it

## Pick a synchronization model

- Same device: assign action maps per player, handle controller hot-plug, keyboard ghosting, shared pause and camera framing. No server is necessary.
- Asynchronous or turn-based: persist a room revision and accepted move log. Apply each move to the expected revision. Reject duplicate or stale actions and return the current state. Test players acting at the same time.
- Real-time action: choose an authority for world state. A server can accept numbered input commands, simulate fixed ticks and publish periodic snapshots. Keep simulation rate, snapshot rate and render rate distinct. Define ownership for every actor, timer and score.
- Deterministic lockstep or rollback: use only with repeatable simulation, bounded history, deterministic RNG and a plan for late inputs. Reproduce two simulations from the same input log and compare meaningful snapshots before investing in rollback. Floating-point physics and unordered iteration can diverge.

## Real-time example

A client sends a sequence number, intended tick and bounded action values. The host checks session, ownership, timing, movement constraints and cooldowns. It decides hits, loot and scores. A snapshot includes a session epoch, server tick, last acknowledged input per player, entity IDs, poses and gameplay state.

1. **Prediction.** Apply the local movement immediately and retain unacknowledged commands.
2. **Reconciliation.** On a newer snapshot restore the confirmed state, discard acknowledged commands and replay remaining ones once in order. Smooth small presentation error. Snap large discontinuities or teleports and clear incompatible history.
3. **Interpolation.** Render remote actors a small buffer behind the estimated server time between snapshots. Tune delay to observed jitter. Limit extrapolation and show stalled state instead of coasting through walls.
4. **Events.** Give damage, pickups and rewards stable IDs. Suppress duplicate sounds or rewards when replaying. Keep reversible predicted effects separate from durable results. If using historical hit tests bound the rewind window and define fairness.
5. **Congestion.** Measure queued bytes and message age. Coalesce superseded positions before sending. Preserve reliable ordered decisions. Use a full snapshot after a missing delta baseline. Understand the chosen transport's ordering guarantees before assuming drop or reorder behaviour.
6. **Reconnect.** Keep room, player and connection identity distinct. Join with an authorized session, request a fresh snapshot, clear obsolete inputs and reject messages from an old match. Decide whether a disconnected avatar stops, times out or is replaced. A local pause menu usually cannot freeze a shared match.

## Verification

Run independent clients. Compare results under latency, variable delay, temporary stalls, duplicate application events, late join, refresh, reconnect and simultaneous pickup. Check ownership transfer, one winner per exclusive item, consistent final score and one result commit. Compare tick, acknowledgement, correction distance and buffer depth in a development HUD. A simulated second player verifies local rules only. State whether an actual network session was exercised.
