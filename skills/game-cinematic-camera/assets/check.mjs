// Cinematic gameplay cameras | unit model, no project writes or external packages
import assert from "node:assert/strict";

function occupancy(height,distance,fovDegrees){
  if(!(distance>0&&fovDegrees>0&&fovDegrees<180))throw new RangeError("projection");
  return height/(2*distance*Math.tan(fovDegrees*Math.PI/360));
}

assert.ok(Math.abs(occupancy(2,2,90)-.5)<1e-9);
assert.ok(occupancy(2,4,60)<occupancy(2,3,60));
assert.throws(()=>occupancy(1,0,45));
