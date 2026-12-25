---
name: game-open-world
license: MIT
description: "Implement world partitioning, asynchronous cell loading, persistent changes, traffic simulation, origin rebasing and far-distance detail for traversable game worlds."
---

# Streaming open worlds

Map the fastest legal route, sight distance, teleport destinations and worst observed time from request to usable collision. Record memory under normal travel, a fast reversal and a teleport. Treat resident assets, active simulation and visible detail as separate sets.

## Make streaming safe for play

1. Assign cells by mathematical floor of position divided by cell width, including negative coordinates. Keep stable world and entity IDs independent of pooled instances. Use an integer cell index plus local offset for large coordinates. Rebase at a simulation boundary and update physics, audio, trails, previous poses, navigation and camera together.
2. Derive lead distance from speed times a conservative loading latency plus braking and safety margin. At 40 m/s and 1.4 s measured latency the player travels 56 m before the cell is usable. Add 30 m reserve and prefetch at least 86 m along the route. Measure turns, elevated roads and visibility through tunnels separately.
3. Track requested, decoded, collision-ready, render-ready, active and retiring states. Give each request an epoch. On completion confirm the cell is still desired in the same epoch before activating. Release obsolete results. Reference-count shared resources. Avoid deleting a texture still used in the next cell.
4. Add a larger retirement radius and minimum residence time to prevent oscillation. Bound decode jobs, mesh creation and uploads per frame. Reserve memory for the next crossing. Under pressure lower distant detail or block a transition visibly until essential collision is valid. Avoid a single invisible physics hole.
5. Give pedestrians and vehicles stable ownership across boundaries. Promote a distant schedule to a local agent outside direct view. Preserve progress and destination when demoting. Handle simultaneous transfer from neighbouring cells once through a central ID registry. Update paths after changes to bridges, doors and construction.
6. Persist only differences from a versioned baseline, such as destroyed props and claimed rewards. Load the baseline and apply deletions before spawning. Preserve event identity across reloads. Reconcile procedural generator changes explicitly.

## Break it deliberately

Drive diagonally through a four-cell corner, oscillate across zero, teleport while decoding, then reload a changed cell. Compare visible seams, active IDs, duplicate rewards, missing colliders, orphan traffic and peak memory. Simulate a slow or failed request and verify safe recovery. Draw requested and resident rings in development, log queue age and worst frame, then remove the overlay for normal play.

## Reproducible check

[Model and example assertions](assets/check.mjs) isolates one decision from this workflow. Run `node assets/check.mjs` in this skill folder with Node 20+ or translate the calculation into an engine test. The assertions verify the model only. Validate the integrated result in play.
