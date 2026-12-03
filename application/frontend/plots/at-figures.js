"use strict";
globalThis.atlasATFigures={
  "at_04_homotopy.html":()=>{
    const t=Array.from({length:101},(_,i)=>i/100);
    const compute=([s,u])=>{
      const y=x=>(1-2*s)*Math.sin(Math.PI*x);
      const curve=(a,name,color,dash="solid")=>({type:"scatter",mode:"lines",x:t,y:t.map(x=>a*Math.sin(Math.PI*x)),line:{color,width:3,dash},name});
      return {data:[curve(1,"Droga początkowa","#94a3b8","dash"),curve(-1,"Droga końcowa","#64748b","dash"),curve(1-2*s,"H(s,t)","#2563eb"),{type:"scatter",mode:"markers",x:[0,1],y:[0,0],marker:{size:9,color:"#222222"},name:"Stałe końce"},{type:"scatter",mode:"lines+markers",x:[u,u,u],y:[Math.sin(Math.PI*u),y(u),-Math.sin(Math.PI*u)],line:{color:"#d97706",dash:"dot"},marker:{size:[0,10,0]},name:"Tor punktu"}],title:"s = "+s.toFixed(2)+" | t = "+u.toFixed(2)+" | końce nieruchome"};
    };
    const initial=compute([0,.5]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{range:[-.15,1.15],title:"x"},yaxis:{range:[-1.2,1.2],title:"y",scaleanchor:"x"},margin:{l:45,r:20,b:55,t:55},uirevision:"homotopy"},controls:[{label:"Parametr homotopii s",min:0,max:1,step:.01,value:0},{label:"Parametr drogi t",min:0,max:1,step:.01,value:.5}],compute};
  }
};
