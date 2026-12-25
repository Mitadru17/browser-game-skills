---
name: game-vehicle-physics
license: MIT
description: "Tune arcade and simulated vehicle handling, tire grip, steering, braking, drift, suspension, race checkpoints and chase cameras. Diagnose sliding, rollovers and unstable wheel contact."
---

# Vehicle handling and racing

Decide what skill the player should master. A time trial rewards a consistent racing line. A drift game rewards recovering angle. Record wheelbase, track width, mass, units, forward axis, gravity and fixed timestep. Hold the camera fixed for the first handling pass so camera lag cannot disguise yaw response.

## Derive the controller

1. Split horizontal velocity into forward and side components using an orthonormal ground frame. Smooth throttle, braking and steering separately. Preserve reverse steering behaviour. For an arcade bicycle model, yaw rate is forward speed times tangent of steering angle divided by wheelbase. Limit steering progressively at speed. Avoid a speed-independent spin at rest.
2. Tune acceleration from a target time to reach a speed, and braking from stopping distance. At 20 m/s with 8 m/s² constant deceleration, braking needs 25 m. Add 0.4 s reaction time and the cue must appear at least 33 m ahead on a flat road. Measure actual results on slopes and at low grip.
3. For arcade side damping use an exponential response in seconds. Ease rear grip down on drift entry and restore it gradually on exit. In a wheel model evaluate contact velocity at each wheel, project along the road plane and constrain combined longitudinal and lateral force by available friction. At very low speed blend to a stable constraint instead of dividing slip by a near-zero speed.
4. For suspension measure rest travel, compression and its time derivative. Spring force grows with compression and damping opposes motion. Cap extension and prevent a simple contact spring from pulling a wheel into the ground. Estimate stiffness from supported weight divided by static sag. Start damping near a fraction of twice the square root of stiffness times supported mass. Retune after changing substeps. Inspect bottoming, cresting and a single wheel on a kerb.
5. Apply impulses at intended force locations and keep visual wheel spin separate. Never write a rigid body's pose from two controllers. Reset residual velocity, wheel travel, steering smoothing and camera history at respawn.

## Repeatable track

Run the same start, straight brake, constant-radius turn, slalom, wet patch and jump at two display rates. Log speed, lateral error, yaw, steering, contact count and stopping distance. If it oscillates at rest, inspect contact normals and damping before grip. If cornering changes with refresh rate, inspect integration. Verify ordered checkpoint crossings, direction and shortcut rejection before storing a lap. Deliver the parameter table with units, before/after route measurements and remaining stability limits.

## Reproducible check

[Model and example assertions](assets/check.mjs) isolates one decision from this workflow. Run `node assets/check.mjs` in this skill folder with Node 20+ or translate the calculation into an engine test. The assertions verify the model only. Validate the integrated result in play.
