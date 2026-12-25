// Bounded playtest and repair | unit model, no project writes or external packages
import assert from "node:assert/strict";

function verify(states,errors){
  const [initial,hit,again,retry]=states;
  return errors.length===0&&states.length===4&&initial.present&&
    !hit.present&&hit.points===initial.points+1&&again.points===hit.points&&
    retry.present&&retry.points===initial.points;
}

const a={present:true,points:0},b={present:false,points:1};
assert.ok(verify([a,b,b,a],[]));
assert.ok(!verify([a,b,{...b,points:2},a],[]));
assert.ok(!verify([a,b,b,a],["exception"]));
assert.ok(!verify([a,a,a,a],[]));
