// Locomotion, IK and physical animation | unit model, no project writes or external packages
import assert from "node:assert/strict";

function reach(a,b,d){
  const lo=Math.abs(a-b),hi=a+b;
  return Math.max(lo,Math.min(hi,d));
}
function plantedError(ankle,platform,offset){return Math.abs((ankle-platform)-offset)}

assert.equal(reach(4,3,9),7);
assert.equal(reach(4,3,0),1);
assert.equal(plantedError(7,5,2),0);
assert.equal(plantedError(9,7,2),0);
assert.equal(plantedError(10,7,2),1);
