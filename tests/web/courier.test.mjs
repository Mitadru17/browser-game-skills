import test from 'node:test';
import assert from 'node:assert/strict';
import {chromium} from 'playwright';
import {mkdir} from 'node:fs/promises';

for (const touch of [false,true]) for(const name of ['last-light','signal-pass']){
  test(name+' recovery and win using '+(touch?'touch':'keyboard'),async t=>{
    const browser=await chromium.launch({channel:process.env.PLAYTEST_CHANNEL});
    t.after(()=>browser.close());
    const page=await browser.newPage({hasTouch:touch,viewport:touch?{width:375,height:740}:{width:960,height:760}});
    const errors=[];
    page.on('pageerror',e=>errors.push(e.message));
    await page.clock.install({time:new Date('2026-01-01T00:00:00Z')});
    await page.clock.pauseAt(new Date('2026-01-01T00:00:01Z'));
    await page.goto(new URL('../../examples/'+name+'.html',import.meta.url).href);
    const state=()=>page.locator('output').textContent();
    const step=ms=>page.clock.runFor(ms);
    const hit=async id=>{
      if(touch) await page.locator('#'+id).tap();
      else await page.keyboard.press({action:'Space',left:'ArrowLeft',right:'ArrowRight'}[id]);
    };
    const jump=name==='last-light';
    if(process.env.CAPTURES && !touch){
      await mkdir(process.env.CAPTURES,{recursive:true});
      await page.screenshot({path:process.env.CAPTURES+'/'+name+'.png'});
    }
    await hit(jump?'action':'right');
    await step(500);
    await page.locator('#pause').click();
    assert.equal(await state(),'Paused');
    await step(500);
    assert.equal(await state(),'Paused');
    await page.locator('#pause').click();
    await step(2400);
    assert.match(await state(),/Missed/);
    await page.locator('#reset').click();
    await page.setViewportSize(touch?{width:440,height:700}:{width:860,height:620});
    assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);
    if(jump){
      await hit('action');await step(1200);await hit('action');await step(2600);
    }else{
      await hit('left');await step(2200);assert.equal(await state(),'1 / 3 gates');
      await hit('right');await hit('right');await step(2000);
      assert.equal(await state(),'2 / 3 gates');
      await hit('left');await step(2000);
    }
    assert.equal(await state(),'Complete');
    assert.deepEqual(errors,[]);
  });
}
