# Renderer integration

Determine the actual engine release, render backend, asset loader, shader abstraction, active camera, view layers and final output owner. Use the installed API or matching documentation. A setting on an inactive quality profile or an unused scene camera changes nothing.

## Three.js WebGL path

1. Trace a single pixel from loader through lighting, render targets and output. Inspect the model loader's existing assignments. For ordinary sRGB colour images loaded manually, mark colour and painted emission as `SRGBColorSpace`. Keep data maps in `NoColorSpace`. Respect a linear HDR environment's source encoding. Avoid retagging every texture on a loaded glTF.
2. In a standard glTF metallic-roughness asset, roughness uses green and metallic uses blue. Occlusion can share red when authored that way. Verify texture coordinate sets and scalar factors. A zero metalness factor can nullify a valid map. Check UV orientation and tangent handedness on manually replaced textures.
3. Compare `MeshStandardMaterial` under a neutral environment with the original shader. Enable physical material features only where visible. Inspect vertex colour multiplication and baked AO before adding screen-space occlusion. Generate or reuse a filtered environment using the renderer's supported PMREM path. Dispose owned targets on scene retirement.
4. For a conventional SDR WebGL rendering path, a possible starting point, after confirming support, is

```js
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1; // neutral trial, then match the art
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFShadowMap;
sun.castShadow = true;
actor.castShadow = true; // mesh, or traverse the actor's mesh children
ground.receiveShadow = true;
```

   Use current supported filters. Older examples using `PCFSoftShadowMap` can differ by release. Fit the sun's shadow camera, check its projection and set map size before allocation. Inspect animation bounds for disappearing casters. Skip scene-wide shadows for unlit sprite paths.
5. For `EffectComposer`, choose compatible buffers. A sample dependency chain is RenderPass → compatible AO/composite → linear HDR bloom → OutputPass → any pass explicitly requiring display-encoded input, such as the documented FXAA example. Passes that render their own beauty layer may replace the first pass. Confirm depth, sample counts and implementation details. Use one final rendering route per view. Do not render the scene again over composer output.
6. Size renderer, composer, depth targets and resolution uniforms from their own API conventions. Some accept CSS units with an independent pixel ratio. Inspect actual drawing-buffer dimensions to catch double scaling. Maintain the active camera projection on resize.
7. Use `onBeforeCompile` only on compatible WebGL materials. Track variant cache keys, shader includes and matching displacement in shadow/depth materials. For WebGPU builds, inspect supported node/TSL and post-processing paths first. Existing GLSL chunks and WebGL passes may have no equivalent. Maintain a tested fallback when required.

See [Three.js WebGLRenderer](https://threejs.org/docs/pages/WebGLRenderer.html), [standard materials](https://threejs.org/docs/pages/MeshStandardMaterial.html) and [OutputPass](https://threejs.org/docs/pages/OutputPass.html) for supported fields and pass order.

## Three isolation tests for a rainy racing scene

- **Chrome tyres.** Check whether the tyre and rim share a material instance. Temporarily clone the tyre material, disconnect roughness and metalness maps, and try metalness 0 with roughness 0.75 under neutral light. Restore one map at a time. A black roughness channel stays zero even with the scalar at one. Check packing and colour space before replacing the asset. Dispose temporary clones.
- **Smeared headlights.** A stationary halo suggests bloom or a glow sprite. A streak during movement suggests shutter blur. A trail lingering after the camera stops suggests temporal history. Disable each independently and repeat the same pan. Check the first frame after a cut.
- **A reflection blinks at the crest.** Inspect whether the source is still in the screen depth buffer. A probe can maintain a plausible sheen on an SSR miss, but cannot reconstruct the exact live offscreen road. For faithful geometry on a flat surface compare a planar capture. If the road itself vanishes, inspect object bounds, clipping and LOD first.

## Translate the intent into other engines

| Context | Trace this path | Common mismatch to check |
|---|---|---|
| Babylon.js | Active camera, PBR material, scene environment texture, image processing configuration, shadow generator and rendering pipeline | Exposure or gamma applied twice, missing caster registration, wrong handedness |
| Raw WebGL | Texture internal format and decode, framebuffer format and completeness, blend state, depth writes, final conversion | Shader conversion plus automatic conversion, stale viewport, unsupported float attachment |
| WebGPU | Adapter and device limits, canvas configuration, texture views, sample counts, depth format, bind groups and output shader | Pipeline format mismatch, unsupported feature, stale texture after resize or device loss |
| Godot | Export renderer, active WorldEnvironment, camera attributes, imported material flags and quality overrides | Editor renderer supports an effect the web export omits |
| Unity | Active build quality, render pipeline, colour space, volume layer masks, material shader and light baking | Desktop profile or editor-only effect differs from exported build, smoothness packed instead of roughness |
| Unreal | Camera and post-process volume priorities, exposure, scalability, material instances and lighting path | Editor cinematic settings obscure runtime quality, baked and dynamic lighting differ |
| Blender to runtime | Scene units, applied transforms, object origins, modifiers, UVs, material export support, baked maps and colour management | Procedural node graphs or view transforms absent from interchange output |

For an asset transfer, reimport the exported asset in a small target-runtime scene. Compare silhouette, scale, pivot, normals, texture channels, skin and clips under controlled light. A DCC preview alone cannot establish runtime appearance.
