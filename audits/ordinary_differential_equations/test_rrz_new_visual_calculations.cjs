const fs=require('fs'),vm=require('vm'),path=require('path');
const root=process.argv[2]||path.resolve(__dirname,'../../application/frontend/plots');
let out={};
function ctxFor(name){
 const html=fs.readFileSync(path.join(root,name),'utf8'), elems={plot:{dataset:{},style:{},clientWidth:1024},info:{}};
 const defaults={};
 for(const m of html.matchAll(/<input id="([^"]+)"[^>]*min="([^"]+)" max="([^"]+)" step="([^"]+)" value="([^"]+)"/g)){
  let [_,id,min,max,step,value]=m;elems[id]={id,value,min,max,step,tagName:'INPUT',addEventListener(e,cb){this.cb=cb}};elems[id+'v']={};defaults[id]=value;
 }
 for(const m of html.matchAll(/<select id="([^"]+)">([\s\S]*?)<\/select>/g)){
  let options=[...m[2].matchAll(/<option value="([^"]+)"( selected)?>([^<]+)<\/option>/g)].map(x=>({value:x[1],selected:!!x[2],text:x[3]})),i=options.findIndex(x=>x.selected);
  let id=m[1];i=i<0?0:i;elems[id]={id,value:options[i].value,options,selectedIndex:i,tagName:'SELECT',addEventListener(e,cb){this.cb=cb}};elems[id+'v']={};defaults[id]=elems[id].value;
 }
 const inputs=Object.keys(defaults).map(id=>elems[id]);let data=[];
 const ctx=vm.createContext({document:{querySelector:sel=>elems[sel.slice(1)],getElementById:id=>elems[id],querySelectorAll:()=>inputs},Plotly:{react:(p,t,l)=>{data=t}}});
 const script=[...html.matchAll(/<script>([\s\S]*?)<\/script>/g)][0][1];vm.runInContext(script,ctx);
 function check(){if(!data.length||!elems.info.textContent)throw Error('missing data '+name);for(const t of data){if(!t.x.length||!t.y.length||t.x.some(v=>!Number.isFinite(v))||t.y.some(v=>!Number.isFinite(v)))throw Error('bad data '+name);if(t.type==='surface'){if(t.z.length!==t.y.length||t.z.some(row=>row.length!==t.x.length||row.some(v=>!Number.isFinite(v))))throw Error('bad surface '+name)}else if(t.x.length!==t.y.length)throw Error('bad lengths '+name)}}
 check();let configs=1;
 function iterate(j){if(j===inputs.length){inputs[0].cb();check();configs++;return}
 const e=inputs[j],old=e.value,values=e.tagName==='SELECT'?e.options.map(x=>x.value):Array.from({length:Math.round((e.max-e.min)/e.step)+1},(_,i)=>String(+e.min+i*+e.step));
 for(const v of values){e.value=v;if(e.tagName==='SELECT')e.selectedIndex=values.indexOf(v);iterate(j+1)}e.value=old;
 }
 iterate(0);inputs[0].cb();check();elems.plot.clientWidth=390;inputs[0].cb();check();configs++;return {ctx,configs,data:()=>data};
}
for(const name of fs.readdirSync(root).filter(x=>/^rrz_(14|17|18|19|20|22|23|25|29|31|32).*\.html$/.test(x))){
 const {ctx,configs,data}=ctxFor(name);const evalx=expr=>vm.runInContext(expr,ctx);let r={configs};
 if(name.includes('resonance'))r.res=evalx('[.5,1,1.5,2].flatMap(w=>[.5,1,1.5,2].map(v=>({w,v,t:lin(0,20,20),u:lin(0,20,20).map(t=>response(w,v,t))})))');
 if(name.includes('floquet'))r.floquet=data();
 if(name.includes('green'))r.green=evalx('lin(.05,.95,18).map(r=>({r,vals:[0,r-.001,r,r+.001,1].map(t=>green(t,r))}))');
 if(name.includes('sturm'))r.sturm=evalx('[0,1,2].flatMap(b=>seq(7).map(j=>({b,j:j+1,L:2,values:lin(0,2,1000).map(t=>mode(b,j+1,2,t))})))');
 if(name.includes('bratu'))r.bratu=evalx('[-1.6,-.6,-.05,0,.05,.6].map(d=>({d,...bratu(d)}))');
 if(name.includes('imaginary'))r.spiral=evalx('[-1,0,1].flatMap(c=>[.15,.4,.85].map(r=>({c,r,...spiral(c,r)})))');
 if(name.includes('damped'))r.damped=evalx('[.1,.4,1.5].flatMap(d=>[.3,1.5,2.4].map(a=>{let r=integrate(d,a);return {d,a,t:r.t.filter((_,i)=>i%100===0),X:r.X.filter((_,i)=>i%100===0),V:r.V.filter((_,i)=>i%100===0),E:r.E}}))');
 if(name.includes('center'))r.center=evalx('[-.8,0,.8].flatMap(x=>[-.8,0,.8].map(v=>({x,v,t:lin(0,10,20),values:lin(0,10,20).map(t=>center(x,v,t))})))');
 if(name.includes('separatrix'))r.sep=evalx('[.1,1,1.9,2,2.1,3].map(E=>({E,...contour(E)}))');
 if(name.includes('adaptive'))r.adapt=evalx('[0,1].flatMap(m=>[.025,.1,.2,.4,.8].map(h=>({m,h,e:estimates(m,h)})))');
 if(name.includes('multistep'))r.multi=data();
 out[name]=r;
}
console.log(JSON.stringify(out));
