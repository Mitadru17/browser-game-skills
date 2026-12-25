---
name: game-multiplayer-advanced
license: MIT
description: "Plan matchmaking and real-time sessions, reconcile predicted movement, handle late snapshots, reconnects, interpolation, rollback or disputed multiplayer events."
---

# Authoritative network play

Establish the trust boundary and the kind of match. A cooperative local session, asynchronous board game and competitive real-time match need different consistency guarantees. Keep the requested backend and transport. Record the unit of simulation, session identity, seat, match epoch, message sequence and version.

## Session and authority

- Match compatible builds and modes first. Then consider latency, available seats, party constraints and skill spread. Define how search expands over time. Reserve seats with an expiry. Confirm a player joins once even after retries. Distinguish queue cancellation from leaving an active game. End a room when its explicit policy permits.
- Let clients send bounded intent. The authority checks ownership, state transitions, timing, allowed movement and resource use. A command sequence is meaningful only inside one epoch. Acknowledge the largest contiguous processed sequence or use explicit gaps. Never acknowledge unprocessed input accidentally.
- For local prediction keep pending commands and their tick durations. On a newer snapshot restore authoritative pose, velocities, cooldowns and other simulation dependencies. Discard acknowledged commands, replay the remainder in order and smooth small visual errors independently. Snap teleport and respawn events. Suppress replayed sounds and rewards.
- Render remote actors from buffered snapshots at a time chosen for measured jitter. Interpolate between bracketing samples. Avoid blending across a discontinuity. Limit extrapolation and surface a stalled connection. Under queue pressure replace unsent obsolete positions, preserving ordered decisions and required delta baselines.
- For rollback, bound state history by the supported correction window, reproduce RNG and compare simulation hashes on the same inputs. For historical hits specify whose view counts, cap rewind and handle changed geometry consistently. Keep currency and match results idempotent outside reversible simulation.

## Failure exercise

Player A sends move sequences 41, 42 and 43. A snapshot acknowledges 42 at position 10 and command 43 moves two units. The predicted position becomes 12. Deliver an older snapshot, then a packet from the prior match, and verify neither moves the player. Disconnect during a pickup, reconnect with a new epoch and reconcile the full inventory before accepting new input.

Test at least two separate peers when available. Vary one-way delay, jitter, disconnect length and a late join. Compare final ownership, score commits, correction sizes and time to resume. State which conditions were simulated, which used a real service and what a local prediction test cannot establish.

## Reproducible check

[Model and example assertions](assets/check.mjs) isolates one decision from this workflow. Run `node assets/check.mjs` in this skill folder with Node 20+ or translate the calculation into an engine test. The assertions verify the model only. Validate the integrated result in play.
