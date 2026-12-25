// Evidence-based game review | unit model, no project writes or external packages
import assert from "node:assert/strict";

function priority(f){
  if(!f.confirmed)return "investigate";
  if(f.loss||f.blocked)return "blocker";
  return f.affectsPlay?"major":"polish";
}

assert.equal(priority({confirmed:false,loss:true}),"investigate");
assert.equal(priority({confirmed:true,loss:true}),"blocker");
assert.equal(priority({confirmed:true,affectsPlay:true}),"major");
assert.equal(priority({confirmed:true}),"polish");
