---
name: game-combat-systems
license: MIT
description: "Design and debug melee combat, attack timing, dodge and parry rules, hit detection, combo branching and enemy encounters. Use for missed strikes, duplicate damage and unfair interruptions."
---

# Combat systems and response windows

Write the rules of one exchange before adding variety. Record attacker, target, facing, position, reach, stamina and move identity at the start. Use simulation ticks for authority. A clip delivers the pose and sound. A skipped render frame must not remove a valid hit.

## Define the move

- Give each attack an ID, resource cost, windup, one or more active intervals, recovery, movement curve, legal cancels, buffer length and interruption policy. Use half-open intervals. For a 60 Hz example, ticks 0–9 wind up, 10–13 hit and 14–27 recover. Allow a follow-up at 21–25 only on contact. Test tick 9, 10, 13, 14 and an input at the very end of recovery.
- Keep the hurt volume, attack sweep and solid body distinct. Sweep between previous and current weapon samples for fast motion. Filter layers and team, confirm reach and blockers, then register a hit by swing ID, target and intended hit phase. Multiple colliders on a torso cannot spend the same hit twice. A deliberate second pulse gets a new phase.
- Resolve ties consistently. One example is invalid target, invulnerability, successful parry, guard, armour and damage. Define whether a guard consumes stamina on a glancing hit, whether a parry cancels the attack and whether simultaneous lethal strikes trade. Collect contacts first when the design allows trades. Avoid an outcome based on array order.
- Store buffered commands with expiry and allowed transitions. Consume exactly one eligible command and clear incompatible commands on stun, pause or respawn. Prevent animation callbacks from a cancelled attack modifying a later state. Apply hit stop locally for network play and keep the authoritative tick moving.

## Teach the response

Give each threat a legible anticipation in pose and sound. Keep the damaging shape inside the telegraph. Distinguish block, parry, miss and hit through different timing and silhouettes. Budget simultaneous attacks by available escape space and recovery. Test the encounter with screen shake disabled, muted sound and a camera near walls.

## Reproduction

Record a short input tape and show the first divergent tick with hit volumes, phase, target IDs and applied events. Test two targets in one sweep, one target with two colliders, an interrupted windup, a guard break, a buffered follow-up and a retry. Report timing in ticks and milliseconds, tie policy and a replay that distinguishes the repaired behaviour.

## Reproducible check

[Model and example assertions](assets/check.mjs) isolates one decision from this workflow. Run `node assets/check.mjs` in this skill folder with Node 20+ or translate the calculation into an engine test. The assertions verify the model only. Validate the integrated result in play.
