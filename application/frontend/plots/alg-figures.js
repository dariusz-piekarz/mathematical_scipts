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
  }
};
