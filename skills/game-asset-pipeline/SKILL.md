---
name: game-asset-pipeline
license: MIT
description: "Prepare Blender and DCC assets for game engines. Validate GLB, glTF, texture packs, skeletons, materials, compression, LODs and import settings against production budgets."
---

# Asset pipeline and runtime budgets

Identify the editable source, interchange file and generated runtime artifact. Keep originals intact and automate conversion into a separate output. Record provenance, author, license, version, target renderer, loader extensions and whether shipping source is permitted. An available download alone does not establish redistribution rights.

## Establish a reference asset

Use a known-size cube, a directional marker and a realistic hero model. Include one animated joint, a socket, opaque and cutout materials and an asymmetric marking. Compare world dimensions, up and forward, origin, handedness and winding before scaling the full collection. Check whether the importer applies units automatically. Do not bake transforms twice or break bind matrices to repair a display-only rotation.

## Conversion passes

1. Name meshes, joints, clips and sockets predictably. Separate collision proxies from visual detail and record which geometry casts shadows. Remove unintended hidden objects. Check triangulation and tangent basis across seams. Confirm LODs share pivot, animation contract and material conventions.
2. Bake unsupported procedural nodes to textures where needed. Preserve intended colour encoding, channel packing and UV selection. In metallic-roughness glTF inspect green roughness and blue metallic. Validate alpha mode, flipped normals and baked-light duplication under a neutral sky. Keep padding for expected mip levels.
3. Validate skin weights, influence counts and bone indices. Compare the first, middle and last poses of every important clip. Inspect idle wrap, root travel, weapon socket and a skinned clone playing a different action. Test shape keys through animation blending. Strip unused tracks only after measuring the error.
4. Export an uncompressed baseline. Then try geometry compression, KTX2 or lower resolution one change at a time. Record transfer, first decode, main-thread stall, approximate GPU residency, shader creation and visual loss. Test the actual shipping decoder and worker paths. Keep a fallback or a clear error for unsupported required extensions.
5. Load from the production subpath with a cold cache. Check external files, case, cross-origin policy, resource cleanup and an intentionally missing optional texture. A successful DCC reimport does not validate the target shader or loader.

## Release gate

Maintain a small asset manifest with stable ID, source revision, license, bytes, bounds, expected clip names and required features. Fail on missing dependencies, mismatched scale, absent required animations or a measured budget overrun. Provide a reversible conversion command, comparison evidence and a list of exceptions with reasons.

## Reproducible check

[Model and example assertions](assets/check.mjs) isolates one decision from this workflow. Run `node assets/check.mjs` in this skill folder with Node 20+ or translate the calculation into an engine test. The assertions verify the model only. Validate the integrated result in play.
