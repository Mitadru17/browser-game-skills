import test from 'node:test';
import assert from 'node:assert/strict';
import { fixedClock, actionBuffer } from './loop.mjs';

test('equal travel across common refresh rates', () => {
  for (const fps of [30, 60, 90, 120, 144]) {
    let ticks = 0, x = 0;
    const c = fixedClock();
    for (let i = 0; i <= 10 * fps; i++) {
      const {alpha} = c.frame(i * 1000 / fps, dt => { ticks++; x += 95 * dt; });
      assert.ok(alpha >= 0 && alpha < 1);
    }
    assert.equal(ticks, 600);
    assert.ok(Math.abs(x - 950) < 1e-7);
  }
});

test('cap a stall, reset without catching up, ignore backwards timestamps', () => {
  const c = fixedClock({hz: 50, maxSteps: 3});
  let n = 0;
  const run = t => c.frame(t, () => n++);
  run(0);
  assert.deepEqual(run(1010), {steps: 3, alpha: 0.5, droppedMs: 940});
  c.reset();
  run(20000); run(19900); run(20010);
  assert.equal(n, 3);
  run(20020);
  assert.equal(n, 4);
});

test('a quick tap survives a render without ticks and fires once in a catch-up', () => {
  const a = actionBuffer(), c = fixedClock();
  let fired = 0;
  const tick = () => { if (a.take('jump')) fired++; a.endTick(); };
  c.frame(0, tick);
  a.press('jump'); a.release('jump');
  c.frame(6, tick);
  assert.equal(fired, 0);
  assert.equal(a.held('jump'), false);
  c.frame(55, tick);
  assert.equal(fired, 1);
});

test('repeat, multiple bindings, stale edges and focus loss', () => {
  const a = actionBuffer();
  a.press('go', 'KeyW');
  assert.ok(a.take('go'));
  a.press('go', 'KeyW'); a.press('go', 'touch9');
  assert.ok(!a.take('go'));
  a.release('go', 'KeyW');
  assert.ok(a.held('go'));
  a.press('dash'); a.endTick();
  assert.ok(!a.take('dash'));
  a.press('jump'); a.clear();
  assert.ok(!a.take('jump') && !a.held('go') && !a.held('jump'));
});

test('reject an invalid clock', () => {
  assert.throws(() => fixedClock({hz: 0}), RangeError);
  assert.throws(() => fixedClock({maxSteps: 0.1}), RangeError);
  assert.throws(() => fixedClock().frame(NaN, () => {}), TypeError);
});
