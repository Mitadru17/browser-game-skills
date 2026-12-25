// Streaming open worlds | unit model, no project writes or external packages
import assert from "node:assert/strict";

const cell=(x,size)=>Math.floor(x/size);
const current=(epochs,key,id)=>epochs.has(key)&&epochs.get(key)===id;
const lead=(v,latency,reserve)=>Math.ceil(v*latency+reserve);

assert.equal(cell(-.01,64),-1);
assert.equal(cell(64,64),1);
const epochs=new Map([["road",3]]);
assert.equal(current(epochs,"road",2),false);
assert.equal(current(epochs,"road",3),true);
epochs.delete("road");assert.equal(current(epochs,"road",3),false);
assert.equal(lead(40,1.4,30),86);
