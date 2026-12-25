// Readable game effects | unit model, no project writes or external packages
import assert from "node:assert/strict";

function maxLive(events){
  const ends=events.flatMap(([start,duration,n])=>[[start,n],[start+duration,-n]]);
  let live=0,peak=0;
  for(const [,delta] of ends.sort((a,b)=>a[0]-b[0]||a[1]-b[1])){
    live+=delta;peak=Math.max(peak,live);
  }
  return peak;
}

assert.equal(maxLive([[0,40,8],[20,50,9],[40,10,6]]),17);
assert.equal(maxLive([[0,1,4],[1,1,4]]),4);
assert.equal(maxLive([]),0);
