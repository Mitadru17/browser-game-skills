// Combat systems and response windows | unit model, no project writes or external packages
import assert from "node:assert/strict";

function connect(seen,tick,swing,victim,phase=0){
  const key=JSON.stringify([swing,victim,phase]);
  if(tick<10||tick>=14||seen.has(key))return false;
  seen.add(key);return true;
}

const hits=new Set();
assert.deepEqual([9,10,11,13,14].map(t=>connect(hits,t,"a",5)),[false,true,false,false,false]);
assert.ok(connect(hits,13,"a",6));
assert.ok(connect(hits,13,"b",5));
assert.ok(!connect(hits,14,"c",6));
