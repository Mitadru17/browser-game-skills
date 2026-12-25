// Vehicle handling and racing | unit model, no project writes or external packages
import assert from "node:assert/strict";

function stop(v,a,reaction){
  if(v<0||a<=0||reaction<0)throw new RangeError("invalid motion");
  return v*reaction+v*v/(2*a);
}
const yaw=(speed,angle,wheelbase)=>speed*Math.tan(angle)/wheelbase;

assert.equal(stop(20,8,.4),33);
assert.throws(()=>stop(5,0,0));
assert.equal(yaw(0,.4,2.5),0);
assert.ok(Math.abs(yaw(10,Math.PI/4,2.5)-4)<1e-9);
assert.ok(yaw(-10,.4,2.5)<0);
