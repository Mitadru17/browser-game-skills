---
name: game-animation-systems
license: MIT
description: "Build locomotion blending, inverse kinematics, procedural foot placement, secondary motion and ragdoll recovery. Diagnose foot sliding, snapping, pose conflicts and rig retargeting."
---

# Locomotion, IK and physical animation

Identify who owns position and orientation in every state. Determine the character's scale, rest pose, bone axes, bind transforms, skeleton version, authored root travel and action timing. Capture one walk, start, sharp turn, slope, stair and interrupted action with the root trajectory and foot contacts visible.

## Pose evaluation order

1. Feed the state machine from authoritative grounded state and velocity in character space. Add entry and exit hysteresis for idle. For a blend space, normalize diagonal movement and synchronize clips using matching contact markers. Blend rotations along the shortest valid arc. For retargeting, map rest offsets and limb lengths before tuning weights.
2. Choose root-driven or controller-driven movement per state. For root motion, request clip delta through collision and compare requested with achieved travel. For controller motion, scale clip cadence within a natural range before adjusting stride length. A 1.6 m cycle over 0.8 s implies 2 m/s. At 2.5 m/s, trial 1.25× playback and check contact drift. A nearly stationary turn needs a dedicated pose.
3. Blend upper-body actions with a bone mask and additive offsets relative to the correct reference pose. Evaluate two-handed grip after recoil if the off-hand must remain attached. Avoid applying aim twice in camera and spine. Test left and right limits with the largest equipped item.
4. On contact, sample support below each ankle. Reject steep or remote hits. Store the target in the moving support's space and preserve the planted interval. Limit pelvis correction to a comfortable reach, preserve knee bend direction and blend out before toe-off. Use a soft reach limit for a two-bone solve. Release stale contact on teleport or a destroyed platform.
5. For physical takeover, initialize bodies from the last animated pose and velocities. Avoid simultaneous animation and physics writes. On recovery wait for tolerable motion, identify face-up or down orientation, find capsule clearance, align the root to the pelvis and blend through the corresponding rise clip. Offer a valid fallback if clearance fails.

## Acceptance

Compare support-relative foot motion across each planted interval. Check discontinuity at wrap, landing and animation interruption at two presentation rates. Reduce distant IK update cost without changing hit windows. Report the constraint order, root owner, maximum observed slide, remaining clip limitations and the original action that now reads correctly.

## Reproducible check

[Model and example assertions](assets/check.mjs) isolates one decision from this workflow. Run `node assets/check.mjs` in this skill folder with Node 20+ or translate the calculation into an engine test. The assertions verify the model only. Validate the integrated result in play.
