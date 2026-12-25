---
name: game-advanced-rendering
license: MIT
description: "Design and debug multi-pass game rendering, screen-space lighting, temporal reconstruction, offscreen targets, shader budgets and GPU fallbacks in WebGL, WebGPU and game engines."
---

# Advanced real-time rendering

Start from a visible failure in a reproducible shot. Capture a still, a slow pan and an abrupt cut under identical settings. Identify the actual backend, antialiasing path and target formats. Keep a known-good bypass that still performs the correct display conversion.

## Map the frame

1. For every pass list input, output, extent, format, sample count, lifetime, colour encoding and depth convention. Mark which pass owns exposure, tone mapping and display conversion. Check read-before-write and read/write aliasing. Use separate history targets and swap only after a completed frame.
2. Determine whether depth is reversed, which clip interval applies and whether normals are world or view space. Reconstruct positions using the inverse projection for the actual camera. Round-trip known near and far surfaces back to screen coordinates. Test a camera translation and rotation independently. Handle background depth explicitly.
3. For screen-space indirect light, sample a bounded region at reduced resolution. Reject unrelated surfaces using depth, orientation and distance. Avoid accumulating the pass's own previous output as unlimited energy. Fade unreliable hits into baked irradiance or probes. Check a bright emitter leaving the frame and a pillar crossing the foreground.
4. For temporal reconstruction, write motion for moving and skinned objects, keep jitter conventions consistent and reject invalid history at disocclusions. Compare history in a common exposure domain and clamp it against a current neighbourhood. Reset on hard cuts, projection changes and incompatible target sizes. Give translucent effects a separate policy.
5. Combine opaque lighting, transparent surfaces and post passes according to their declared domains. Compare emissive energy before and after bloom. Composite display UI at a deliberate point. Restore viewport and scissor state after inset views.

## Cost and fallback

At 1920×1080 two RGBA16F history textures take about 31.6 MiB before any other attachments. At half dimensions both take about 7.9 MiB. Count resolves, mipmaps and simultaneous transient targets separately. A reduction in allocation is not proof of faster execution. Profile the same route using GPU timing where available. Record disjoint samples as invalid.

Try a lower-resolution reflection with depth-aware upsampling first for bandwidth pressure. If geometry submission dominates, exclude hidden layers or reuse a probe. If the preferred format cannot be rendered or filtered, switch to a compatible variant and bypass dependent passes. Verify the low tier independently after a graphics reset. Report matched evidence, target graph, resource cost, validity assumptions and remaining offscreen limitations.

## Reproducible check

[Model and example assertions](assets/check.mjs) isolates one decision from this workflow. Run `node assets/check.mjs` in this skill folder with Node 20+ or translate the calculation into an engine test. The assertions verify the model only. Validate the integrated result in play.
