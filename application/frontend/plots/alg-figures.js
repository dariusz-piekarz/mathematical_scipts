"use strict";
globalThis.atlasALGFigures={
  "alg_13_projection.html":()=>{
    const compute=([azimuth,elevation])=>{
      const a=azimuth*Math.PI/180,e=elevation*Math.PI/180;
      const clean=v=>Math.abs(v)<1e-12?0:v;
      const x=clean(Math.cos(e)*Math.cos(a)),y=clean(Math.cos(e)*Math.sin(a)),z=clean(Math.sin(e));
      const arrow=(p,v,name,color)=>[
        {type:"scatter3d",mode:"lines",x:[p[0],p[0]+v[0]],y:[p[1],p[1]+v[1]],z:[p[2],p[2]+v[2]],line:{color,width:7},name},
        {type:"cone",x:[p[0]+v[0]],y:[p[1]+v[1]],z:[p[2]+v[2]],u:[v[0]],v:[v[1]],w:[v[2]],visible:Math.hypot(...v)>1e-12,anchor:"tip",sizemode:"absolute",sizeref:.13,colorscale:[[0,color],[1,color]],showscale:false,showlegend:false}
      ];
      return {data:[{type:"surface",x:[[-1.2,1.2],[-1.2,1.2]],y:[[-1.2,-1.2],[1.2,1.2]],z:[[0,0],[0,0]],opacity:.25,showscale:false,colorscale:[[0,"#94a3b8"],[1,"#94a3b8"]],name:"W"},...arrow([0,0,0],[x,y,z],"v","#2563eb"),...arrow([0,0,0],[x,y,0],"P_W v","#059669"),...arrow([x,y,0],[0,0,z],"v − P_W v","#d97706")],title:"‖v‖ = 1 | ‖P_W v‖ = "+Math.hypot(x,y).toFixed(3)+" | ‖v − P_W v‖ = "+Math.abs(z).toFixed(3)};
    };
    const initial=compute([35,40]),axis={range:[-1.3,1.3]};
    return {data:initial.data,layout:{title:{text:initial.title,font:{size:15}},scene:{aspectmode:"cube",xaxis:{...axis,title:"x"},yaxis:{...axis,title:"y"},zaxis:{...axis,title:"z"},uirevision:"projection"},margin:{l:0,r:0,b:0,t:55}},controls:[{label:"Azymut (°)",min:0,max:360,step:5,value:35},{label:"Elewacja (°)",min:-90,max:90,step:5,value:40}],compute};
  },
  "alg_13_gram_schmidt.html":()=>{
    const compute=([azimuth,elevation])=>{
      const a=azimuth*Math.PI/180,b=elevation*Math.PI/180;
      const clean=x=>Math.abs(x)<1e-12?0:x;
      const v=[clean(Math.cos(b)*Math.cos(a)),clean(Math.cos(b)*Math.sin(a)),clean(Math.sin(b))];
      const p=[v[0],0,0],u=[0,v[1],v[2]],n=Math.hypot(...u),e=n>1e-12?u.map(x=>x/n):[0,0,0];
      const arrow=(o,w,name,color,dash="solid")=>[
        {type:"scatter3d",mode:"lines",x:[o[0],o[0]+w[0]],y:[o[1],o[1]+w[1]],z:[o[2],o[2]+w[2]],line:{color,width:6,dash},name,visible:Math.hypot(...w)>1e-12},
        {type:"cone",x:[o[0]+w[0]],y:[o[1]+w[1]],z:[o[2]+w[2]],u:[w[0]],v:[w[1]],w:[w[2]],visible:Math.hypot(...w)>1e-12,anchor:"tip",sizemode:"absolute",sizeref:.11,colorscale:[[0,color],[1,color]],showscale:false,showlegend:false}
      ];
      const o=[0,0,0];
      return {data:[...arrow(o,[1,0,0],"u₁ = v₁","#64748b"),...arrow(o,v,"v₂","#2563eb"),...arrow(o,p,"Rzut v₂ na u₁","#d97706","dash"),...arrow(p,u,"Odejmowanie rzutu","#d97706","dash"),...arrow(o,u,"u₂","#059669"),...arrow(o,e,"e₂","#9333ea","dot")],title:n>1e-12?"⟨u₁,u₂⟩ = 0 | ‖u₂‖ = "+n.toFixed(3)+" | ‖e₂‖ = 1":"u₂ = 0 | zależność liniowa; brak normalizacji"};
    };
    const initial=compute([45,30]),axis={range:[-1.3,1.3]};
    return {data:initial.data,layout:{title:{text:initial.title,font:{size:15}},scene:{aspectmode:"cube",xaxis:{...axis,title:"x"},yaxis:{...axis,title:"y"},zaxis:{...axis,title:"z"},uirevision:"gram-schmidt"},margin:{l:0,r:0,b:0,t:55}},controls:[{label:"Azymut (°)",min:0,max:360,step:5,value:45},{label:"Elewacja (°)",min:-90,max:90,step:5,value:30}],compute};
  },
  "alg_14_eigenvectors.html":()=>{
    const compute=([t,angle])=>{
      const a=angle*Math.PI/180,h=.5*Math.atan2(2*t,1),c=Math.cos(h),d=Math.sin(h);
      const l1=1.5+Math.hypot(.5,t),l2=1.5-Math.hypot(.5,t);
      const x=Math.cos(a),y=Math.sin(a),u=2*x+t*y,w=t*x+y;
      const line=(x,y,name,color)=>({type:"scatter",mode:"lines",x:[-4*x,4*x],y:[-4*y,4*y],line:{color,dash:"dash",width:2},name});
      const arrow=(x,y,name,color)=>({type:"scatter",mode:"lines+markers",x:[0,x],y:[0,y],line:{color,width:4},marker:{size:[0,12],symbol:["circle","arrow"],angleref:"previous",color},name});
      const circle=Array.from({length:121},(_,i)=>i*Math.PI/60);
      return {data:[{type:"scatter",mode:"lines",x:circle.map(Math.cos),y:circle.map(Math.sin),line:{color:"#94a3b8"},name:"Okrąg jednostkowy"},{type:"scatter",mode:"lines",x:circle.map(z=>2*Math.cos(z)+t*Math.sin(z)),y:circle.map(z=>t*Math.cos(z)+Math.sin(z)),line:{color:"#2563eb",width:3},name:"Obraz okręgu przez A"},line(c,d,"Kierunek własny 1","#059669"),line(-d,c,"Kierunek własny 2","#9333ea"),arrow(x,y,"v","#2563eb"),arrow(u,w,"Av","#d97706")],title:"λ₁ = "+l1.toFixed(3)+" | λ₂ = "+l2.toFixed(3)+" | det(v, Av) = "+(x*w-y*u).toFixed(3)};
    };
    const initial=compute([1,35]);
    return {data:initial.data,layout:{title:{text:initial.title,font:{size:15}},xaxis:{range:[-4,4],title:"x"},yaxis:{range:[-4,4],title:"y",scaleanchor:"x"},margin:{l:45,r:20,b:55,t:55},legend:{orientation:"h",y:-.15},uirevision:"eigenvectors"},controls:[{label:"Parametr t",min:-2,max:2,step:.1,value:1},{label:"Kąt wektora (°)",min:0,max:360,step:1,value:35}],compute};
  },
  "alg_15_svd.html":()=>{
    const compute=([alpha,beta,sigma,stage])=>{
      const a=alpha*Math.PI/180,b=beta*Math.PI/180;
      const rot=(x,y,t)=>[x*Math.cos(t)-y*Math.sin(t),x*Math.sin(t)+y*Math.cos(t)];
      const transform=(x,y)=>{if(stage>=1)[x,y]=rot(x,y,-b);if(stage>=2){x*=2;y*=sigma;}if(stage>=3)[x,y]=rot(x,y,a);return [x,y];};
      const circle=Array.from({length:121},(_,i)=>[Math.cos(i*Math.PI/60),Math.sin(i*Math.PI/60)]);
      const curve=(p,name,color)=>({type:"scatter",mode:"lines",x:p.map(v=>v[0]),y:p.map(v=>v[1]),line:{color,width:3},name});
      const arrow=(v,name,color)=>({type:"scatter",mode:"lines+markers",x:[0,v[0]],y:[0,v[1]],line:{color,width:4},marker:{size:[0,10],symbol:["circle","arrow"],angleref:"previous",color},name});
      const v1=[Math.cos(b),Math.sin(b)],v2=[-Math.sin(b),Math.cos(b)];
      const inputAxis=(v,name,color)=>{const a=arrow(v,name,color);return {...a,line:{...a.line,width:2,dash:"dot"},visible:stage>=1,showlegend:false,opacity:.65};};
      return {data:[
        curve(circle,"Okrąg jednostkowy","#94a3b8"),{...curve(circle.map(v=>transform(...v)),"Obraz","#2563eb"),visible:stage>=1},
        arrow(transform(...v1),stage===0?"Wejściowy v₁":"Obraz v₁","#059669"),arrow(transform(...v2),stage===0?"Wejściowy v₂":"Obraz v₂","#d97706"),
        inputAxis(v1,"Wejściowy v₁","#059669"),inputAxis(v2,"Wejściowy v₂","#d97706")
      ],layoutPatch:{annotations:stage===0?[]:[{xref:"paper",yref:"paper",x:0,y:1.04,xanchor:"left",showarrow:false,
        text:"Kropkowane: kierunki wejściowe v₁ i v₂.",font:{size:10}}]},title:["Wejście","Vᵀ: obrót","Σ: skalowanie","U: obrót końcowy"][stage]+
        (stage>=2?"<br><sup>σ₁ = 2 · σ₂ = "+sigma.toFixed(2)+"</sup>":"")};
    };
    const initial=compute([35,25,1,3]);
    return {data:initial.data,layout:{title:{text:initial.title,font:{size:15}},xaxis:{range:[-2.5,2.5],title:"x"},yaxis:{range:[-2.5,2.5],title:"y",scaleanchor:"x"},margin:{l:45,r:20,b:85,t:66},legend:{orientation:"h",y:-.17},uirevision:"svd"},controls:[{label:"Kąt U (°)",min:-180,max:180,step:5,value:35,enabledWhen:values=>values[3]>=3},{label:"Kąt V (°)",min:-180,max:180,step:5,value:25},{label:"Druga wartość singularna",min:0,max:2,step:.1,value:1,enabledWhen:values=>values[3]>=2},{label:"Etap",options:[{"value":0,"label":"Wejście"},{"value":1,"label":"Vᵀ: obrót"},{"value":2,"label":"Σ: skalowanie"},{"value":3,"label":"U: obrót końcowy"}],min:0,max:3,step:1,value:3}],compute};
  },
  "alg_15_qr.html":()=>{
    const compute=([angle,shear,height])=>{
      const a=angle*Math.PI/180,c=Math.cos(a),s=Math.sin(a);
      const q1=[c,s],q2=[-s,c],v1=q1.map(x=>1.5*x),v2=q1.map((x,i)=>shear*x+height*q2[i]),p=q1.map(x=>shear*x);
      const arrow=(o,v,name,color,dash="solid")=>({type:"scatter",mode:"lines+markers",x:[o[0],o[0]+v[0]],y:[o[1],o[1]+v[1]],line:{color,width:4,dash},marker:{size:[0,10],symbol:["circle","arrow"],angleref:"previous",color},name,visible:Math.hypot(...v)>1e-12});
      const o=[0,0];
      return {data:[arrow(o,v1,"a₁","#2563eb"),arrow(o,v2,"a₂","#d97706"),arrow(o,q1,"q₁","#059669","dot"),arrow(o,q2,"q₂","#9333ea","dot"),arrow(o,p,"r₁₂q₁","#64748b","dash"),arrow(p,q2.map(x=>height*x),"r₂₂q₂","#64748b","dash")],title:"R = [1.50, "+shear.toFixed(2)+"; 0, "+height.toFixed(2)+"] | "+(height===0?"rząd 1; Q niejednoznaczna":"rząd 2")};
    };
    const initial=compute([30,1,1]);
    return {data:initial.data,layout:{title:{text:initial.title,font:{size:15}},xaxis:{range:[-3,3],title:"x"},yaxis:{range:[-3,3],title:"y",scaleanchor:"x"},margin:{l:45,r:20,b:55,t:55},legend:{orientation:"h",y:-.15},uirevision:"qr"},controls:[{label:"Kąt Q (°)",min:-180,max:180,step:5,value:30},{label:"Współczynnik r₁₂",min:-2,max:2,step:.1,value:1},{label:"Współczynnik r₂₂",min:0,max:2,step:.1,value:1}],compute};
  },
  "alg_17_jordan.html":()=>{
    const compute=([t,n])=>{
      const k=n*t,x=[0,1,1,0,0],y=[0,0,1,1,0];
      const polygon=(x,y,name,color)=>({type:"scatter",mode:"lines",x,y,fill:"toself",opacity:.55,line:{color,width:3},name});
      const arrow=(x,y,name,color)=>({type:"scatter",mode:"lines+markers",x:[0,x],y:[0,y],line:{color,width:4},marker:{size:[0,10],symbol:["circle","arrow"],angleref:"previous",color},name});
      return {data:[polygon(x,y,"Kwadrat jednostkowy","#94a3b8"),polygon(x.map((v,i)=>v+k*y[i]),y,"Obraz przez Aⁿ","#2563eb"),{type:"scatter",mode:"lines",x:[-7,7],y:[0,0],line:{color:"#059669",dash:"dash"},name:t===0?"Przestrzeń własna: cała płaszczyzna":"Przestrzeń własna: oś x",visible:t!==0},arrow(1,0,"e₁","#059669"),arrow(k,1,"Aⁿe₂","#d97706")],title:"λ = 1 | dim ker(A − I) = "+(t===0?2:1)+" | nt = "+k.toFixed(2)+" | "+(t===0?"diagonalizowalna":"niediagonalizowalna")};
    };
    const initial=compute([1,2]);
    return {data:initial.data,layout:{title:{text:initial.title,font:{size:14}},xaxis:{range:[-7,7],title:"x"},yaxis:{range:[-2,2],title:"y",scaleanchor:"x"},margin:{l:45,r:20,b:55,t:55},legend:{orientation:"h",y:-.15},uirevision:"jordan"},controls:[{label:"Parametr t",min:-1,max:1,step:.1,value:1},{label:"Potęga n",min:0,max:5,step:1,value:2}],compute};
  },
  "alg_22_grassmann.html":()=>{
    const compute=([azimuth,polar,basis])=>{
      const [a,b,g]=[azimuth,polar,basis].map(x=>x*Math.PI/180);
      const n=[Math.sin(b)*Math.cos(a),Math.sin(b)*Math.sin(a),Math.cos(b)];
      const p=[Math.cos(b)*Math.cos(a),Math.cos(b)*Math.sin(a),-Math.sin(b)],q=[-Math.sin(a),Math.cos(a),0];
      const u=p.map((x,i)=>x*Math.cos(g)+q[i]*Math.sin(g)),v=p.map((x,i)=>-x*Math.sin(g)+q[i]*Math.cos(g));
      const grid=[-1,1],coords=i=>grid.map(y=>grid.map(x=>x*p[i]+y*q[i]));
      const arrow=(w,name,color)=>[
        {type:"scatter3d",mode:"lines",x:[0,w[0]],y:[0,w[1]],z:[0,w[2]],line:{color,width:6},name},
        {type:"cone",x:[w[0]],y:[w[1]],z:[w[2]],u:[w[0]],v:[w[1]],w:[w[2]],anchor:"tip",sizemode:"absolute",sizeref:.13,colorscale:[[0,color],[1,color]],showscale:false,showlegend:false}
      ];
      return {data:[{type:"surface",x:coords(0),y:coords(1),z:coords(2),opacity:.35,showscale:false,colorscale:[[0,"#94a3b8"],[1,"#94a3b8"]],name:"Płaszczyzna W"},...arrow(u,"u","#2563eb"),...arrow(v,"v","#059669"),...arrow(n,"n","#d97706"),...arrow(n.map(x=>-x),"−n","#9333ea")],title:"W = span(u,v) = n⊥ = (−n)⊥ | dim W = 2"};
    };
    const initial=compute([35,45,0]),axis={range:[-1.6,1.6]};
    return {data:initial.data,layout:{title:{text:initial.title,font:{size:15}},scene:{aspectmode:"cube",xaxis:{...axis,title:"x"},yaxis:{...axis,title:"y"},zaxis:{...axis,title:"z"},uirevision:"grassmann"},margin:{l:0,r:0,b:0,t:55}},controls:[{label:"Azymut normalnej (°)",min:0,max:360,step:5,value:35},{label:"Kąt polarny normalnej (°)",min:0,max:180,step:5,value:45},{label:"Obrót bazy (°)",min:0,max:360,step:5,value:0}],compute};
  }
};
