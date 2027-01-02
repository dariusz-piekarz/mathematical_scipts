"use strict";
const pi=Math.PI, deg=180/pi, seq=(a,b,n=81)=>Array.from({length:n},(_,i)=>a+(b-a)*i/(n-1));
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0), norm=a=>Math.hypot(...a), mul=(a,k)=>a.map(x=>k*x), add=(a,b)=>a.map((x,i)=>x+b[i]), sub=(a,b)=>add(a,mul(b,-1)), unit=a=>mul(a,1/norm(a)), cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]], clamp=x=>Math.max(-1,Math.min(1,x)), sg=x=>x<0?-1:1;
const xyz=(lon,lat)=>[Math.cos(lat/deg)*Math.cos(lon/deg),Math.cos(lat/deg)*Math.sin(lon/deg),Math.sin(lat/deg)];
const arc=(a,b)=>{let l=Math.acos(clamp(dot(a,b)));return seq(0,1).map(t=>unit(add(mul(a,Math.sin((1-t)*l)),mul(b,Math.sin(t*l)))))};
const circle=n=>{n=unit(n);let u=unit(cross(n,Math.abs(n[2])<.9?[0,0,1]:[1,0,0])),v=cross(n,u);return seq(0,2*pi,161).map(t=>add(mul(u,Math.cos(t)),mul(v,Math.sin(t))))};
const curve=(a,color,width=4,dash='solid',name='')=>({type:'scatter3d',mode:'lines',x:a.map(p=>p[0]),y:a.map(p=>p[1]),z:a.map(p=>p[2]),name,showlegend:false,line:{color,width,dash},hoverinfo:'skip'});
const points=(a,names,color,size=5)=>({type:'scatter3d',mode:'markers+text',x:a.map(p=>p[0]),y:a.map(p=>p[1]),z:a.map(p=>p[2]),text:names,textposition:'top center',textfont:{color,size:13},marker:{size,color},showlegend:false,hoverinfo:'text'});
function pair(data,p,name,color,size=5){let q=unit(p);data.push(points([q,mul(q,-1)],[name,name?name+'′':''],color,size))}
function line(data,n,color,width=3,dash='solid'){if(norm(n)>1e-8)data.push(curve(circle(n),color,width,dash))}
function sphere(){let a=seq(0,pi,29).map(u=>seq(0,2*pi,57).map(v=>[Math.sin(u)*Math.cos(v),Math.sin(u)*Math.sin(v),Math.cos(u)]));return {type:'surface',x:a.map(r=>r.map(p=>p[0])),y:a.map(r=>r.map(p=>p[1])),z:a.map(r=>r.map(p=>p[2])),colorscale:[[0,'#a8c9dd'],[1,'#a8c9dd']],showscale:false,opacity:.13,hoverinfo:'skip',showlegend:false}}
const pairs=[[0,1],[1,2],[2,0]], names=['A','B','C'];
const presets={acute:[0,70,120,70,-120,70],isos:[0,55,120,60,-120,60],scalene:[10,60,130,50,-110,72],negative:[0,30,120,30,-120,30],negative2:[0,23,110,31,-115,26]};
function setupControls(){
let panel=document.querySelector('#vertices');
for(let i=0;i<3;i++){let f=document.createElement('fieldset');f.innerHTML='<legend>'+names[i]+'</legend>'+['Długość','Szerokość'].map((l,j)=>'<label>'+l+' <output id="out'+(2*i+j)+'"></output><input id="ang'+(2*i+j)+'" type="range" min="'+(j?-89:-180)+'" max="'+(j?89:180)+'" step="1"></label>').join('');panel.appendChild(f)}
document.querySelectorAll('#vertices input').forEach(e=>e.addEventListener('input',()=>{document.querySelector('#preset').value='custom';update()}));
document.querySelector('#preset').addEventListener('change',()=>{let p=presets[document.querySelector('#preset').value];if(p)load(p)});
load(presets.scalene);
}
function load(v){v.forEach((x,i)=>document.querySelector('#ang'+i).value=x);update()}
function representatives(){let p=seq(0,5,6).map(i=>+document.querySelector('#ang'+i).value);p.forEach((x,i)=>document.querySelector('#out'+i).textContent=x+'°');let V=[xyz(p[0],p[1]),xyz(p[2],p[3]),xyz(p[4],p[5])];
let D=pairs.map(([i,j])=>dot(V[i],V[j]));let det=dot(V[0],cross(V[1],V[2]));
if(Math.abs(det)<.001 || D.some(d=>Math.abs(d)>.99999))return {error:'Układ zdegenerowany lub zbyt bliski degeneracji. Zmień wierzchołki.',V};
if(D.some(d=>Math.abs(d)<.0008))return {error:'Bok ma długość około 90°: dwa najkrótsze łuki. Ten wykres pokazuje przypadki z jednoznacznym krótszym bokiem; przesuń wierzchołek.',V};
V[1]=mul(V[1],sg(D[0]));V[2]=mul(V[2],sg(dot(V[1],V[2])));let eps=sg(dot(V[2],V[0]));
let [x,y,z]=V;let s=[norm(cross(y,z)),norm(cross(z,x)),norm(cross(x,y))];
return {V,eps,s,D};
}
function base(r){let data=[sphere()];r.V.forEach((p,i)=>pair(data,p,names[i],'#172437',5));if(!r.error){let [x,y,z]=r.V;for(let [u,v] of [[x,y],[y,z],[z,mul(x,r.eps)]]){let a=arc(u,v); data.push(curve(a,'#2563eb',7),curve(a.map(w=>mul(w,-1)),'#2563eb',5,'dash'));}}return data}
function plot(data){return Plotly.react('plot',data,{paper_bgcolor:'#fff',margin:{l:0,r:0,b:0,t:0},showlegend:false,scene:{aspectmode:'cube',xaxis:{visible:false,range:[-1.08,1.08]},yaxis:{visible:false,range:[-1.08,1.08]},zaxis:{visible:false,range:[-1.08,1.08]},camera:{eye:{x:1.20,y:1.00,z:.85}},uirevision:'cam'},uirevision:'gmk-el'},{responsive:true,displaylogo:false,scrollZoom:true})}
function info(r){return r.error || 'Obwód '+(r.eps===1?'zamknięty na sferze (ε = +1)':'antypodalny (ε = −1)')+' · boki a, b, c: '+[r.D[1],r.D[2],r.D[0]].map(d=>(Math.acos(clamp(Math.abs(d)))*deg).toFixed(1)+'°').join(', ')+'.'}
