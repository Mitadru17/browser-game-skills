// Advanced real-time rendering | unit model, no project writes or external packages
import assert from "node:assert/strict";

function bytes(w,h,bpp,copies,levels=1){
  let sum=0;
  for(let i=0;i<levels;i++){
    sum+=w*h*bpp*copies;
    if(w===1 && h===1) break;
    w=Math.max(1,Math.floor(w/2));h=Math.max(1,Math.floor(h/2));
  }
  return sum;
}

assert.equal(bytes(1920,1080,8,2),33177600);
assert.equal(bytes(960,540,8,2)*4,bytes(1920,1080,8,2));
assert.equal(bytes(4,2,4,1,10),44);
