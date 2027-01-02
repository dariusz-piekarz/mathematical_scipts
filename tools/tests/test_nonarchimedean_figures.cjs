const fs=require('fs'),vm=require('vm'),assert=require('assert')
const path=require('path')
const base=path.resolve(__dirname,'../../application/frontend/plots')+'/'
function load(name,initial){
 const html=fs.readFileSync(base+name,'utf8'), elems={}, calls=[], controls=[];
 const mk=(value='')=>({value:String(value),textContent:'',style:{},children:[],append(...args){this.children.push(...args)},addEventListener(_,f){this.oninput=f},querySelectorAll(q){return q==='input'?controls.filter(e=>e.type==='range'):controls.filter(e=>e.tag==='output')}});
 for(const [id,v] of Object.entries(initial))elems[id]=mk(v);
 const doc={getElementById(id){return elems[id]??=mk()},querySelector(q){return this.getElementById(q.slice(1))},querySelectorAll(){return Object.values(elems)},createElement(tag){const e=mk();e.tag=tag;controls.push(e);return e}};
 const ctx={document:doc,Plotly:{react(...args){calls.push(args)}},setInterval(f){ctx.timer=f;return 1},clearInterval(){ctx.timer=null},console};
 vm.createContext(ctx);
 const scripts=[...html.matchAll(/<script(?: [^>]*)?>([\s\S]*?)<\/script>/g)].map(m=>m[1]).filter(x=>x.trim());
 for(const s of scripts)vm.runInContext(s,ctx,{filename:name});
 function set(id,v){doc.getElementById(id).value=String(v)}
 function draw(){vm.runInContext('draw()',ctx);return calls.at(-1)}
 return {html,doc,elems,ctx,calls,controls,set,draw}
}
const results={}
let checks=0
let o=load('tcn_padic_tree.html',{p:3,n:17,d:3,info:''})
for(let p of [2,3,5])for(let n=-32;n<=32;n++)for(let d=1;d<=4;d++){
 o.set('p',p);o.set('n',n);o.set('d',d);let [id,fig]=o.draw();let D=Math.min(d,p===5?2:4),mod=(n,m)=>(n%m+m)%m;
 assert.equal(o.elems.info.textContent,'x ≡ '+mod(n,p**D)+' (mod '+p**D+').');
 let t=fig[2],hits=t.marker.color.filter(c=>c==='#0d9488');assert.equal(hits.length,D+1);assert.equal(t.x.length,Array.from({length:D+1},(_,k)=>p**k).reduce((a,b)=>a+b));checks++
}
results['tcn_padic_tree.html']=checks
o=load('tcn_ultrametric_balls.html',{a:0,b:4,k:2,info:''})
let before=checks;for(let a=0;a<8;a++)for(let b=0;b<8;b++)for(let k=0;k<4;k++){
 o.set('a',a);o.set('b',b);o.set('k',k);let [_,fig,layout]=o.draw();let eq=(a%2**k===b%2**k);assert.equal(o.elems.info.textContent.includes('kule identyczne'),eq);assert.equal(layout.shapes.filter(s=>s.line.width===3).length,eq?1:2);checks++
}results['tcn_ultrametric_balls.html']=checks-before
o=load('tcn_newton_polygon.html',{controls:'',roots:''})
before=checks;let inputs=o.controls.filter(x=>x.type==='range')
for(let mask=0;mask<5**5;mask++){let t=mask,a=[];for(let i=0;i<5;i++){a.push(t%5);t=Math.floor(t/5);inputs[i].value=String(a[i])}let [_,fig]=o.draw(),h=Array.from(fig[1].x);assert.equal(h[0],0);assert.equal(h.at(-1),4);let prev=-Infinity;for(let i=1;i<h.length;i++){let u=h[i-1],v=h[i],s=(a[v]-a[u])/(v-u);assert(s>prev);prev=s;for(let k=u;k<=v;k++)assert((v-u)*(a[k]-a[u])>=(k-u)*(a[v]-a[u]))}checks++}
results['tcn_newton_polygon.html']=checks-before
o=load('ani1_contraction.html',{p:3,k:0,info:'',play:''})
before=checks;for(let p of [2,3,5])for(let k=0;k<=8;k++){o.set('p',p);o.set('k',k);o.draw();assert(o.elems.info.textContent.includes('xₖ = '+p**k));assert(o.elems.info.textContent.includes(p+'^(-'+k+')'));checks++}
o.elems.play.onclick();for(let i=1;i<=8;i++){assert(o.ctx.timer);o.ctx.timer();assert.equal(Number(o.elems.k.value),i);checks++}assert.equal(o.ctx.timer,null)
results['ani1_contraction.html']=checks-before
o=load('ani1_locally_constant.html',{m:2,info:''})
before=checks;for(let m=0;m<=4;m++){o.set('m',m);let [_,fig,layout]=o.draw();assert.equal(layout.shapes.length,2**m);assert.equal(new Set(fig[0].y).size,16);assert.equal(new Set(fig[1].y).size,2**m);for(let n=0;n<16;n++){assert.equal(fig[1].y[n],fig[0].y[n]%2**m);checks++}}results['ani1_locally_constant.html']=checks-before
o=load('ani1_power_radius.html',{a:1,b:2,info:''})
before=checks;for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++){o.set('a',a);o.set('b',b);let [_,fig]=o.draw();assert(fig[0].y.every((v,i)=>v===-(a+b)*i));let s=o.elems.info.textContent;assert(s.includes('R='+2**a));assert(s.includes(a+b>0?'szereg zbieżny':a+b===0?'na brzegu — rozbieżny':'poza promieniem — rozbieżny'));checks++}results['ani1_power_radius.html']=checks-before
o=load('ani1_pointwise_vs_uniform.html',{p:2,n:1,index:'',info:''})
before=checks;for(let p of [2,3])for(let n=1;n<=3;n++){
 o.set('p',p);o.set('n',n);o.elems.n.oninput();
 const [_,fig]=o.calls.at(-1),t=fig[0],x=t.customdata[0],z=t.z,m=p**n;
 assert.equal(new Set(x).size,p**4);
 assert.equal(z[0].reduce((a,b)=>a+b),p**(4-n));
 assert.equal(z[2].reduce((a,b)=>a+b),p**(3-n));
 for(let k=0;k<x.length;k++){
  const a=x[k];
  assert.equal(z[0][k],+(a%m===0));assert.equal(z[1][k],+(a===0));
  assert.equal(z[2][k],+(a%(p*m)===m));assert.equal(z[3][k],0);
  checks++;
 }
 const witness=x.indexOf(m);assert.equal(z[0][witness]-z[1][witness],1);
 assert.equal(z[2][witness]-z[3][witness],1);
 assert.equal(o.elems.index.textContent,String(n));
}
results['ani1_pointwise_vs_uniform.html']=checks-before
o=load('ani1_c0_truncation.html',{p:2,n:2,index:'',info:''})
before=checks;for(let p of [2,3,5])for(let n=0;n<=6;n++){
 o.set('p',p);o.set('n',n);o.elems.n.oninput();
 const [_,fig,layout]=o.calls.at(-1),y=fig[0].customdata.map(a=>a[1]),z=fig[1].customdata.map(a=>a[1]);
 for(let m=0;m<9;m++){
  assert.equal(y[m],p**(-m));assert.equal(z[m],m<=n?y[m]:0);assert.equal(fig[0].y[m],-m);assert.equal(fig[1].y[m],m<=n?-m:-9);checks++;
 }
 assert.equal(Math.max(...y.map((v,i)=>v-z[i])),p**(-n-1));
 assert.equal(fig[2].x[0],n+1);assert.equal(fig[2].y[0],-n-1);assert.equal(fig[2].customdata[0],p**(-n-1));
 assert.equal(layout.shapes[0].x1,n+.5);
 assert(o.elems.info.textContent.includes('1/'+p**(n+1)+'.'));
}
results['ani1_c0_truncation.html']=checks-before
o=load('ani1_anisotropic_ball.html',{p:3,s:1,index:'',info:''})
before=checks;for(let p of [2,3,5])for(let s of [0,1,2]){
 o.set('p',p);o.set('s',s);const [_,fig]=o.draw(),q=p*p,div=p**s,z=fig[0].z;
 assert.equal(z.length,q);let image=new Set(Array.from({length:q},(_,a)=>a*div%q));
 for(let b=0;b<q;b++)for(let a=0;a<q;a++){assert.equal(z[b][a],+image.has(a));checks++}
 assert.equal(z.flat().reduce((a,b)=>a+b),p**(4-s));
 assert.equal(z[1][0],1);assert.equal(z[0][1],+(s===0));
}
results['ani1_anisotropic_ball.html']=checks-before
o=load('ani1_amice_coefficients.html',{h:0,n:32,hvalue:'',info:''})
before=checks;for(let h of [0,1,2])for(let N of [16,32,64,128]){
 o.set('h',h);o.set('n',N);const [_,fig]=o.draw();
 for(let n=0;n<=N;n++){
  let q=Math.floor(n/2**h),fac=0;for(let k=1;k<=q;k++){let j=k;while(j%2===0){fac++;j/=2}}
  assert.equal(fig[0].y[n],n===0?0:n-1);
  assert.equal(fig[1].y[n],(n===0?0:n-1)-fac);checks++;
 }
 for(let k=1;k<=N;k*=2)assert.equal(fig[2].y[fig[2].x.indexOf(k)],fig[1].y[k]);
 if(h===0)assert(fig[2].y.every(v=>v===0));
}
results['ani1_amice_coefficients.html']=checks-before
o=load('ani1_entire_newton.html',{p:3,u:10,uvalue:'',info:''})
before=checks;for(let p of [2,3,5])for(let u2=-4;u2<=17;u2++){
 o.set('p',p);o.set('u',u2);const [_,fig,layout]=o.draw();
 const inf=Array.from({length:100},(_,n)=>2*n*n-u2*n),min=Math.min(...inf),indices=inf.flatMap((v,n)=>v===min?[n]:[]);
 assert.deepEqual(Array.from(fig[1].x),indices);assert.equal(layout.shapes[0].y0,min/2);
 assert.equal(indices.length,(u2>=2&&u2%4===2)?2:1);
 assert(o.elems.info.textContent.includes('na sferze: '+(indices.at(-1)-indices[0])+' zer'));
 for(let n=0;n<9;n++){assert.equal(fig[0].y[n],inf[n]/2);checks++}
}
results['ani1_entire_newton.html']=checks-before
console.log(JSON.stringify({total:checks,perFile:results,method:'Node VM with mocked DOM/Plotly, exact figure data and input events, not browser render'}))
const registry=fs.readFileSync(path.resolve(base,'../preview.js'),'utf8');
for(const [chapter,filename,anchor] of [
 ['ANI1-10','ani1_anisotropic_ball.html','ani1:ex:anisotropic-inverse'],
 ['ANI1-14','ani1_entire_newton.html','ani1:ex:power-newton-entire'],
 ['ANI1-12','ani1_amice_coefficients.html','ani1:ex:amice-even-indicator'],
 ['ANI1-07','ani1_derivative_counterexamples.html','ani1:ex:strict-zero-derivative-injective'],
 ['ANI1-05','ani1_c0_truncation.html','ani1:ex:c0-noncompact-support'],
 ['ANI1-03','ani1_pointwise_vs_uniform.html','ani1:ex:pointwise-discontinuous'],
 ['ANI1-02','ani1_contraction.html','ani1:thm:ultrametric-contraction'],
 ['ANI1-02','ani1_locally_constant.html','ani1:cor:locally-constant-approx'],
 ['TCN-31','tcn_hahn_levi_civita.html','tcn:def:levi-civita']
]){
 const line=registry.split('\n').find(l=>l.includes('"'+chapter+'": {'));
 assert(line&&line.includes('"'+filename+'":"'+anchor+'"'),chapter+': '+filename);
}

