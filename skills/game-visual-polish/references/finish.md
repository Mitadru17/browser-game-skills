# 41–60 · Motion, effects and final colour

Compare paused and moving views. Keep a reference with post-processing bypassed but the correct display transform retained. Build the chain according to each pass's input requirements. The numbers below identify techniques, not render order.

## Motion that communicates

41. **Anticipation, action and recovery.** Show intent before an attack. Match the strongest pose to its active hit interval. Reserve recovery for a comprehensible counterplay window. Scrub at gameplay speed with debug hitboxes, then hide them and test again.
42. **Squash and stretch, arcs and follow-through.** Preserve approximate volume while accentuating acceleration. Offset trailing parts and settle to a stable pose. Keep collision authoritative and visual offsets small enough that a near miss still reads correctly.
43. **Hit stop and impulse feedback.** A short local hold can accentuate contact. Start with a small fraction of a second, check repeated hits and protect input capture. In synchronized play keep the server clock running. Give weak, blocked and critical hits distinct cues.
44. **Trails, ribbons and smears.** Sample a weapon tip or wheel by distance, fade with age and cap history. Reset on teleport, respawn and large discontinuities. Verify a trail cannot be mistaken for an active damage zone.
45. **Impact particles, sparks, debris and decals.** Spawn once from a contact event. Aim along surface normal and incoming direction. Differentiate stone chips from soft dust. Limit lifetime, screen coverage and bursts. Ensure the target remains visible through repeated impacts.
46. **Camera impulse, look-ahead and field of view (FOV).** Use a directional, decaying impulse for significant events. Set limits on stacked impacts. Apply visual offsets after the stable follow pose, check pointer alignment and leave the HUD stable. Provide reduced motion and shake controls.

## Sampling and temporal stability

47. **Multisample anti-aliasing (MSAA).** Smooth triangle edges where supported by the active render target. Compare diagonal silhouettes before and after enabling a composer. Check sample count on the actual target. MSAA has little effect on flickering texture detail or shader noise.
48. **FXAA and SMAA.** Fast approximate AA is inexpensive but can soften detail. Subpixel morphological AA detects and blends edge patterns. Compare fences, hair, silhouettes and thin fonts. Follow the pass's colour-space contract and composite crisp UI separately.
49. **Temporal anti-aliasing (TAA) and reprojection.** Jitter samples, reproject history with motion information and reject disoccluded or inconsistent samples. Reset history on camera cuts, resize and respawn. Test a bright weapon crossing a dark wall, foliage and fast skinned motion.
50. **Dynamic resolution and upscaling.** Change internal scene scale while holding layout, aiming coordinates and HUD resolution stable. Use smoothed pressure, hysteresis and cooldown. Resize dependent buffers and invalidate incompatible histories. If lowering scale does little, check CPU and draw overhead first.
51. **Sharpening and reconstruction.** Apply modest contrast recovery after an appropriate resolve or upscale. Look for ringing around text and popping foliage. Repair aliasing and excessive noise at the source before adding more local contrast.

## Exposure and grade

52. **HDR, exposure and adaptation.** Keep highlight information through lighting and effects where supported. Establish manual exposure using a repeatable neutral subject. If using adaptation, bound its range and response. Test a doorway, a brief flash and a dark corner. Keep UI independent of exposure.
53. **Emissive bloom.** Feed a bright linear signal into a suitable bloom pass. Compare input luminance against the threshold in the pass's domain. Use a mask for emitter-only glow when bright nonemitters must stay sharp. Inspect on a dark background and reduce radius or strength until shape returns.
54. **ACES filmic tone mapping and highlight roll-off.** Compare the engine's ACES-style curve with its neutral option at matched midtones. Inspect saturated signs, skin and cloud detail. Use a palette-preserving path for exact authored colours. Avoid a second display transform on the final quad.
55. **White balance and colour grading.** Correct unintended colour casts against neutrals, then shape lift, gamma and gain or apply a lookup table (LUT) in its authored domain. Audit separate channels for clipping. Check team and hazard colours together, especially at low brightness.
56. **Depth of field (DOF) and circle of confusion.** Use selective focus when the view has a clear subject. Check occlusion boundaries and focus lag during movement. Keep controllable targets, reticle and route sharp. Prefer a dedicated presentation camera for strong blur.
57. **Motion blur and shutter interval.** Use correct object and camera velocity with a capped shutter interval. Reset on cuts and exclude HUD. Test rapid spins and high-contrast moving targets. Offer an off setting and avoid blur as a remedy for uneven frames.
58. **Vignette and lens flare.** Use weak edge attenuation only where it guides focus. Tie flare to a bright source with visibility checks and smooth occlusion. Test hazards at all corners. Remove the effect if it competes with warning indicators.
59. **Chromatic aberration and lens distortion.** Reserve for intentional optical or status cues. Check straight edges, pointer alignment and peripheral text. Restrict channel separation and duration. Preserve an undistorted route for motion-sensitive players.
60. **Dithering, banding and film grain.** Inspect gradients before compression. Fix low precision or repeated encoding first. Subtle dither near quantization can break bands. Grain is an art choice. Check video capture, temporal stability and low-end displays before keeping it.

## Worked diagnosis · a washed-out neon alley

Hold the same frame with bloom disabled. If the pavement still clips, check colour encoding, exposure and the output pass. If only the glow obscures the exit, inspect the bright-pass buffer and mask. Reduce radius before dimming the sign itself. Walk past the sign into shadow and confirm the prompt and exit stay readable. On low tier swap the blur chain for a localized halo with bounded coverage.
