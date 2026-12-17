import os

ENTRY = """// One O(n) indexOf scan, no split/join; O(unique) memory. latin1 bytes 1:1: UTF-8 exact, no decode.
// Whole lines, quoted commas intact. Header once, not in Set: equal data row kept once.
// One probe/row: add() grows size only if new. Rope append; first wins, order kept.
import{readFileSync as R,writeFileSync as W,readdirSync as D,mkdirSync as M}from'node:fs';
M('/output',{recursive:true});
function run(src,dst){const s=R(src,'latin1'),L=s.length;
if(!L)return W(dst,'');
let i=s.indexOf('\\n'),e=i<0?L:i;e-=s[e-1]=='\\r';
let out=s.slice(0,e)+'\\n',set=new Set,p=i<0?L:i+1;
while(p<L){i=s.indexOf('\\n',p);e=i<0?L:i;
const r=s.slice(p,e-(s[e-1]=='\\r')),n=set.size;
if(set.add(r).size>n)out+=r+'\\n';p=e+1}
W(dst,out,'latin1')}
const a=process.argv[2];
if(a)run(a.includes('/')?a:`/input/${a}.in`,process.argv[3]||`/output/${a.split('/').pop().replace(/\\.in$/,'')}.out`);
else for(const f of D('/input'))if(f.endsWith('.in'))run('/input/'+f,'/output/'+f.slice(0,-3)+'.out');
"""

out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
    fh.write(ENTRY)
