// Optional local-play utilities. No browser globals, dependencies or timers.
export function fixedClock({ hz = 60, maxSteps = 5 } = {}) {
  if (!Number.isFinite(hz) || hz <= 0 || !Number.isFinite(1000 / hz) ||
      !Number.isSafeInteger(maxSteps) || maxSteps < 1) throw new RangeError('clock options');
  const step = 1000 / hz;
  let last, pending = 0;
  return {
    reset() { last = undefined; pending = 0; },
    frame(nowMs, update) {
      if (!Number.isFinite(nowMs)) throw new TypeError('finite timestamp required');
      const elapsed = last === undefined ? 0 : Math.max(0, nowMs - last);
      last = Math.max(last ?? nowMs, nowMs);
      pending += elapsed;
      const due = Math.floor(pending / step + 1e-9);
      const steps = Math.min(due, maxSteps);
      // Drop excess whole ticks instead of catching up forever after a stall.
      pending = Math.max(0, pending - due * step);
      for (let i = 0; i < steps; i++) update(step / 1000);
      return { steps, alpha: pending / step, droppedMs: (due - steps) * step };
    }
  };
}

// Source IDs distinguish two bindings for one action, e.g. Space and a finger.
// Coalesces repeated presses of the same action within one simulation tick.
export function actionBuffer() {
  const down = new Map(), edges = new Set();
  return {
    press(action, source = action) {
      if (!down.has(action)) {
        down.set(action, new Set());
        edges.add(action);
      }
      down.get(action).add(source);
    },
    release(action, source = action) {
      const sources = down.get(action);
      if (sources?.delete(source) && !sources.size) down.delete(action);
    },
    held(action) { return down.has(action); },
    take(action) { return edges.delete(action); },
    endTick() { edges.clear(); },
    clear() { down.clear(); edges.clear(); }
  };
}
