import test from 'node:test';
import assert from 'node:assert/strict';
import {readdirSync,existsSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {execFileSync} from 'node:child_process';

const root=new URL('../skills/',import.meta.url);
const names=readdirSync(root).filter(n=>existsSync(new URL(n+'/assets/check.mjs',root)));
assert.equal(names.length,15);
for (const name of names) test(name,()=>{
  const path=fileURLToPath(new URL(name+'/assets/check.mjs',root));
  execFileSync(process.execPath,[path],{timeout:5000,stdio:'pipe'});
});
