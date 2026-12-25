# Design, levels and enemy behaviour

## Turn an idea into rules

Write enough to resolve implementation choices. A concise working brief can name the player's fantasy, primary verb, resource or constraint, source of uncertainty, feedback, failure, recovery and one reason to improve. Separate the smallest repeatable decision from session progression and long-term unlocks. Ship the first decision before designing unlocks.

**Example · lantern courier.** A skater can spend light to dash between lit islands. Bright routes refill slowly. Dark shortcuts save time but cost the reserve needed to brake. An empty lamp means coast to the next island or lose the parcel. The ring on the lamp shows available dashes, one dim pulse marks the last charge and the first fork safely demonstrates the trade. Best delivery time motivates a replay. The first build needs one fork, a refill, a finish, a failure and an instant reset.

**Acceptance tests.** A cautious player can finish without an upgrade. A skilled player can save time via the shortcut. Two dashes cannot spend one charge. Restart restores the lamp and clears the timer. If the best strategy is holding dash constantly, adjust recharge placement or opportunity cost before adding enemies.

## Choose genre-specific invariants

| Genre | Tune first | Test that breaks weak implementations |
|---|---|---|
| Platformer | Apex height and time, braking, coyote window | Leave the ledge on the final tick, jump just before landing, graze a tile seam |
| Top-down action | Aim space, dash invulnerability, readable telegraphs | A dash through two overlapping attacks consumes the intended damage once |
| Racer | Grip, steering versus speed, camera horizon and route visibility | Cross checkpoints backward, cut a corner, respawn beside the finish |
| Puzzle or board | Legal moves, solvability, undo, goal detection | Undo a chain reaction and replay it, load a board with no legal move |
| Tower defense | Path cost, range, targeting, economy and wave downtime | Place the final blocking tower, remove a target between shot and hit |
| Deckbuilder | Card zones, effect timing, draw order and resource conservation | Resolve simultaneous triggers, empty deck and duplicate input |
| Endless runner | Reachable obstacle sequences and difficulty ramp | Sample adjacent patterns at peak speed with the slowest allowed lane switch |
| Rhythm | Audio clock, calibrated device offset and graded hit windows | Inputs just inside and outside each window after pause and resume |
| Sandbox | Meaningful manipulation, resource ownership and reversal | Cancel mid-drag, undo placement, reload and inspect world consistency |

## Pace encounters

1. Introduce one mechanic in safety, ask for a clear decision, vary one constraint, combine known skills, then allow recovery. Place a checkpoint before the learning opportunity. Avoid replaying a long introduction after failure.
2. Design a navigable graybox. Mark start, destination, sightlines, safe pockets, contested routes, shortcuts and returns. Measure time to the first action, travel time between decisions, time lost to failure and where a new player gets stuck. Put guidance where the decision occurs.
3. Price a hazard in time. At 240 units/s a telegraph 144 units ahead gives 0.6 s before contact at constant speed. Subtract input and animation commitment plus time to move clear. If the remainder is too short, reveal earlier, widen the escape or slow approach. For braking use reaction distance plus `v² / (2a)` under constant deceleration.
4. Change one axis at a time, such as density, speed, resource scarcity or information. Record what caused deaths. Raise pressure by asking a new decision before merely increasing health. Use relief beats to make intensity perceptible.
5. For procedural levels use a documented seed, separate cosmetic RNG, generate under constraints and validate. Flood-fill connected walkable space for a simple grid. Include inventory, one-way edges and switches in the search state for locks. For action obstacles test actual movement envelopes. Cap retries and keep a known-good fallback.

## Enemy AI and combat

- Begin with a finite-state machine: patrol, investigate, windup, active, recovery, retreat. Give each transition a condition, timer, exit cleanup and interrupt policy. Avoid oscillation with different enter and exit thresholds. Give attacks a readable tell and a genuine response window.
- For perception, reject by range and field of view before a line-of-sight test. Store a last-known position and timeout. Separate sensing cadence from movement. Stagger expensive queries. Give distant agents a cheaper behaviour without letting them act unfairly offscreen.
- Choose BFS for equal-cost grids, Dijkstra for varied costs, A* for goal searches with an appropriate lower-bound heuristic, and a shared flow field for many agents approaching one target. Account for body radius, corners and blocked destinations. Replan when paths become invalid. Use local steering for separation.
- A utility score can choose among cover, pursuit and retreat. Normalize inputs, record the winning reason and add a switching cost. Use a behaviour tree when reusable action sequences justify its complexity. Debug with state, target, path, perception cone and cooldown overlays.
- For melee, keep attack identity and a per-swing set of targets. Distinguish a hurtbox from an outgoing hitbox. Define whether armour, invulnerability, parry or knockback wins on ties. For waves, limit simultaneous threats by their combined danger and approach angles. Give clear spawn warnings.

## Balance and progression

Track sources and sinks per encounter. Calculate expected damage from hit chance, damage and attacks per second, then check discrete breakpoints, reloads and overkill. A 30-health target against 10 damage needs three hits. Raising damage to 12 still needs three. A 15-damage upgrade changes the fight. If the first hit is immediate, three hits at two hits/s take one second before windup or travel.

Compare a safe, risky and novice strategy over the same seeds. Record completion, resource surplus, time, dominant choices and dead ends. Make a purchase offer a tradeoff or unlock a new verb. Protect against a run becoming unwinnable through a mandatory expense. Preserve the user's requested difficulty and assist options.
