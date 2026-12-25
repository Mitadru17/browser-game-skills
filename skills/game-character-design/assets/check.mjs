// Character design and modular rigs | unit model, no project writes or external packages
import assert from "node:assert/strict";

function outfit(items,rig) {
  const used=new Set();
  for (const item of items) {
    if(item.rig!==rig)return false;
    for(const slot of item.slots){
      if(used.has(slot))return false;
      used.add(slot);
    }
  }
  return true;
}

const pack={rig:2,slots:["back"]},bow={rig:2,slots:["R","L"]};
assert.ok(outfit([pack,bow],2));
assert.ok(!outfit([bow,{rig:2,slots:["L"]}],2));
assert.ok(!outfit([pack],1));
