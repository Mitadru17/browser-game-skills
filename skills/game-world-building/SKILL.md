---
name: game-world-building
license: MIT
description: "Design coherent settlements, wilderness, interiors and routes. Use for believable scene layout, landmarks, environment storytelling, traversal or procedural dressing."
---

# World building and spatial storytelling

Treat the map as a place people or creatures use. Establish the scale of a door, step, lane, shelter and viewing height in project units. Extract the player's speed, jump, turning radius, camera footprint and interaction range. Plan the playable boundaries before generating detail.

## From systems to streets

1. Choose a constraint that shapes the place. Water flows downhill, markets follow foot traffic, settlements need an approach and an exit. Draw a terrain or floor plan with a public spine, shortcuts, restricted edges and at least one way back. For a wilderness substitute ridges, valleys, migration paths and seasonal hazards.
2. Build a graph of landmarks, checkpoints and traversal links. Label edges with direction, duration, unlock conditions, risk and actor clearance. Model keys and doors as changes in state. For a single-use key count remaining charges. A path that works with all doors open can still strand a new player. Check start to objective and return separately.
3. Graybox the largest forms. Establish an arrival view, a point of partial concealment, a reveal and a recovery space. Place a landmark before a consequential turn. Check the view from the shortest character with the widest allowed camera. Avoid sightlines that promise a reachable door behind invisible collision.
4. Give each district a practical material source, silhouette, wear pattern and recurring sound. Reuse construction modules at a consistent grid. Variation can come from age, repair or flood level. Scatter props with a stable seed and exclusion masks for doors, sidewalks, spawn clearance and interaction arcs. Rebuild one cell twice and compare placements.
5. Assign schedules to a small set of residents. Trace where supplies arrive, where work happens and where waste goes. Dress the locations where routines overlap. Simulate only the interactions that affect play. Represent distant activity with cheap timed state.

## Example · flood market

A player enters at a ferry, sees a bell tower over awnings and needs a pump key at the repair yard. At high tide the direct alley closes. A roof path returns to the tower without using the key. Offer wet stairs, a tide gauge and rolled shutters as evidence before the choice. Test a return after spending the key and a spawn at the yard after saving. Remove one landmark and watch whether the route still makes sense.

## Completion criteria

Walk each approach both ways. Record traversal time, first wrong turn, unintended shortcuts, camera snags and inaccessible interactions. Check a dense view against collision and draw budgets. Deliver a legible route graph or annotated blockout, one dressed route, reusable placement constraints and remaining problems. For very large areas hand off loading, persistence and visibility to game-open-world.

## Reproducible check

[Model and example assertions](assets/check.mjs) isolates one decision from this workflow. Run `node assets/check.mjs` in this skill folder with Node 20+ or translate the calculation into an engine test. The assertions verify the model only. Validate the integrated result in play.
