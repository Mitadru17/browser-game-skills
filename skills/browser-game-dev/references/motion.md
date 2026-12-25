# Controls, collisions, camera and animation

## Input in the correct space

- Map devices to actions such as move, aim, confirm and pause. Record held state separately from pressed and released edges. Preserve brief taps through frames with no simulation update. Ignore repeated keydown for one-shot actions. Do not intercept browser shortcuts or text entry. Scope default prevention to active controls.
- Use physical key location when movement layout matters, provide rebinding or alternatives and display meaningful labels. Clear held and pending actions on lost focus. Track simultaneous touch sources by pointer ID. Capture a drag after pointer down, release on up, cancel or lost capture and reset on interruptions. A cancelled drag must not confirm a purchase or placement.
- For a borderless canvas with an axis-aligned CSS box, subtract its bounding rectangle origin from client coordinates. Convert to the same units as the drawing viewport. For a letterboxed viewport in backing pixels use the following pattern.

```js
function pick(e, canvas, view) {
  const r = canvas.getBoundingClientRect();
  if (!r.width || !r.height || view.w <= 0 || view.h <= 0) return null;
  const x = (e.clientX - r.left) * canvas.width / r.width;
  const y = (e.clientY - r.top) * canvas.height / r.height;
  const u = (x - view.x) / view.w, v = (y - view.y) / view.h;
  if (u < 0 || v < 0 || u >= 1 || v >= 1) return null;
  return { u, v, ndcX: 2 * u - 1, ndcY: 1 - 2 * v };
}
```

Use top-left viewport coordinates here. For 2D multiply normalized values by logical size and apply the inverse camera transform. For 3D unproject the normalized device coordinates through the active camera and raycast only relevant layers. Invert any additional CSS rotation separately. Test all four corners, split-screen views, page scroll and resize. Do not multiply by DPR a second time.

- For sticks, apply a radial dead zone and rescale the remaining length to 0–1. Normalize diagonal input only above unit length to preserve analog magnitude. Poll gamepads while active, track button edges and handle disconnection. Use relative mouse movement for pointer lock and offer an explicit re-entry action after Escape. Handle denial.
- Treat mouse or wheel deltas as accumulated displacement. Treat a held stick as a rate integrated over time. Multiplying mouse displacement by frame time again makes sensitivity depend on refresh rate.

## Tune movement from design measurements

**Example, positive Y downward.** For height H and time to apex T under constant acceleration, set gravity `g = 2H / T²` and jump speed `vy = -2H / T`. A 72 px jump with a 0.3 s ascent gives 1600 px/s² and −480 px/s. At 200 px/s horizontal speed, ideal symmetric flight spans 120 px at equal elevation. Discrete integration and input alter that result. Measure the actual apex and leave a fair landing margin.

- Specify acceleration as target speed divided by desired time to reach it. Tune braking and reversal separately. Approach a target velocity by at most acceleration times dt. For a responsive exponential follow use `1 - exp(-k * dt)` with k in inverse seconds. A fixed lerp fraction per render frame changes feel across devices.
- Coyote time is a brief permission to jump after walking off a ledge. Jump buffering stores intent just before landing. Try 80–120 ms for each as an experiment for a forgiving platformer. Spend both permissions on a successful jump, prevent a second jump from stale ground state, clear on respawn, and test one tick on either side of expiry. Shorten ascent on early release for variable height.
- For vehicles decompose velocity into forward and lateral components. Tune acceleration, speed-dependent turn rate, lateral grip, drift recovery and braking. Check the same slalom at two refresh rates. Separate the visible banking model from the stable collision shape.

## Resolve collisions deliberately

1. Use a broad phase such as a spatial hash or sweep to find candidates, then a narrow phase such as circle, AABB, capsule or separating axis test for the actual contact. Filter by layer and mask. Separate trigger events from solid resolution.
2. For a simple axis-aligned tile world, move and resolve each axis, clamp to the blocking face and remove only inward normal velocity. Derive grounded state from a support normal threshold and relative motion. Avoid treating side contact as a landing. Test corners, shallow slopes and gaps.
3. For thin barriers or fast projectiles, compare per-tick travel to obstacle thickness. Use a sweep or continuous collision detection, advance to the earliest hit and process remaining time with bounded iterations. A smaller render delta alone cannot prevent tunnelling.
4. Use previous and current foot positions relative to moving one-way platforms. Accept downward crossings from above. Define how platform motion carries the player and how drop-through expires. Inspect lift ceilings and crush rules.
5. Keep render meshes, triggers and collision shapes independently inspectable. For rigid bodies use the engine's world scale, solver and step. Avoid moving dynamic bodies through mesh transforms each frame. Handle begin, stay and end distinctly. Remove contacts when an entity despawns.

## Camera and character

- Follow a stable focus with a dead zone, velocity-based lead and damped recovery. Clamp after accounting for visible half-extents. Centre worlds smaller than the view. Reset on teleports and sudden cuts. For third-person views sweep a small volume from pivot to desired eye, pull in promptly on obstruction and ease back out. Inspect corners, low ceilings and walls behind the player.
- Pick orthographic or perspective from game reading needs. Maintain a fair view ahead on tall and wide devices. Keep aiming, predicted landing marks and reticle projection consistent with shake, recoil and zoom. Give reduced-motion users stable feedback.
- Use a locomotion blend by local speed and direction. Match footfall phase when switching clips. Drive planted foot timing from contacts or animation markers. Choose one owner for root displacement. Handle root motion against collision and keep network authority consistent. Check idle → run → turn → hit → recover, interrupting each transition.
- Align hit windows to gameplay ticks and sample visual poses accordingly. Emit footsteps only for grounded weight transfer. Use anticipation and follow-through on secondary limbs. Test slow motion for foot sliding, popped joints, mirrored sockets and equipment clipping, then judge again at full speed.
