// World building and spatial storytelling | unit model, no project writes or external packages
import assert from "node:assert/strict";

function reachable(edges,start,flags) {
  const seen=new Set([start]);
  for(const node of seen) for(const [a,b,key] of edges)
    if(a===node && (!key || flags.has(key))) seen.add(b);
  return seen;
}

const links=[["ferry","yard"],["yard","tower","key"],["tower","ferry"]];
assert.ok(!reachable(links,"ferry",new Set()).has("tower"));
assert.ok(reachable(links,"ferry",new Set(["key"])).has("tower"));
assert.ok(reachable(links,"tower",new Set()).has("ferry"));
