// Art direction at gameplay scale | unit model, no project writes or external packages
import assert from "node:assert/strict";

function luminance(rgb) {
  const linear = rgb.map(v => v/255).map(x => x <= .04045 ? x/12.92 : ((x+.055)/1.055)**2.4);
  return linear.reduce((sum,x,i) => sum+x*[.2126,.7152,.0722][i],0);
}
function contrast(a,b) {
  const [dark,light] = [a,b].map(luminance).sort((a,b)=>a-b);
  return (light+.05)/(dark+.05);
}

assert.equal(contrast([0,0,0],[255,255,255]),21);
assert.equal(contrast([95,33,6],[95,33,6]),1);
assert.ok(contrast([30,20,52],[146,251,230])>8);
