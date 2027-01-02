const fs=require('fs'),vm=require('vm'),path=require('path');
const root=process.argv[2]||path.resolve(__dirname,'../../application/frontend/plots');
let out={};
function ctxFor(name){
 const html=fs.readFileSync(path.join(root,name),'utf8'), elems={plot:{dataset:{},style:{},clientWidth:1024},info:{}};
 const defaults={};
 for(const m of html.matchAll(/<input id="([^"]+)"[^>]*min="([^"]+)" max="([^"]+)" step="([^"]+)" value="([^"]+)"/g)){
  let [_,id,min,max,step,value]=m;elems[id]={id,value,min,max,step,tagName:'INPUT',addEventListener(e,cb){this.cb=cb}};elems[id+'v']={};defaults[id]=value;
 }
 if(html.includes('<select id="n">')){elems.n={id:'n',value:'32',options:[{text:'8'},{text:'32'},{text:'128'}],selectedIndex:1,tagName:'SELECT',addEventListener(e,cb){this.cb=cb}};elems.nv={};defaults.n='32'}
 const inputs=Object.keys(defaults).map(id=>elems[id]);
 let data=[];
 const ctx=vm.createContext({document:{querySelector:sel=>elems[sel.slice(1)],getElementById:id=>elems[id],querySelectorAll:()=>inputs},Plotly:{react:(p,t,l)=>{data=t}}});
 const script=[...html.matchAll(/<script>([\s\S]*?)<\/script>/g)][0][1];vm.runInContext(script,ctx);
 function check(){if(!data.length||!elems.info.textContent)throw Error('missing data '+name);for(const t of data){if(t.x.length!==t.y.length||t.x.length<2||t.x.some(v=>!Number.isFinite(v))||t.y.some(v=>!Number.isFinite(v)))throw Error('bad data '+name)}}
 check();let configs=1;
 function iterate(j){if(j===inputs.length){inputs[0].cb();check();configs++;return}
 const e=inputs[j],old=e.value,values=e.tagName==='SELECT'?['8','32','128']:Array.from({length:Math.round((e.max-e.min)/e.step)+1},(_,i)=>String(+e.min+i*+e.step));
 for(const v of values){e.value=v;if(e.tagName==='SELECT')e.selectedIndex=values.indexOf(v);iterate(j+1)}
 e.value=old;
 }
 iterate(0);inputs[0].cb();check();elems.plot.clientWidth=390;inputs[0].cb();check();configs++;
 if(inputs.some(e=>!e.cb))throw Error('missing callback');return {ctx,configs};
}
for(const name of fs.readdirSync(root).filter(x=>/^ru_.*\.html$/.test(x))){
 const {ctx,configs}=ctxFor(name);const evalx=expr=>vm.runInContext(expr,ctx);let r={configs};
 if(name.includes('kernel')||name.includes('caputo')||name.includes('subdiffusion'))r.gamma=evalx('lin(.05,2,39).map(gamma)');
 if(name.includes('gl_weights'))r.weights=evalx('[.05,.25,.5,.75,.95].map(a=>weights(a,80).b)');
 if(name.includes('oscillator'))r.ml=evalx('[1.05,1.3,1.5,1.8,2].map(a=>[0,.1,1,2.25*2**a,2.25*4**a].map(z=>ml(a,z)))');
 if(name.includes('mittag'))r.ml=evalx('[.5,.55,.75,1,1.25,1.75,2].map(a=>[0,.5,1,2,3].map(z=>ml(a,z)))');
 if(name.includes('laplacian'))r.gauss=evalx('[.1,.15,.25,.5,.75,1].map(s=>lin(-4,4,30).map(x=>gaussLap(s,x)))');
 if(name.includes('convergence'))r.gl=evalx('[.1,.25,.5,.75,.95].map(a=>[8,32,128].map(n=>gl(a,n)))');
 out[name]=r;
}
console.log(JSON.stringify(out));
