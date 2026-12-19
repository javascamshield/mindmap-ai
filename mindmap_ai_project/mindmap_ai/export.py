"""Export a tree to Markdown, JSON, and a self-contained interactive HTML page."""
from __future__ import annotations
import json


def to_markdown(tree: dict) -> str:
    out = [f"# {tree['title']}", ""]
    def walk(n, d):
        for c in n.get("children", []):
            out.append("  " * d + f"- {c['title']}")
            walk(c, d + 1)
    walk(tree, 0)
    return "\n".join(out) + "\n"


def to_json(tree: dict) -> str:
    return json.dumps(tree, indent=2, ensure_ascii=False)


HTML = r"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>__TITLE__</title>
<style>
html,body{margin:0;height:100%;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:linear-gradient(135deg,#e8fbef,#fff0f6 50%,#ebe4ff)}
#wrap{width:100%;height:100%;overflow:hidden;cursor:grab}
#wrap:active{cursor:grabbing}
.bar{position:fixed;top:10px;left:10px;display:flex;gap:6px;z-index:5}
.bar button{background:#ffd6e5;color:#4a4063;border:2px solid #ffc2d6;border-radius:12px;padding:6px 12px;font-size:13px;font-weight:600;cursor:pointer}
.node rect{rx:10;ry:10;stroke-width:1.5;cursor:pointer}
.node text{font-size:12.5px;fill:#4a4063;pointer-events:none}
.node.root text{font-size:15px;font-weight:700}
.link{fill:none;stroke-width:3;opacity:.9}
.dot{fill:#4a4063;opacity:.9;font-size:11px;pointer-events:none}
</style></head><body>
<div class="bar"><button onclick="fit()">Fit</button><button onclick="setAll(false)">Expand all</button><button onclick="setAll(true)">Collapse all</button></div>
<div id="wrap"><svg id="svg" width="100%" height="100%"><g id="g"></g></svg></div>
<script>
const DATA = __DATA__;
const COLORS = ["#9be7b8","#ffc2d6","#bde0fe","#ffd8a8","#d4c4fb","#f9e79f","#a8ecec","#ffb3b3"];
const NW=230, XGAP=70, LINE=16, SLOT=14;
const svg=document.getElementById('svg'), g=document.getElementById('g'), wrap=document.getElementById('wrap');
let tx=40,ty=0,k=1;

function wrapText(t,max){const w=t.split(/\s+/),l=[];let c="";
  for(const x of w){if((c+" "+x).trim().length>max&&c){l.push(c);c=x}else c=(c+" "+x).trim()}
  if(c)l.push(c);if(l.length>4){l.length=4;l[3]=l[3].slice(0,max-1)+"…"}return l}

function prep(n,d,col){n.d=d;n.col=col;n.lines=wrapText(n.title,d==0?20:30);n.h=n.lines.length*LINE+14;
  (n.children||[]).forEach((c,i)=>prep(c,d+1,d==0?COLORS[i%COLORS.length]:col))}
prep(DATA,0,"#c9b8f5");DATA.col="#c9b8f5";

function vis(n){return n.collapsed?[]:(n.children||[])}
let cursor=0;
function layout(n){const ch=vis(n);
  if(!ch.length){n.y=cursor+n.h/2;cursor+=n.h+SLOT;return}
  ch.forEach(layout);n.y=(ch[0].y+ch[ch.length-1].y)/2}
function setAll(v){(function w(n,d){if(n.children&&n.children.length&&d>0)n.collapsed=v;(n.children||[]).forEach(c=>w(c,d+1))})(DATA,0);draw();fit()}

function draw(){cursor=0;layout(DATA);g.innerHTML="";const NS="http://www.w3.org/2000/svg";
  (function walk(n){
    vis(n).forEach(c=>{
      const x1=n.d*(NW+XGAP)+NW,y1=n.y,x2=c.d*(NW+XGAP),y2=c.y,mx=(x1+x2)/2;
      const p=document.createElementNS(NS,'path');p.setAttribute('class','link');
      p.setAttribute('d',`M${x1},${y1} C${mx},${y1} ${mx},${y2} ${x2},${y2}`);p.setAttribute('stroke',c.col);g.appendChild(p);walk(c)})
  })(DATA);
  (function walk(n){
    const gr=document.createElementNS(NS,'g');gr.setAttribute('class','node'+(n.d==0?' root':''));
    const x=n.d*(NW+XGAP);gr.setAttribute('transform',`translate(${x},${n.y-n.h/2})`);
    const r=document.createElementNS(NS,'rect');r.setAttribute('width',NW);r.setAttribute('height',n.h);
    r.setAttribute('fill',n.d==0?n.col:(n.d==1?n.col:'#ffffff'));r.setAttribute('stroke',n.col);r.setAttribute('stroke-width',n.d>1?3:1.5);gr.appendChild(r);
    n.lines.forEach((ln,i)=>{const t=document.createElementNS(NS,'text');t.setAttribute('x',12);t.setAttribute('y',LINE*(i+1)+1);t.textContent=ln;gr.appendChild(t)});
    if(n.children&&n.children.length){const t=document.createElementNS(NS,'text');t.setAttribute('class','dot');t.setAttribute('x',NW-14);t.setAttribute('y',n.h/2+4);t.textContent=n.collapsed?'+':'−';gr.appendChild(t)}
    gr.addEventListener('click',e=>{if(n.children&&n.children.length){n.collapsed=!n.collapsed;draw()}});
    g.appendChild(gr);vis(n).forEach(walk)})(DATA);
  apply()}
function apply(){g.setAttribute('transform',`translate(${tx},${ty}) scale(${k})`)}
function fit(){const b=g.getBBox(),W=wrap.clientWidth,H=wrap.clientHeight;
  k=Math.max(.6,Math.min(1,(W-60)/(b.width+b.x),(H-60)/(b.height+b.y)));tx=30-b.x*k;ty=(b.height*k<H-40)?(H-b.height*k)/2-b.y*k:20-b.y*k;apply()}
let drag=null;
wrap.addEventListener('pointerdown',e=>{drag={x:e.clientX-tx,y:e.clientY-ty}});
addEventListener('pointermove',e=>{if(drag){tx=e.clientX-drag.x;ty=e.clientY-drag.y;apply()}});
addEventListener('pointerup',()=>drag=null);
wrap.addEventListener('wheel',e=>{e.preventDefault();const f=e.deltaY<0?1.1:.9,r=wrap.getBoundingClientRect(),
  mx=e.clientX-r.left,my=e.clientY-r.top;tx=mx-(mx-tx)*f;ty=my-(my-ty)*f;k*=f;apply()},{passive:false});
draw();fit();addEventListener('resize',fit);
</script></body></html>"""


def to_html(tree: dict) -> str:
    data = json.dumps(tree, ensure_ascii=False).replace("</", "<\\/")
    title = tree.get("title", "Mind Map").replace("<", "&lt;")
    return HTML.replace("__DATA__", data).replace("__TITLE__", title)
