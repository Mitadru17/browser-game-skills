// Authoritative network play | unit model, no project writes or external packages
import assert from "node:assert/strict";

function apply(state,snapshot,pending){
  if(snapshot.epoch!==state.epoch||snapshot.tick<=state.tick)return state;
  let x=snapshot.x;
  for(const p of pending) if(p.epoch===state.epoch&&p.id>snapshot.ack)x+=p.dx;
  return {epoch:state.epoch,tick:snapshot.tick,x};
}

const snap={epoch:2,tick:90,x:10,ack:42};
const next=apply({epoch:2,tick:80},snap,[{epoch:2,id:42,dx:4},{epoch:2,id:43,dx:2}]);
assert.equal(next.x,12);
assert.equal(apply(next,{...snap,tick:89},[]),next);
assert.equal(apply(next,{...snap,tick:92,epoch:1},[]),next);
