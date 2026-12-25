---
name: game-character-design
license: MIT
description: "Design original game characters, readable proportions, customization pieces and facial poses that fit an existing skeleton, camera and animation budget."
---

# Character design and modular rigs

Start from the controllable role and normal viewing distance. Preserve the brief's identity features, body proportions, handedness and movement range. Name the three cues that must survive when the character is only a few dozen pixels tall. Check head, hands, carried item and feet against likely backgrounds.

## Prototype the silhouette

- Sketch front, profile, rear and one extreme action pose in a common scale. Establish root, centre of mass, support foot and line of action. Use big asymmetry for identification and secondary details for close shots. Avoid a weapon, cape or hair mass that hides a crucial tell.
- For sprites choose frame bounds from the largest pose, define an untrimmed pivot and store offsets after atlas trimming. Validate mirrored items and facing-specific text. For 3D check bind pose, joint axes, units, bone hierarchy, shoulder width and elbow and knee bend directions before sculpting details.
- Test bending with a squat, overhead reach, cross-body reach and torso twist. Check collapsed volume near elbows and hips, seam splits, and abrupt weight transitions. Add corrective shapes only after adjusting topology and weights. Follow the exporter's influence and joint limits. Compare in the actual runtime.

## Modular kit

Define slots, stable item IDs, supported skeleton revision, occupied regions, hidden skin masks, material channels, sockets and fallback visuals. A helmet can hide hair while preserving a ponytail socket. Two-handed equipment reserves both hands. Resolve conflicts deterministically, and make unequipping restore the previous valid appearance. Never serialize an array index as the permanent identity of a cosmetic.

Use matching bind transforms for skinned garments. Rigid attachments use sockets with an explicit local offset. Keep visual accessories out of hit detection unless the game explicitly grants protection. Reduce distant accessories before removing the role-defining silhouette. On the face separate eyelid closure, gaze, jaw and emotional expression. Combine speech and expression with bounded weights. Check teeth, eyelid clipping and transitions under side light.

## Example and review

For a repair courier, use a rectangular satchel, an oversized gloved hand and a short scarf. Test a crouch through a doorway with both a full satchel and the light kit. If the bag clips the arm, move its anchor and check the opposite swing before shrinking the bag. Confirm respawn restores the same appearance, an old saved ID has a defined fallback and a missing accessory cannot prevent play. Deliver the silhouette constraints, slot compatibility table, pose failures, runtime costs and validated combinations.

## Reproducible check

[Model and example assertions](assets/check.mjs) isolates one decision from this workflow. Run `node assets/check.mjs` in this skill folder with Node 20+ or translate the calculation into an engine test. The assertions verify the model only. Validate the integrated result in play.
