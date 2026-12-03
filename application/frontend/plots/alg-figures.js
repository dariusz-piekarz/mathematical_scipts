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
  }
};
