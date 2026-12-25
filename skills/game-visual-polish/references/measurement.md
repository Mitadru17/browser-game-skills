# Measurement and quality tradeoffs

## Establish comparable evidence

- Record build, scene, seed, route, time of day, hardware, browser or player version, resolution, device pixel ratio (DPR), internal scale, effects and display refresh. Use the same camera and input sequence. Capture an ordinary view, a stress view and a moving transition.
- Separate first load, first use of a shader or sound, steady play and repeated restarts. Warm both variants equally. Repeat short runs and include longer play on thermally limited devices if relevant. Keep profiling overhead comparable. A screenshot validates a moment. Use motion to assess ghosting and pacing.
- Frame interval budget in milliseconds is 1000 divided by target Hz. Examples are 33.33 at 30, 16.67 at 60, 11.11 at 90 and 8.33 at 120. CPU and GPU stages may overlap. Avoid assigning the full budget independently to each subsystem without measuring the whole frame.
- Log raw visible-frame intervals separately from clamped simulation deltas. Report median, p95, p99, longest visible hitch and frames above a stated tolerance. Sort ascending and take nearest rank `ceil(p * n) - 1` for zero-based indices. Use `1000 * n / sum(intervalsMs)` for overall FPS. Exclude hidden-tab gaps from active-play stats and test resume independently. Browser callback timing approximates pacing, not GPU execution time.
- Compare baseline and candidate on the same device. A capped 60 FPS can hide a loss of headroom. Where available, inspect GPU timing queries asynchronously, discard disjoint results and record CPU work separately. Note software rasterization and artificial throttling.

## Isolate the bottleneck

| Experiment | Likely cause when it helps | Next intervention |
|---|---|---|
| Halve internal width and height | Fill, post passes, bandwidth, transparent overdraw | Reduce affected pass resolution or coverage, inspect texture formats |
| Freeze simulation with the same draw list | AI, physics, per-frame scripts | Profile hot functions, broad phase, lower distant update rate |
| Keep triangle count but combine repeated objects | Submission overhead, state switches | Instance compatible meshes, atlas sprites, batch by material and spatial cell |
| Replace materials with an unlit diagnostic | Expensive lighting or shader variants | Reduce texture reads, light count, per-pixel branches or unnecessary lobes |
| Disable secondary views one at a time | Shadow, portal or reflection rendering | Tighten bounds, cull layers, cache static data |
| Revisit the same encounter | First-use compile, transfer or decode stall | Prewarm critical paths during a natural transition |
| Watch heap and live resources across restarts | Retained callbacks, scenes or buffers | Identify owners, dispose on unload, pool measured churn only |

Measure once more after each intervention. Changing several features simultaneously obscures attribution. For WebGL, consult [MDN's performance guidance](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/WebGL_best_practices).

## Set explicit costs

A 1920×1080 CSS view at DPR 2 creates 3840×2160 pixels. One RGBA8 surface needs about 31.6 MiB before depth, multisampling or additional targets. RGBA16F doubles that. Halving both axes quarters the pixels. A 2048² uncompressed RGBA8 texture is 16 MiB at its base and about 21.3 MiB with a full mip chain. Download size differs from resident memory. Account for transient decode buffers too.

- Use a measured DPR cap with a user override. Choose spatial cells for merging static geometry so culling still works. Use frustum culling, screen-size LOD with hysteresis and conservative animated bounds. Reserve occlusion culling for scenes where it pays for itself.
- Check compressed texture support and transcode time for KTX2/Basis. Preserve alpha, normal and mask quality. Mesh compression can reduce transfer while increasing decode work. Compare actual time to first play.
- For Canvas, profile redraw cost, path complexity, large translucent layers and repeated text metrics. Cache stable chunks and invalidate them on content or scale changes. For DOM, avoid alternating layout reads and writes in hot loops.

## Quality ladder example for an outdoor game

| Feature | High | Medium | Low |
|---|---|---|---|
| Grounding | Cascades and short contact AO | One close shadow region | Baked shade with contact blob |
| Water | Planar view plus depth foam | Probe plus dual normals | Tinted surface and one moving highlight |
| Depth | Local volumetrics | Height fog | Distance tint |
| Effects | Selective HDR bloom and particles | Reduced-size glow | Authored halos and impact sprite |
| Identity | Silhouette, cues and timing | Same | Same |

Start from the measured bottleneck. Preserve input sampling, collision accuracy, readable silhouettes, hazard timing, essential cues and text across tiers. Change one setting after sustained pressure. Use a longer recovery window and cooldown before increasing quality. Test tier switches during play and honour a manual lock.

## Evidence record

Record scene and device, exact setting delta, matched images, frame sample count and duration, median / p95 / p99, peak hitch, visual gain, regression and decision. If no runtime is available, state which files or captures support the diagnosis and identify the unmeasured cases. Never invent performance numbers.
