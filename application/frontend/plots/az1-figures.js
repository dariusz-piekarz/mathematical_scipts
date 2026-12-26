"use strict";
(() => {
const c=(x,y=0)=>[x,y], add=(a,b)=>c(a[0]+b[0],a[1]+b[1]), sub=(a,b)=>add(a,scale(b,-1)), scale=(a,k)=>c(a[0]*k,a[1]*k), mul=(a,b)=>c(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]), abs=a=>Math.hypot(...a), div=(a,b)=>scale(mul(a,c(b[0],-b[1])),1/abs(b)**2), exp=a=>scale(c(Math.cos(a[1]),Math.sin(a[1])),Math.exp(a[0])), log=a=>c(Math.log(abs(a)),Math.atan2(a[1],a[0])), pow=(a,b)=>exp(mul(log(a),b)), sin=a=>c(Math.sin(a[0])*Math.cosh(a[1]),Math.cos(a[0])*Math.sinh(a[1]));
const p=[676.5203681218851,-1259.1392167224028,771.3234287776531,-176.6150291621406,12.507343278686905,-.13857109526572012,9.984369578019572e-6,1.5056327351493116e-7];
function gamma(z){if(z[1]===0&&z[0]<=0&&Number.isInteger(z[0]))return c(NaN,NaN);if(z[0]<.5)return div(c(Math.PI),mul(sin(scale(z,Math.PI)),gamma(sub(c(1),z))));z=sub(z,c(1));let x=c(.9999999999998099);p.forEach((v,i)=>x=add(x,div(c(v),add(z,c(i+1)))));let t=add(z,c(7.5));return scale(mul(mul(pow(t,add(z,c(.5))),exp(scale(t,-1))),x),Math.sqrt(2*Math.PI));}
function hurwitz(s,a=1){let N=32,v=c(0);for(let n=0;n<N;n++)v=add(v,exp(scale(s,-Math.log(n+a))));let t=N+a,q=exp(scale(s,-Math.log(t)));v=add(v,add(div(scale(q,t),sub(s,c(1))),scale(q,.5)));let r=s;[1/12,-1/720,1/30240,-1/1209600,1/47900160,-691/1307674368000].forEach((b,k)=>{if(k)r=mul(mul(r,add(s,c(2*k-1))),add(s,c(2*k)));v=add(v,scale(mul(r,q),b*t**(-2*k-1)));});return v;}
function zeta(s){return hurwitz(s);}
function psi(z,m){if(z[1]===0&&z[0]<=0&&Number.isInteger(z[0]))return c(NaN,NaN);let v=c(0),f=1;for(let k=1;k<=m;k++)f*=k;while(z[0]<8){v=add(v,scale(pow(z,c(-m-1)),(-1)**(m+1)*f));z=add(z,c(1));}if(m)return add(v,scale(hurwitzComplex(m+1,z),(-1)**(m+1)*f));let w=div(c(1),z),w2=mul(w,w);return add(v,sub(sub(log(z),scale(w,.5)),mul(w2,add(c(1/12),mul(w2,add(c(-1/120),scale(w2,1/252)))))));}
function hurwitzComplex(s,z){let v=c(0);for(let n=0;n<32;n++)v=add(v,pow(add(z,c(n)),c(-s)));let t=add(z,c(32));return add(v,add(scale(pow(t,c(1-s)),1/(s-1)),add(scale(pow(t,c(-s)),.5),scale(pow(t,c(-s-1)),s/12))));}
const entries=[
["Γ(z)",z=>gamma(z)],["B(z,a)",(z,a)=>{if(Number.isInteger(a)&&a>0){let v=c(1);for(let k=0;k<a;k++)v=div(scale(v,k||1),add(z,c(k)));return v;}return div(mul(gamma(z),gamma(c(a))),gamma(add(z,c(a))));}],["ψ(z)",z=>psi(z,0)],["ψ⁽ᵐ⁾(z)",(z,a)=>psi(z,Math.max(1,Math.round(a)))],["ζ(z)",z=>zeta(z)],["ζ(z,a)",(z,a)=>hurwitz(z,a)],["η(z)",z=>abs(sub(z,c(1)))===0?c(Math.LN2):mul(sub(c(1),pow(c(2),sub(c(1),z))),zeta(z))]
];

function theta(z,a,j){let v=c(0);for(let n=-24;n<=24;n++){let t=n+(j<=2?.5:0),w=exp(add(mul(c(0,2*t),z),c(-Math.PI*a*t*t)));if(j===1||j===4)w=scale(w,(-1)**n);v=add(v,w);}return j===1?mul(c(0,-1),v):v;}
function wp(z,a){z=c(z[0]-Math.round(z[0]),z[1]-a*Math.round(z[1]/a));const cs=w=>{let u=sin(scale(w,Math.PI));return div(c(Math.PI**2),mul(u,u));};let v=sub(cs(z),c(Math.PI**2/3));for(let n=1;n<=12;n++)for(let k of [-n,n])v=add(v,sub(cs(add(z,c(0,k*a))),cs(c(0,k*a))));return v;}
// Invert w exp(w) on the principal domain from AZ1-50. The monotone
// coordinate along each ray selects the branch, not just a small residual.
function lambertPrincipal(z){
  const [x,y]=z;
  if(y===0){
    if(x<=-1/Math.E)return c(NaN,NaN);
    if(x===0)return c(0);
    let lo=x<0?-1:0,hi=x<0?0:Math.log1p(x);
    for(let i=0;i<80;i++){
      const w=(lo+hi)/2;
      if(w===lo||w===hi)break;
      if(w*Math.exp(w)<x)lo=w;
      else hi=w;
    }
    return c((lo+hi)/2);
  }
  const r=abs(z),lr=Math.log(r),theta=Math.atan2(Math.abs(y),x);
  const sx=Math.abs(y)/r,cx=x/r;
  // beta=theta-v. Form sin(beta) and cos(beta) by angle subtraction
  // to avoid losing the distance to the negative real ray in theta.
  const at=v=>{
    const sv=Math.sin(v),cv=Math.cos(v);
    const sb=sx*cv-cx*sv,cb=cx*cv+sx*sv;
    if(sb<=0)return [Infinity,Infinity];
    const u=v*cb/sb;
    return [u,Math.log(v)-Math.log(sb)+u];
  };
  let lo=0,hi=theta;
  for(let i=0;i<96;i++){
    const v=(lo+hi)/2;
    if(v===lo||v===hi)break;
    if(at(v)[1]<lr)lo=v;
    else hi=v;
  }
  const v=(lo+hi)/2,u=at(v)[0];
  return c(u,y<0?-v:v);
}
function lambert(z,k){
  if(k===0)return lambertPrincipal(z);
  if(abs(z)===0)return c(NaN,NaN);
  let w=add(log(z),c(0,2*Math.PI*k));
  w=sub(w,log(w));
  for(let i=0;i<60;i++){
    const e=exp(w),d=div(sub(mul(w,e),z),mul(e,add(w,c(1))));
    w=sub(w,d);
    if(abs(d)<1e-12*(1+abs(w)))return w;
  }
  return c(NaN,NaN);
}
function airy(z,b){let u=b?1/(3**(1/6)*gamma(c(2/3))[0]):1/(3**(2/3)*gamma(c(2/3))[0]),v=b?3**(1/6)/gamma(c(1/3))[0]:-1/(3**(1/3)*gamma(c(1/3))[0]);let coeff=[u,v,0],sum=c(u),p=c(1);for(let n=1;n<100;n++){if(n>=3)coeff[n]=coeff[n-3]/(n*(n-1));p=mul(p,z);sum=add(sum,scale(p,coeff[n]));}return sum;}
function bessel(z,a){let t=c(1);for(let k=1;k<=a;k++)t=scale(mul(t,z),.5/k);let v=t;for(let n=1;n<80;n++){t=scale(mul(t,mul(z,z)),-1/(4*n*(n+a)));v=add(v,t);}return v;}
function polylog(z,a){if(abs(z)>=1)return c(NaN,NaN);let p=c(1),v=c(0);for(let n=1;n<=300;n++){p=mul(p,z);v=add(v,scale(p,n**(-a)));}return v;}
entries.push(...[1,2,3,4].map(j=>["θ"+j+"(z | ia)",(z,a)=>theta(z,a,j)]),["℘(z; 1, ia)",wp],["W₀(z)",z=>lambert(z,0)],["W₋₁(z)",z=>lambert(z,-1)],["Ai(z)",z=>airy(z,false)],["Bi(z)",z=>airy(z,true)],["Jₐ(z)",bessel],["Liₐ(z), |z|<1",polylog]);


function jacobi(z,a,j){let t=c(0),q=theta(t,a,3),b=theta(t,a,2),d=theta(t,a,4),w=div(z,mul(q,q)),den=theta(w,a,4);if(j===0)return mul(div(q,b),div(theta(w,a,1),den));if(j===1)return mul(div(d,b),div(theta(w,a,2),den));return mul(div(d,q),div(theta(w,a,3),den));}
function gaussHyper(z,a){
  const r=abs(z);
  if(r>=1)return c(NaN,NaN);
  // For the positive integer orders in the selector, integrate
  // (1-t*z)^(-a) over 0<=t<=1. For a>1 use the finite geometric
  // sum in b=1/(1-z), avoiding cancellation and division by z.
  if(a>1){
    const b=div(c(1),sub(c(1),z));
    let term=b,sum=b;
    for(let k=2;k<a;k++){
      term=mul(term,b);
      sum=add(sum,term);
    }
    return scale(sum,1/(a-1));
  }
  if(r>.25)return div(scale(log(sub(c(1),z)),-1),z);
  // a=1: -Log(1-z)/z with a removable singularity at zero.
  // At r<=1/4 the degree-27 series tail is below double precision.
  let term=c(1),sum=term;
  for(let k=1;k<=27;k++){
    term=mul(term,z);
    sum=add(sum,scale(term,1/(k+1)));
  }
  return sum;
}
function kummerHyper(z,a){let t=c(1),v=t;for(let n=1;n<=200;n++){t=scale(mul(t,z),(a+n-1)/(n*(n+1)));v=add(v,t);if(abs(t)<1e-14*Math.max(1,abs(v)))break;}return v;}
function xi(z){if(z[0]<.5)z=sub(c(1),z);if(abs(sub(z,c(1)))===0)return c(.5);return scale(mul(mul(mul(z,sub(z,c(1))),pow(c(Math.PI),scale(z,-.5))),mul(gamma(scale(z,.5)),zeta(z))),.5);}
entries.push(["1/Γ(z)",z=>z[1]===0&&z[0]<=0&&Number.isInteger(z[0])?c(0):div(c(1),gamma(z))],["ξ(z)",xi],["sn(z | ia)",(z,a)=>jacobi(z,a,0)],["cn(z | ia)",(z,a)=>jacobi(z,a,1)],["dn(z | ia)",(z,a)=>jacobi(z,a,2)],["₂F₁(a,1;2;z), |z|<1",gaussHyper],["₁F₁(a;2;z)",kummerHyper]);

function rgb(w){let r=abs(w);if(!Number.isFinite(r))return [150,150,150,255];let h=(Math.atan2(w[1],w[0])/(2*Math.PI)+1)%1, l=r/(1+r), sat=1-Math.abs(2*l-1), k=n=>(n+h*12)%12, f=n=>255*(l-sat*Math.max(-1,Math.min(k(n)-3,9-k(n),1))/2);return [Math.round(f(0)),Math.round(f(8)),Math.round(f(4)),255];}
const unavailable=()=>c(NaN,NaN);
const zero=z=>z[0]===0&&z[1]===0;
const negReal=z=>z[1]===0&&z[0]<=0;
const outerReal=z=>z[1]===0&&Math.abs(z[0])>=1;
const outerImag=z=>z[0]===0&&Math.abs(z[1])>=1;
const plus=z=>add(c(1),z), minus=z=>sub(c(1),z);
const sq=z=>mul(z,z);
const sqrt=z=>zero(z)?c(0):pow(z,c(.5));
const cos=z=>c(Math.cos(z[0])*Math.cosh(z[1]),-Math.sin(z[0])*Math.sinh(z[1]));
const sinh=z=>c(Math.sinh(z[0])*Math.cos(z[1]),Math.cosh(z[0])*Math.sin(z[1]));
const cosh=z=>c(Math.cosh(z[0])*Math.cos(z[1]),Math.sinh(z[0])*Math.sin(z[1]));
const ratio=(f,g)=>z=>abs(g(z))<1e-12?unavailable():div(f(z),g(z));
const asin=z=>mul(c(0,-1),log(add(mul(c(0,1),z),sqrt(minus(sq(z))))));
const logRatio=z=>scale(sub(log(plus(z)),log(minus(z))),.5);
const elementary=[
  ["exp(z)",exp],
  ["sin(z)",sin],["cos(z)",cos],["tan(z)",ratio(sin,cos)],["cot(z)",ratio(cos,sin)],
  ["sinh(z)",sinh],["cosh(z)",cosh],["tanh(z)",ratio(sinh,cosh)],["coth(z)",ratio(cosh,sinh)],
  ["Log(z)",log,negReal],
  ["z²",sq],["√z, gałąź główna",sqrt,negReal],["1/z",z=>zero(z)?unavailable():div(c(1),z)],
  ["arcsin(z)",asin,outerReal],["artanh(z)",logRatio,outerReal],
  ["arsinh(z)",z=>log(add(z,sqrt(plus(sq(z))))),outerImag],
  ["arctan(z)",z=>mul(c(0,-1),logRatio(mul(c(0,1),z))),outerImag],
  ["arcosh(z), gałąź główna",z=>log(add(z,mul(sqrt(sub(z,c(1))),sqrt(plus(z))))),z=>z[1]===0&&z[0]<=1],
];
const parameterLabels={
  1:"Parametr beta a",3:"Rząd pochodnej m",5:"Parametr Hurwitza a",
  7:"Parametr a kraty (τ = ia)",8:"Parametr a kraty (τ = ia)",
  9:"Parametr a kraty (τ = ia)",10:"Parametr a kraty (τ = ia)",
  11:"Parametr a kraty (okres ia)",16:"Rząd funkcji Bessela",17:"Rząd polilogarytmu",
  20:"Parametr a kraty (τ = ia)",21:"Parametr a kraty (τ = ia)",22:"Parametr a kraty (τ = ia)",
  23:"Parametr funkcji hipergeometrycznej a",24:"Parametr funkcji hipergeometrycznej a"
};
const specialWindows={
  4:[-5,6,-18,18],6:[-5,6,-18,18],19:[-5,6,-18,18],
  7:[-Math.PI,Math.PI,-3,3],8:[-Math.PI,Math.PI,-3,3],
  9:[-Math.PI,Math.PI,-3,3],10:[-Math.PI,Math.PI,-3,3],
  11:[-2,2,-2,2],17:[-1,1,-1,1],23:[-1,1,-1,1]
};
const specialCuts={12:z=>z[1]===0&&z[0]<=-1/Math.E,13:z=>z[1]===0&&z[0]<=0};
const picks=(label,items,value)=>({label,options:items.map(([value,label])=>({value,label})),value});
const indexList=(start,end)=>Array.from({length:end-start},(_,i)=>start+i);
function quantile(values,fraction){
  if(!values.length)return 1;
  const sorted=values.slice().sort((a,b)=>a-b);
  return sorted[Math.floor((sorted.length-1)*fraction)]||1;
}
function sample(fn,mask,a,bounds){
  const n=151,[x0,x1,y0,y1]=bounds,dx=(x1-x0)/(n-1),dy=(y1-y0)/(n-1);
  const coord=(low,step,i)=>{const v=low+step*i;return Math.abs(v)<1e-13?0:v;};
  const x=indexList(0,n).map(i=>coord(x0,dx,i)),y=indexList(0,n).map(i=>coord(y0,dy,i));
  const values=y.map(yy=>x.map(xx=>{
    const z=c(xx,yy);
    if(mask?.(z,a))return null;
    const w=fn(z,a);
    return Number.isFinite(abs(w))?w:null;
  }));
  return {x,y,dx,dy,values};
}
function figure(indices,{elementaryGroup=false,view=0}={}){
  const source=elementaryGroup?elementary:entries;
  const controls=[picks("Widok",[[0,"Kolorowanie dziedziny"],[1,"Moduł |f(z)| (3D)"]],view)];
  const multi=indices.length>1;
  if(multi)controls.push(picks("Funkcja",indices.map(i=>[i,source[i][0]]),indices[0]));
  const paramIndices=elementaryGroup?[]:indices.filter(i=>Object.hasOwn(parameterLabels,i));
  if(paramIndices.length){
    const generic=multi?"Parametr wybranej funkcji":parameterLabels[indices[0]];
    const choices=(indices.length===1&&indices[0]===16)?indexList(0,6):indexList(1,6);
    controls.push({...picks(generic,choices.map(a=>[a,String(a)]),2),
      enabledWhen:values=>!multi||paramIndices.includes(values[1])});
  }
  let cache;
  const compute=values=>{
    const mode=values[0],i=multi?values[1]:indices[0];
    const a=paramIndices.includes(i)?values.at(-1):2;
    const [label,fn,elementaryCut]=source[i],cut=elementaryGroup?elementaryCut:specialCuts[i];
    const defaultWindow=elementaryGroup?[-3,3,-3,3]:[-5,5,-5,5];
    const bounds=elementaryGroup?defaultWindow:specialWindows[i]??defaultWindow;
    if(!cache||cache.i!==i||cache.a!==a)cache={i,a,...sample(fn,cut,a,bounds)};
    const {x,y,dx,dy,values:grid}=cache;
    const parameter=paramIndices.includes(i)?(" · "+(i===3?"m":"a")+" = "+a):"";
    const title=(mode,note="")=>label.replaceAll("<","&lt;")+"<br><sup>"+mode+parameter+
      (elementaryGroup?"":"<br>Aproksymacja numeryczna")+(note?"<br>"+note:"")+"</sup>";
    if(mode===1){
      const mods=grid.map(row=>row.map(w=>w===null?null:abs(w)));
      const p=quantile(mods.flat().filter(Number.isFinite),.98);
      const maximum=Math.max(...mods.flat().filter(Number.isFinite),0);
      // Do not flatten poles or force a logarithmic height. Omit only extreme tails.
      const limit=maximum>5*p?5*p:Infinity;
      const z=mods.map(row=>row.map(r=>r!==null&&r<=limit?r:null));
      const note=Number.isFinite(limit)?"Pominięto |f| &gt; "+limit.toPrecision(3):"";
      return {data:[{type:"surface",x,y,z,connectgaps:false,colorscale:"Viridis",
        colorbar:{title:{text:"|f(z)|"},len:.72},hovertemplate:"Re z=%{x:.4g}<br>Im z=%{y:.4g}<br>|f(z)|=%{z:.5g}<extra></extra>"}],
        title:title("Moduł |f(z)|",note),layoutPatch:{
          xaxis:{visible:false},yaxis:{visible:false},scene:{
            xaxis:{title:"Re z"},yaxis:{title:"Im z"},zaxis:{title:"|f(z)|",rangemode:"tozero"},
            aspectmode:"manual",aspectratio:{x:1,y:(bounds[3]-bounds[2])/(bounds[1]-bounds[0]),z:.75},uirevision:"az1-modulus"
          }}};
    }
    const rgba=grid.slice().reverse().map(row=>row.map(w=>rgb(w??unavailable())));
    const customdata=grid.slice().reverse().map(row=>row.map(w=>w?.map(t=>t.toPrecision(5)).join(", ")??"nieokreślona / poza zakresem"));
    return {data:[{type:"image",z:rgba,colormodel:"rgba256",x0:x[0],y0:y.at(-1),dx,dy:-dy,customdata,
      hovertemplate:"Re z=%{x}<br>Im z=%{y}<br>f=(%{customdata})<extra></extra>"}],
      title:title("Kolorowanie dziedziny"),layoutPatch:{
        xaxis:{title:"Re z",visible:true,autorange:true},yaxis:{title:"Im z",visible:true,autorange:true,scaleanchor:"x"}}};
  };
  return {layout:{title:{y:.99,yref:"container",yanchor:"top",pad:{t:6}},margin:{l:50,r:24,b:45,t:89}},controls,compute};
}
Object.assign(globalThis.atlasAZ1Figures??={},{
  "az1_03_exp_modulus.html":()=>figure([0],{elementaryGroup:true,view:1}),
  "az1_03_trig_modulus.html":()=>figure(indexList(1,9),{elementaryGroup:true,view:1}),
  "az1_03_log_modulus.html":()=>figure([9],{elementaryGroup:true,view:1}),
  "az1_03_power_modulus.html":()=>figure([10,11,12],{elementaryGroup:true,view:1}),
  "az1_03_inverse_modulus.html":()=>figure(indexList(13,17),{elementaryGroup:true,view:1}),
  "az1_03_arcosh_modulus.html":()=>figure([17],{elementaryGroup:true,view:1}),
});
Object.assign(globalThis.atlasAZ1Figures,{"az1_47_domain.html":()=>figure([0,1,2,3,18]),"az1_48_domain.html":()=>figure([4,5,6,19]),"az1_49_domain.html":()=>figure([7,8,9,10,11,20,21,22]),"az1_50_domain.html":()=>figure([12,13,14,15,16,17,23,24])});
Object.assign(globalThis.atlasAZ1Figures,{"az1_47_gamma.html":()=>figure([0]),"az1_47_beta.html":()=>figure([1]),"az1_47_reciprocal_gamma.html":()=>figure([18]),"az1_47_digamma.html":()=>figure([2]),"az1_47_polygamma.html":()=>figure([3])});
Object.assign(globalThis.atlasAZ1Figures,{"az1_48_zeta.html":()=>figure([4]),"az1_48_hurwitz.html":()=>figure([5]),"az1_48_eta.html":()=>figure([6]),"az1_48_xi.html":()=>figure([19])});
Object.assign(globalThis.atlasAZ1Figures,{"az1_49_theta1.html":()=>figure([7]),"az1_49_theta2.html":()=>figure([8]),"az1_49_theta3.html":()=>figure([9]),"az1_49_theta4.html":()=>figure([10]),"az1_49_wp.html":()=>figure([11]),"az1_49_sn.html":()=>figure([20]),"az1_49_cn.html":()=>figure([21]),"az1_49_dn.html":()=>figure([22])});
Object.assign(globalThis.atlasAZ1Figures,{"az1_50_lambert0.html":()=>figure([12]),"az1_50_lambertm1.html":()=>figure([13]),"az1_50_airy_ai.html":()=>figure([14]),"az1_50_airy_bi.html":()=>figure([15]),"az1_50_bessel.html":()=>figure([16]),"az1_50_polylog.html":()=>figure([17]),"az1_50_gauss.html":()=>figure([23]),"az1_50_kummer.html":()=>figure([24])});
})();