// ANI2: check all Haar partition levels and Fourier ball parameters.
let a2=load('ani2_haar_partition.html',{m:2,info:''});
for(let m=0;m<=4;m++){
 a2.set('m',m);const [_,fig]=a2.draw(),markers=fig[1];
 assert.equal(markers.x.length,2**(m+1)-1);
 const labels=markers.text.filter((_,i)=>markers.y[i]===-m);
 assert.equal(new Set(labels).size,2**m);
 for(const label of labels)assert(label.endsWith('μ='+2**(-m)));
 assert.equal(a2.elems.info.textContent,2**m+' kul; miara każdej: '+2**(-m)+'; suma miar: 1');
}
a2=load('ani2_fourier_ball.html',{m:2,info:''});
for(let m=-2;m<=3;m++){
 a2.set('m',m);const [_,fig,layout]=a2.draw();
 assert.equal(fig[0].text[1],'B⊥');
 const r=(layout.shapes[0].x1-layout.shapes[0].x0)/2,s=(layout.shapes[1].x1-layout.shapes[1].x0)/2;
 assert(Math.abs(r*s-.55**2)<1e-12);
 assert(a2.elems.info.textContent.includes('transformata = '+2**(-m)+' · χ(B⊥)'));
}
console.log('ANI2 Haar partition and Fourier ball: all 11 parameter settings PASS');
