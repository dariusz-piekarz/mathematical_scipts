"use strict";

globalThis.atlasTSFigures={
  "ts_03_gramian_ellipse.html":()=>{
    const angles=Array.from({length:361},(_,i)=>2*Math.PI*i/360);
    const format=t=>t.toFixed(2).replace(".",",");
    const range=[-1.8,1.8];
    const compute=([T])=>{
      // W = L Lᵀ for the real, two-dimensional TS-03 example.
      const rootT=Math.sqrt(T);
      const l11=T*rootT/Math.sqrt(3), l21=Math.sqrt(3)*rootT/2, l22=rootT/2;
      const x=angles.map(a=>l11*Math.cos(a));
      const y=angles.map(a=>l21*Math.cos(a)+l22*Math.sin(a));
      const energy=3/T**3;  // (1/2, 0) W⁻¹ (1/2, 0)ᵀ
      const reachable=energy<=1+8*Number.EPSILON;
      const state=reachable?"w elipsie":"poza elipsą";
      return {
        title:"Elipsa osiągalności<br><sup>T = "+format(T)+" · budżet energii: 1"+
          "<br>Stan (0,5; 0): "+state+
          "<br>Energia minimalna: "+format(energy)+"</sup>",
        data:[
          {type:"scatter",mode:"lines",x,y,name:"Stany osiągalne",
            line:{color:"#245ca6",width:2.6},fill:"toself",fillcolor:"rgba(36,92,166,.18)",
            hovertemplate:"x₁ = %{x:.3f}<br>x₂ = %{y:.3f}<extra>Brzeg: energia 1</extra>"},
          {type:"scatter",mode:"markers",x:[.5],y:[0],name:"Stan (0,5; 0)",
            marker:{symbol:"diamond-open",size:13,color:reachable?"#13704c":"#ab461d",line:{width:2.4}},
            customdata:[[energy,state]],hovertemplate:"Minimum energii: %{customdata[0]:.4f}<br>%{customdata[1]}<extra>Stan (0,5; 0)</extra>"}
        ],
        layoutPatch:{meta:{T, energy, reachable, area:Math.PI*l11*l22}}
      };
    };
    return {
      layout:{
        title:{y:.91,yref:"container",yanchor:"top"},
        xaxis:{range,constrain:"domain",title:{text:"Stan x₁",standoff:6}},
        yaxis:{range,constrain:"domain",scaleanchor:"x",scaleratio:1,title:{text:"Stan x₂",standoff:6}},
        legend:{orientation:"h",x:0,y:-.18},margin:{l:55,r:20,t:112,b:92},
        uirevision:"ts-03"
      },
      controls:[{label:"Czas T od stanu zerowego",min:.5,max:2,step:.05,value:1,format}],
      compute
    };
  }
};
