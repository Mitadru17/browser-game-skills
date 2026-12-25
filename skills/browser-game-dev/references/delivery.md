# Loading, saves and web release

## Reach the first playable frame

- Inspect the declared build scripts, lockfile and deployment target. Test through a local HTTP server when the project uses modules, fetches or workers. If the requested deliverable must open directly from disk, use a compatible self-contained format and test that exact path. Never rely on a machine-specific asset path.
- Create a dependency map for the first encounter. Load essential rules, geometry, minimum textures, UI and controls first. Defer optional levels, alternate skins and decorative sounds. Report truthful stage progress when total bytes are unknown. A failed required asset needs a clear error and retry. Optional assets can use a visually consistent fallback.
- Distinguish fetched, decoded, uploaded and ready to draw. A network completion event alone cannot guarantee a responsive first turn. Profile decompression, image decode, first-use shader compilation and texture upload. Bound concurrent expensive decodes. Free temporary buffers. Discard stale results after scene changes.
- For 3D validate units, handedness, forward direction, origin, collision proxy, materials, animation names and attachment points in the exported GLB or glTF. Verify external images, buffers, KTX2 transcoders, mesh decoders and worker files in the production build. For sprites validate atlas names, pivots, frame duration and padding.
- Store the source, creator, usage permission and required attribution for imported assets. Keep distribution terms with the release. Use original substitutes for missing assets and clearly label any provisional replacements.

## Save design

Use a small versioned record for preferences and progress. An example shape is

```json
{"schema":2,"revision":17,"settings":{"muted":false,"motion":"reduced"},"progress":{"unlocked":["harbour"],"bestMs":42150}}
```

- Use small synchronous browser storage sparingly for preferences. Prefer IndexedDB for large asynchronous records or multiple stores. Storage may be blocked, unavailable, evicted or full. Let gameplay continue in memory and make unsaved progress visible.
- Parse defensively and validate types, ranges and content IDs. Test missing data, malformed JSON, unknown future schema and an older saved version. Migrate a copy stepwise and validate before replacing a known-good record. Preserve unreadable or newer records for recovery. Avoid a startup autosave that destroys them.
- Save at meaningful checkpoints and changes, with debounce where appropriate. Do not rely exclusively on unload. Serialize asynchronous writes or reject older revisions. Resolve concurrent tabs intentionally. Record a minimum or maximum for a best metric only when that merge matches the game's rules.
- Persist stable IDs, RNG state and tick-dependent timers for exact continuation. Reconstruct engine handles, DOM nodes, object references and audio sources. Reset input edges and interpolation. Test save → reload → next meaningful event, including a changed content version.
- Keep local best scores clearly local. Shared rankings and entitlements need trusted server state. Keep privileged keys outside browser bundles. Avoid adding accounts or remote tracking to a local game by default.

## Release checks

1. Build the actual distribution. Serve from the intended root or subpath. Inspect case-sensitive filenames, URL construction, base path, lazy chunks, fonts, audio, texture cross-origin access and correct MIME types. A server returning the HTML shell for a missing module can look like a JS parse error.
2. For engine exports verify compression headers match the packaged bytes and WASM loads correctly. Check worker paths and hosting prerequisites if threads or shared memory are used. Test a simpler build if the intended embedding host lacks those capabilities.
3. If offline play is requested, version the application shell and required content together. Install the new cache completely before retiring incompatible files. Keep current runs stable across updates. Test a cold visit, network loss, an offline restart after priming and a later update. Scope cleanup to the game's own caches.
4. Handle graphics loss gracefully. For WebGL stop drawing on context loss, request restoration through the appropriate event path when supported, then rebuild invalid GPU resources or use the engine's recovery hook. For WebGPU observe device loss and reinitialize dependent resources where possible. Keep a visible retry path if restoration fails.
5. For embeds test focus, resize, safe-area behaviour, blocked storage, pointer lock, fullscreen and audio permissions inside the target frame. Handle denial gracefully. Inspect a clean reload without cache, a slow connection, a missing optional asset and restart after loading failure.
6. Provide exact run and build commands, controls, content credits, tested targets and remaining limitations. Keep publication separate from local packaging. Use an existing approved deployment path only when requested.
