# Browser engineering under load

## Isolate the constraint

Trace one input from event timestamp through simulation tick, animation, submission and the presented result. Capture an ordinary route and the first hitch. Record visible frame intervals separately from simulation delta. Profile the same build with half the pixels, a frozen simulation and the first encounter already warmed. Choose a worker for demonstrated CPU pressure or main-thread responsiveness. Moving heavy pixel work to another thread alone does not reduce the GPU cost.

## Ownership and threads

- Draw a small table of owners for DOM, input, simulation, renderer, audio and persistence. One writer per mutable subsystem. A simple split keeps input and accessible HTML on the main thread, with pathfinding or procedural generation in a dedicated worker.
- Define messages with schema version, scene generation, job ID and simulation tick. Reject late results from old scenes. Time out a stuck job, bound outstanding work and let irrelevant jobs expire. Coalesce pointer positions while preserving button edges and release events.
- For large arrays use transferable buffers and a small pool. Transferring detaches the sender's buffer. Pass a slot back before reusing it. Test a dropped reply, out-of-order completion and reset while a job is in flight. Retain a synchronous reference path for deterministic comparison.
- For an OffscreenCanvas renderer detect support and test the intended context on a throwaway surface. Set up worker readiness and error handling before transferring the real canvas. Transfer control before creating a context on that element. After transfer the main thread owns layout, focus and CSS size. Send a resize message with logical size and chosen drawing-buffer size. Use a single scheduling owner. If initialization fails after transfer, reconstruct the rendering element and rebind its interactions or use an existing fallback element.
- Pause work on visibility changes, reconcile the latest dimensions and reset elapsed time on resume. On shutdown stop callbacks and terminate owned jobs. For shared memory verify shared buffer availability, isolation requirements and the embedder's response headers. Keep ordinary messaging available when unsupported. Avoid a blocking wait on the browser UI thread.

## WebAssembly boundary

Start with an isolated numerical kernel such as many-agent steering. Define units, input layout, maximum count, ownership and error signal. Compare the pure JavaScript and WASM versions on identical fixtures before adopting a build toolchain. Batch calls across the boundary rather than invoking one function per object. Recreate typed array views after linear memory grows. Validate offsets and sizes against the live memory. Separate transfer, instantiation and steady-state time. Use the host's WASM MIME type for streaming and a byte-buffer fallback when appropriate. Confirm the release host serves the binary, glue code and workers from the correct base path.

## GPU and storage fallback

Select a backend using actual adapter, context, format and feature support. A missing optional feature should remove only its dependent pass. Keep immutable CPU descriptions of pipelines, geometry and textures or a path to reload them. On loss stop submitting stale resources, recreate dependent views in order and invalidate temporal history. Test WebGL context loss in an isolated build. Simulate adapter rejection for the fallback test and distinguish this from physical GPU loss.

Budget decoded assets and transient render targets alongside the JS heap. Defer nonessential uploads and batch them within the measured frame budget. Verify a full memory cache, an uncached reload, an evicted save and a failed optional texture. Never report storage durability from a same-tab read alone.

## Worked case

A dungeon generator takes 44 ms on first entry. At a 60 Hz target that can occupy more than two display intervals. Measure generation apart from texture upload. Try starting the adjacent room one door earlier. If generation remains dominant, send the seed and geometry constraints to one worker. Check a return to the previous room while loading. A late result from the abandoned room must not overwrite the active map. Compare route time, longest visible interval and peak memory with the simpler prefetch before retaining the worker.
