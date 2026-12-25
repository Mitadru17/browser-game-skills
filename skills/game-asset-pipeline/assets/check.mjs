// Asset pipeline and runtime budgets | unit model, no project writes or external packages
import assert from "node:assert/strict";

function audit(asset,spec){
  const issues=[];
  if(!asset.license) issues.push("rights");
  if(asset.bytes>spec.bytes)issues.push("size");
  for(const c of spec.clips)if(!asset.clips.includes(c))issues.push("clip:"+c);
  for(const e of asset.requires)if(!spec.support.includes(e))issues.push("extension:"+e);
  return issues;
}

const a={bytes:20,license:"original",clips:["walk"],requires:["ktx2"]};
const spec={bytes:20,clips:["walk"],support:["ktx2"]};
assert.deepEqual(audit(a,spec),[]);
assert.deepEqual(audit({...a,bytes:21,clips:[]},spec),["size","clip:walk"]);
