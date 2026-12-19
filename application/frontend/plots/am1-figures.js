/* AM I figure factory. No manuscript code is executed. */
(function(root){
  "use strict";
  root.atlasAM1Figures=Object.freeze({"am1_19_complex_exp.html":function complexExp(){
  const tau=2*Math.PI;
  const circle=r=>{
    const angles=Array.from({length:121},(_,i)=>tau*i/120);
    const x=angles.map(t=>r*Math.cos(t)),y=angles.map(t=>r*Math.sin(t));
    x[x.length-1]=x[0];y[y.length-1]=y[0];
    return {x,y};
  };
  const clean=x=>Math.abs(x)<1e-14?0:x;
  const unit=circle(1);
  const unitTrace={type:"scatter",mode:"lines",...unit,name:"Okrąg jednostkowy",line:{color:"#64748b",dash:"dot",width:2},hoverinfo:"skip"};
  const compute=([u,q])=>{
    const t=Math.PI*q,r=Math.exp(u),a=clean(Math.cos(t)),b=clean(Math.sin(t)),x=r*a,y=r*b;
    return {
      data:[
        unitTrace,
        {type:"scatter",mode:"lines",...circle(r),name:"Okrąg |w| = eᵘ",line:{color:"#d97706",dash:"dash",width:2},hoverinfo:"skip"},
        {type:"scatter",mode:"lines",x:[0,Math.max(1,r)*a],y:[0,Math.max(1,r)*b],name:"Promień o argumencie t",line:{color:"#94a3b8",width:2},hoverinfo:"skip"},
        {type:"scatter",mode:"markers",x:[a],y:[b],name:"eⁱᵗ",marker:{size:15,symbol:"circle-open",color:"#2563eb",line:{width:3}},hovertemplate:"Re = %{x:.4f}<br>Im = %{y:.4f}<extra>eⁱᵗ</extra>"},
        {type:"scatter",mode:"markers",x:[x],y:[y],name:"w = exp(u + it)",marker:{size:9,color:"#d97706"},hovertemplate:"Re = %{x:.4f}<br>Im = %{y:.4f}<extra>exp(u + it)</extra>"}
      ],
      title:`u = ${u.toFixed(2)}, t = ${q.toFixed(2)}π | |w| = ${r.toFixed(3)} | w = ${x.toFixed(3)} ${y<0?"−":"+"} ${Math.abs(y).toFixed(3)}i`
    };
  };
  const controls=[{label:"Część rzeczywista u",min:-1,max:1,step:.05,value:.5,format:v=>v.toFixed(2)},{label:"Argument t",min:-1,max:1,step:.05,value:.25,format:v=>v.toFixed(2)+"π"}];
  const initial=compute(controls.map(c=>c.value));
  return {data:initial.data,layout:{title:{text:initial.title,font:{size:14}},autosize:true,margin:{l:50,r:24,t:48,b:70},xaxis:{title:"Re w",range:[-3,3],zeroline:true,constrain:"domain"},yaxis:{title:"Im w",range:[-3,3],zeroline:true,scaleanchor:"x",scaleratio:1,constrain:"domain"},legend:{orientation:"h",x:0,y:-.18,font:{size:11}},uirevision:"am1-complex-exp"},controls,compute};
}});
})(globalThis);
