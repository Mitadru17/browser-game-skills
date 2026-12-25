// Mobile performance and touch | unit model, no project writes or external packages
import assert from "node:assert/strict";

function decide(ms,budget,tier){
  if(ms.length>=3&&ms.slice(-3).every(n=>n>budget*1.1)) return Math.max(0,tier-1);
  if(ms.length>=8&&ms.slice(-8).every(n=>n<budget*.85)) return Math.min(2,tier+1);
  return tier;
}

assert.equal(decide([24,18,24],20,2),2);
assert.equal(decide([23,24,25],20,2),1);
assert.equal(decide(Array(8).fill(15),20,0),1);
assert.equal(decide([55,55,55],20,0),0);
