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
  },
  "at_04_covering.html":()=>{
    const a=Array.from({length:181},(_,i)=>2*Math.PI*i/180);
    const compute=([t])=>{
      const x=Math.cos(2*Math.PI*t),y=Math.sin(2*Math.PI*t);
      return {data:[
        {type:"scatter",mode:"lines",x:a.map(Math.cos),y:a.map(v=>Math.sin(v)+1.5),name:"S¹",line:{color:"#64748b"}},
        {type:"scatter",mode:"lines",x:[-2,2],y:[-1,-1],name:"Prosta ℝ",line:{color:"#64748b"}},
        {type:"scatter",mode:"markers",x:[-2,-1,0,1,2],y:[-1,-1,-1,-1,-1],name:"p⁻¹(1)",marker:{size:7,color:"#94a3b8"}},
        {type:"scatter",mode:"markers",x:[t],y:[-1],name:"Podniesienie t",marker:{size:12,color:"#2563eb"}},
        {type:"scatter",mode:"markers",x:[x],y:[y+1.5],name:"p(t)",marker:{size:12,color:"#2563eb"}},
        {type:"scatter",mode:"lines",x:[t,x],y:[-1,y+1.5],line:{dash:"dot",color:"#2563eb"},showlegend:false}
      ],title:"t = "+t.toFixed(2)+" | p(t) = ("+x.toFixed(2)+", "+y.toFixed(2)+")"};
    };
    const initial=compute([0]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{range:[-2.3,2.3],title:"t na prostej / Re na okręgu"},yaxis:{range:[-1.5,2.8],scaleanchor:"x",showticklabels:false},margin:{l:30,r:20,b:55,t:55},uirevision:"covering"},controls:[{label:"Parametr podniesienia t",min:-2,max:2,step:.01,value:0}],compute};
  },
  "at_05_homology.html":()=>{
    const x=[0,1,.5],y=[0,0,Math.sqrt(3)/2],names=["v₀","v₁","v₂"];
    const compute=([stage])=>{
      const edge=(i,j)=>({type:"scatter",mode:"lines+markers",x:[x[i],x[j]],y:[y[i],y[j]],line:{width:4,color:"#2563eb"},marker:{size:[0,10],symbol:["circle","arrow"],angleref:"previous",color:"#2563eb"},name:names[i]+" → "+names[j]});
      return {data:[{type:"scatter",mode:"lines",x:[...x,x[0]],y:[...y,y[0]],fill:"toself",fillcolor:"rgba(5,150,105,.25)",line:{width:0},visible:stage===2,name:"2-sympleks"},edge(0,1),edge(1,2),{...edge(2,0),visible:stage>=1},{type:"scatter",mode:"markers+text",x,y,text:names,textposition:["bottom left","bottom right","top center"],marker:{size:10,color:"#222222"},name:"Wierzchołki"}],title:["Droga: β₀=1, β₁=0, β₂=0","Cykl: β₀=1, β₁=1, β₂=0","Cykl jest brzegiem: β₀=1, β₁=0, β₂=0"][stage]};
    };
    const initial=compute([0]);
    return {data:initial.data,layout:{title:{text:initial.title,font:{size:15}},xaxis:{range:[-.3,1.3],visible:false},yaxis:{range:[-.25,1.15],visible:false,scaleanchor:"x"},margin:{l:20,r:20,b:30,t:55},uirevision:"homology"},controls:[{label:"Etap budowy kompleksu",options:[{"value":0,"label":"Droga"},{"value":1,"label":"Cykl"},{"value":2,"label":"Wypełnienie"}],min:0,max:2,step:1,value:0,format:v=>["Droga","Cykl","Wypełnienie"][v]}],compute};
  },
  "at_06_degree.html":()=>{
    const lin=(a,b,n)=>Array.from({length:n},(_,i)=>a+(b-a)*i/(n-1));
    const point=(theta,phi,c)=>[c+Math.sin(theta)*Math.cos(phi),Math.sin(theta)*Math.sin(phi),Math.cos(theta)];
    const angles=lin(0,2*Math.PI,241),polar=lin(0,Math.PI,31),az=lin(0,2*Math.PI,61);
    const sphere=c=>({type:"surface",x:polar.map(t=>az.map(p=>point(t,p,c)[0])),y:polar.map(t=>az.map(p=>point(t,p,c)[1])),z:polar.map(t=>az.map(p=>point(t,p,c)[2])),opacity:.25,showscale:false,colorscale:[[0,"#94a3b8"],[1,"#94a3b8"]],showlegend:false});
    const bodies=[sphere(-1.35),sphere(1.35)];
    const compute=([k,theta,phi])=>{
      const t=theta*Math.PI/180,p=phi*Math.PI/180;
      const trace=(pts,name,color,mode="lines")=>({type:"scatter3d",mode,x:pts.map(v=>v[0]),y:pts.map(v=>v[1]),z:pts.map(v=>v[2]),name,line:{color,width:5},marker:{color,size:7}});
      return {data:[...bodies,trace(angles.map(a=>point(t,a,-1.35)),"Równoleżnik","#64748b"),trace(angles.map(a=>point(t,k*a,1.35)),"Obraz równoleżnika","#64748b"),trace(angles.filter(a=>a<=p).concat([p]).map(a=>point(t,a,-1.35)),"Przebyta droga","#2563eb"),trace(angles.filter(a=>a<=p).concat([p]).map(a=>point(t,k*a,1.35)),"Droga obrazu","#d97706"),trace([point(t,p,-1.35)],"Punkt","#2563eb","markers"),trace([point(t,k*p,1.35)],"Obraz","#d97706","markers")],title:"stopień fₖ = "+k+" | obrót obrazu = "+(k*phi)+"°"};
    };
    const initial=compute([2,60,90]);
    return {data:initial.data,layout:{title:{text:initial.title,font:{size:15}},scene:{aspectmode:"data",xaxis:{range:[-2.6,2.6],title:"x"},yaxis:{range:[-1.2,1.2]},zaxis:{range:[-1.2,1.2]},camera:{eye:{x:0,y:-2.6,z:1.1}},uirevision:"degree"},margin:{l:0,r:0,b:0,t:55}},controls:[{label:"Stopień k",min:-3,max:3,step:1,value:2},{label:"Kąt polarny (°)",min:0,max:180,step:5,value:60},{label:"Długość geograficzna (°)",min:0,max:360,step:5,value:90}],compute};
  },
  "at_07_hopf.html":()=>{
    const lin=(n)=>Array.from({length:n},(_,i)=>2*Math.PI*i/(n-1));
    const ts=lin(181),ps=lin(61),ss=lin(61);
    const point=(theta,p,t)=>{
      const a=Math.cos(theta/2),b=Math.sin(theta/2),d=1-b*Math.sin(t);
      return [a*Math.cos(t+p)/d,a*Math.sin(t+p)/d,b*Math.cos(t)/d];
    };
    const compute=([latitude,n,index])=>{
      const theta=(90-latitude)*Math.PI/180;
      const mesh=ps.map(p=>ss.map(t=>point(theta,p,t)));
      const selected=index%n;
      const data=[{type:"surface",x:mesh.map(row=>row.map(v=>v[0])),y:mesh.map(row=>row.map(v=>v[1])),z:mesh.map(row=>row.map(v=>v[2])),opacity:.12,showscale:false,colorscale:[[0,"#94a3b8"],[1,"#94a3b8"]],name:"Torus",showlegend:false}];
      for(let j=0;j<n;j++){
        const p=2*Math.PI*j/n,pts=ts.map(t=>point(theta,p,t));
        data.push({type:"scatter3d",mode:"lines",x:pts.map(v=>v[0]),y:pts.map(v=>v[1]),z:pts.map(v=>v[2]),line:{width:j===selected?9:4,color:j===selected?"#f59e0b":"hsl("+Math.round(360*j/n)+",65%,45%)"},name:"Włókno "+(j+1)});
      }
      return {data,title:"Rozwłóknienie Hopfa | szerokość "+latitude+"° | włókno "+(selected+1)+"/"+n};
    };
    const initial=compute([0,5,0]);
    return {data:initial.data,layout:{title:{text:initial.title,font:{size:15}},scene:{aspectmode:"data",camera:{eye:{x:1.6,y:1.6,z:1.2}}},margin:{l:0,r:0,b:0,t:55},uirevision:"hopf"},controls:[{label:"Szerokość geograficzna (°)",min:-60,max:60,step:5,value:0},{label:"Liczba włókien",min:2,max:8,step:1,value:5},{label:"Wyróżnione włókno (indeks modulo n)",options:[{"value":0,"label":"0"},{"value":1,"label":"1"},{"value":2,"label":"2"},{"value":3,"label":"3"},{"value":4,"label":"4"},{"value":5,"label":"5"},{"value":6,"label":"6"},{"value":7,"label":"7"}],min:0,max:7,step:1,value:0}],compute};
  },
  "at_08_cup.html":()=>{
    const compute=([order])=>{
      const a=order===0,b=order===1;
      const vals=a?[1,0]:b?[0,-1]:[0,0];
      const data=[
        {type:"scatter",mode:"lines",x:[0,1,1,0],y:[0,0,1,0],fill:"toself",fillcolor:vals[0]?"rgba(37,99,235,.3)":"rgba(148,163,184,.12)",line:{color:"#64748b"},name:"[A,B,C]"},
        {type:"scatter",mode:"lines",x:[0,1,0,0],y:[0,1,1,0],fill:"toself",fillcolor:vals[1]?"rgba(217,119,6,.3)":"rgba(148,163,184,.12)",line:{color:"#64748b"},name:"−[A,D,C]"},
        {type:"scatter",mode:"lines+text",x:[0,.5,1,null,0,.5,1],y:[0,0,0,null,1,1,1],text:["","α=1, β=0","","","","α=1, β=0",""],textposition:"top center",line:{color:"#2563eb",width:4},name:"Sklejenie poziome →"},
        {type:"scatter",mode:"lines+text",x:[0,0,0,null,1,1,1],y:[0,.5,1,null,0,.5,1],text:["","α=0, β=1","","","","α=0, β=1",""],textposition:"middle right",line:{color:"#d97706",width:4},name:"Sklejenie pionowe ↑"},
        {type:"scatter",mode:"lines",x:[0,1],y:[0,1],line:{dash:"dot",color:"#64748b"},name:"Przekątna: α=β=1"},
        {type:"scatter",mode:"text",x:[2/3,1/3],y:[1/3,2/3],text:vals.map((v,i)=>String(i===1?-v:v)),textfont:{size:24},showlegend:false}
      ];
      return {data,title:["α ∪ β","β ∪ α","α ∪ α","β ∪ β"][order]+" | wartość na klasie fundamentalnej: "+(vals[0]+vals[1])};
    };
    const initial=compute([0]);
    return {data:initial.data,layout:{title:{text:initial.title,font:{size:14}},xaxis:{range:[-.25,1.35],visible:false},yaxis:{range:[-.2,1.2],visible:false,scaleanchor:"x"},margin:{l:20,r:20,b:30,t:55}},controls:[{label:"Iloczyn",options:[{"value":0,"label":"α∪β"},{"value":1,"label":"β∪α"},{"value":2,"label":"α∪α"},{"value":3,"label":"β∪β"}],min:0,max:3,step:1,value:0}],compute};
  },
  "at_09_periods.html":()=>{
    const lin=n=>Array.from({length:n},(_,i)=>2*Math.PI*i/(n-1));
    const point=(u,v)=>[(2+.7*Math.cos(v))*Math.cos(u),(2+.7*Math.cos(v))*Math.sin(u),.7*Math.sin(v)];
    const grid=lin(51).map(u=>lin(41).map(v=>point(u,v)));
    const surface={type:"surface",x:grid.map(r=>r.map(p=>p[0])),y:grid.map(r=>r.map(p=>p[1])),z:grid.map(r=>r.map(p=>p[2])),opacity:.25,showscale:false,colorscale:[[0,"#94a3b8"],[1,"#94a3b8"]],showlegend:false};
    const ts=lin(361);
    const curve=(m,n,name,color)=>{const pts=ts.map(t=>point(m*t,n*t));return {type:"scatter3d",mode:"lines",x:pts.map(p=>p[0]),y:pts.map(p=>p[1]),z:pts.map(p=>p[2]),line:{color,width:5},name};};
    const compute=([a,b,m,n])=>{
      const A=2*Math.PI*a*m,B=2*Math.PI*b*n,total=2*Math.PI*(a*m+b*n);
      return {data:[surface,curve(1,0,"γ₁","#2563eb"),curve(0,1,"γ₂","#059669"),curve(m,n,"γ(m,n)","#d97706"),
        {type:"bar",x:["2πam","2πbn","Suma"],y:[A,B,total],marker:{color:["#2563eb","#059669","#d97706"]},showlegend:false,
         hovertemplate:"%{x}: %{y:.3f}<extra></extra>"}
      ],title:"Okresy na torusie · ∫γ ω = "+total.toFixed(2)};
    };
    const initial=compute([1,1,2,1]);
    return {data:initial.data,layout:{title:{text:initial.title,font:{size:14}},xaxis:{anchor:"y",automargin:true},yaxis:{domain:[0,.27],rangemode:"tozero",zeroline:true,title:{text:"Wkład do całki",standoff:6},automargin:true},scene:{domain:{x:[0,1],y:[.33,1]},aspectmode:"data",xaxis:{visible:false},yaxis:{visible:false},zaxis:{visible:false},camera:{eye:{x:1.5,y:1.5,z:1.4}},uirevision:"periods"},legend:{orientation:"h",y:-.12},margin:{l:54,r:18,b:70,t:55}},controls:[{label:"Współczynnik a",min:-2,max:2,step:.25,value:1},{label:"Współczynnik b",min:-2,max:2,step:.25,value:1},{label:"Nawinięcia m",min:-3,max:3,step:1,value:2},{label:"Nawinięcia n",min:-3,max:3,step:1,value:1}],compute};
  },
  "at_11_intersection.html":()=>{
    const compute=([p,q])=>{
      const cuts=[0,1],x0=.17,y0=.23;
      for(const [a,b] of [[x0,p],[y0,q]])if(b!==0)for(let k=-4;k<=4;k++){const t=(k-a)/b;if(t>0&&t<1)cuts.push(t);}
      cuts.sort((a,b)=>a-b);
      const x=[],y=[],ix=[],iy=[],ax=[],ay=[];
      for(let i=1;i<cuts.length;i++){
        const a=cuts[i-1],b=cuts[i];if(b-a<1e-12)continue;
        const u=Math.floor(x0+p*(a+b)/2),v=Math.floor(y0+q*(a+b)/2);
        x.push(x0+p*a-u,x0+p*b-u,null);y.push(y0+q*a-v,y0+q*b-v,null);
        ax.push(x0+p*(a+b)/2-u);ay.push(y0+q*(a+b)/2-v);
      }
      if(q!==0)for(let k=-4;k<=4;k++){const t=(k+.5-y0)/q;if(t>=0&&t<1){const u=x0+p*t;ix.push(u-Math.floor(u));iy.push(.5);}}
      return {data:[
        {type:"scatter",mode:"lines",x:[0,1,1,0,0],y:[0,0,1,1,0],line:{color:"#94a3b8"},name:"Kwadrat fundamentalny"},
        {type:"scatter",mode:"lines+markers",x:[0,1],y:[.5,.5],line:{color:"#2563eb",width:4},marker:{symbol:["circle","arrow"],size:[0,12],angleref:"previous"},name:"α = (1,0)"},
        {type:"scatter",mode:"lines",x,y,line:{color:"#d97706",width:3},name:"β = ("+p+","+q+")"},
        {type:"scatter",mode:"markers",x:ax,y:ay,marker:{symbol:"arrow",angle:90-Math.atan2(q,p)*180/Math.PI,size:12,color:"#d97706"},showlegend:false},
        {type:"scatter",mode:"markers+text",x:ix,y:iy,text:ix.map(()=>q>0?"+1":"−1"),textposition:"top center",marker:{size:10,color:"#059669"},name:"Przecięcia z krotnościami"}
      ],title:"Liczba przecięcia I(α,β) = "+q};
    };
    const initial=compute([1,2]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{range:[-.1,1.1]},yaxis:{range:[-.1,1.1],scaleanchor:"x"},margin:{l:30,r:20,b:30,t:55}},controls:[{label:"Nawinięcie poziome p",min:-3,max:3,step:1,value:1},{label:"Nawinięcie pionowe q",min:-3,max:3,step:1,value:2}],compute};
  },
  "at_13_mobius.html":()=>{
    const ts=Array.from({length:241},(_,i)=>2*Math.PI*i/240);
    const point=(t,v)=>[(2+v*Math.cos(t/2))*Math.cos(t),(2+v*Math.cos(t/2))*Math.sin(t),v*Math.sin(t/2)];
    const grid=ts.map(t=>Array.from({length:17},(_,i)=>point(t,(i-8)/10)));
    const surface={type:"surface",x:grid.map(r=>r.map(p=>p[0])),y:grid.map(r=>r.map(p=>p[1])),z:grid.map(r=>r.map(p=>p[2])),opacity:.35,showscale:false,colorscale:[[0,"#94a3b8"],[1,"#94a3b8"]],showlegend:false};
    const trace=(pts,name,color,mode="lines")=>({type:"scatter3d",mode,x:pts.map(p=>p[0]),y:pts.map(p=>p[1]),z:pts.map(p=>p[2]),name,line:{color,width:6},marker:{color,size:7}});
    const compute=([phase,amplitude])=>{
      const a=phase*Math.PI/180;
      const zero=((2*a+Math.PI)%(2*Math.PI)+2*Math.PI)%(2*Math.PI);
      const section=ts.map(t=>point(t,amplitude*Math.cos(t/2-a)));
      return {data:[surface,trace(ts.map(t=>point(t,0)),"Przekrój zerowy","#64748b"),trace(section,"Przekrój s","#2563eb"),trace(amplitude===0?[]:[point(zero,0)],"Zero przekroju","#dc2626","markers")],title:amplitude===0?"Przekrój identycznie zerowy":"Zero przekroju: θ = "+(zero*180/Math.PI).toFixed(0)+"°"};
    };
    const initial=compute([0,.6]);
    return {data:initial.data,layout:{title:{text:initial.title},scene:{aspectmode:"data",camera:{eye:{x:1.4,y:1.4,z:1.4}},uirevision:"mobius"},margin:{l:0,r:0,b:0,t:55}},controls:[{label:"Faza (°)",min:0,max:180,step:5,value:0},{label:"Amplituda",min:0,max:.8,step:.05,value:.6}],compute};
  },
  "at_17_pontryagin_thom.html":()=>{
    const lin=n=>Array.from({length:n},(_,i)=>2*Math.PI*i/(n-1));
    const ts=lin(81),vs=lin(41),meshT=lin(49),meshV=lin(25);
    const point=(t,u,v)=>[(2+u)*Math.cos(t),(2+u)*Math.sin(t),v];
    const surf=(grid,scene,color)=>({type:"surface",scene,x:grid.map(r=>r.map(p=>p[0])),y:grid.map(r=>r.map(p=>p[1])),z:grid.map(r=>r.map(p=>p[2])),opacity:.25,showscale:false,colorscale:[[0,color],[1,color]],showlegend:false});
    const line=(pts,scene,name,color,mode="lines")=>({type:"scatter3d",scene,mode,x:pts.map(p=>p[0]),y:pts.map(p=>p[1]),z:pts.map(p=>p[2]),name,line:{color,width:5},marker:{color,size:6}});
    const sphere=surf(vs.map(v=>Array.from({length:41},(_,i)=>{const a=Math.PI*i/40;return [Math.sin(a)*Math.cos(v),Math.sin(a)*Math.sin(v),Math.cos(a)];})),"scene2","#94a3b8");
    const torusCache=new Map();
    const torus=radius=>{
      if(!torusCache.has(radius))torusCache.set(radius,surf(meshT.map(t=>meshV.map(v=>point(t,radius*Math.cos(v),radius*Math.sin(v)))),"scene","#94a3b8"));
      return torusCache.get(radius);
    };
    const circle=line(ts.map(t=>point(t,0,0)),"scene","Okrąg","#2563eb");
    const base=line([[0,0,-1]],"scene2","Punkt bazowy","#64748b","markers");
    const compute=([radius,theta,ratio,phi])=>{
      const t=theta*Math.PI/180,b=phi*Math.PI/180,r=radius*ratio;
      const a=Math.PI*Math.min(ratio,1),image=[Math.sin(a)*Math.cos(b),Math.sin(a)*Math.sin(b),Math.cos(a)];
      return {data:[torus(radius),circle,line(vs.map(v=>point(t,radius*Math.cos(v),radius*Math.sin(v))),"scene","Brzeg dysku normalnego","#059669"),line([point(t,r*Math.cos(b),r*Math.sin(b))],"scene","Punkt x","#dc2626","markers"),sphere,base,line([image],"scene2","Obraz x","#dc2626","markers")],title:ratio>=1?"Punkt na brzegu lub poza otoczeniem → punkt bazowy":"Punkt wewnątrz otoczenia → S²"};
    };
    const initial=compute([.6,45,.5,30]);
    return {data:initial.data,layout:{title:{text:initial.title,font:{size:13}},scene:{domain:{x:[0,.56]},aspectmode:"data",uirevision:"pt-domain"},scene2:{domain:{x:[.58,1]},aspectmode:"cube",uirevision:"pt-target"},margin:{l:0,r:0,b:0,t:55}},controls:[{label:"Promień otoczenia",min:.2,max:.9,step:.1,value:.6},{label:"Położenie na okręgu (°)",min:0,max:360,step:5,value:45},{label:"Odległość względna",min:0,max:1.5,step:.05,value:.5},{label:"Kąt normalny (°)",min:0,max:360,step:5,value:30}],compute,incremental:true};
  },
  "at_18_morse.html":()=>{
    const lin=n=>Array.from({length:n},(_,i)=>2*Math.PI*i/(n-1));
    const ts=lin(121),vs=lin(81);
    const point=(u,v)=>[(2+.7*Math.cos(v))*Math.cos(u),(2+.7*Math.cos(v))*Math.sin(u),.7*Math.sin(v)];
    const grid=ts.map(u=>vs.map(v=>point(u,v)));
    const surface=(g,color,opacity)=>({type:"surface",x:g.map(r=>r.map(p=>p[0])),y:g.map(r=>r.map(p=>p[1])),z:g.map(r=>r.map(p=>p[2])),opacity,showscale:false,colorscale:[[0,color],[1,color]],showlegend:false,connectgaps:false});
    const compute=([h])=>{
      const sub=grid.map(row=>row.map(p=>p[0]<=h?p:[null,null,null]));
      const curves=[];
      for(const sign of [-1,1]){
        const x=[],y=[],z=[];
        for(const v of vs){const R=2+.7*Math.cos(v);if(Math.abs(h)<=R+1e-10){const u=sign*Math.acos(Math.max(-1,Math.min(1,h/R)));const p=point(u,v);x.push(p[0]);y.push(p[1]);z.push(p[2]);}else{x.push(null);y.push(null);z.push(null);}}
        curves.push({type:"scatter3d",mode:"lines",x,y,z,line:{color:"#dc2626",width:6},showlegend:false});
      }
      const critical=[-2.7,-1.3,1.3,2.7];
      const label=h< -2.7?"zbiór pusty":h===-2.7?"minimum":h< -1.3?"dysk":h===-1.3?"pierwsze siodło":h<1.3?"pierścień":h===1.3?"drugie siodło":h<2.7?"torus bez otwartego dysku":"cały torus";
      return {data:[surface(grid,"#94a3b8",.18),surface(sub,"#2563eb",.85),...curves,{type:"scatter3d",mode:"markers",x:critical,y:[0,0,0,0],z:[0,0,0,0],marker:{size:5,color:["#059669","#d97706","#d97706","#7c3aed"]},name:"Punkty krytyczne"}],title:"f ≤ "+h.toFixed(1)+" — "+label};
    };
    const initial=compute([0]);
    return {data:initial.data,layout:{title:{text:initial.title,font:{size:14}},scene:{aspectmode:"data",uirevision:"morse",camera:{eye:{x:1.2,y:1.6,z:1.5}}},margin:{l:0,r:0,b:0,t:55}},controls:[{label:"Poziom funkcji f = x",min:-3,max:3,step:.1,value:0}],compute};
  },
  "at_19_fixed_index.html":()=>{
    const ts=Array.from({length:361},(_,i)=>2*Math.PI*i/360);
    const compute=([k,phase])=>{
      const a=phase*Math.PI/180,x=ts.map(t=>Math.cos(t)),y=ts.map(t=>Math.sin(t));
      const u=ts.map(t=>Math.cos(k*t+a)),v=ts.map(t=>Math.sin(k*t+a));
      const ax=[],ay=[];
      for(let i=0;i<360;i+=15){ax.push(x[i],x[i]+.28*u[i],null);ay.push(y[i],y[i]+.28*v[i],null);}
      const ends=Array.from({length:24},(_,j)=>j*15);
      return {data:[
        {type:"scatter",mode:"lines",x,y,name:"Okrąg wokół zera",line:{color:"#64748b"}},
        {type:"scatter",mode:"lines",x:ax,y:ay,line:{color:"#2563eb"},name:"x − F(x)"},
        {type:"scatter",mode:"markers",x:ends.map(i=>x[i]+.28*u[i]),y:ends.map(i=>y[i]+.28*v[i]),marker:{symbol:"arrow",size:10,angle:ends.map(i=>90-(k*ts[i]+a)*180/Math.PI),color:"#2563eb"},showlegend:false},
        {type:"scatter",mode:"markers",x:[0],y:[0],marker:{color:"#dc2626",size:8},name:"Punkt stały"},
        {type:"scatter",mode:"lines",x:u,y:v,xaxis:"x2",yaxis:"y2",line:{color:"#059669",width:4},name:"Znormalizowane przemieszczenie"},
        {type:"scatter",mode:"markers",x:ends.map(i=>u[i]),y:ends.map(i=>v[i]),xaxis:"x2",yaxis:"y2",marker:{symbol:"arrow",size:10,angle:ends.map(i=>-(k*ts[i]+a)*180/Math.PI+(k<0?180:0)),color:"#059669"},showlegend:false}
      ],title:"Indeks punktu stałego = "+k};
    };
    const initial=compute([1,0]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{domain:[0,.46],range:[-1.4,1.4]},yaxis:{range:[-1.4,1.4],scaleanchor:"x"},xaxis2:{domain:[.54,1],range:[-1.4,1.4]},yaxis2:{anchor:"x2",range:[-1.4,1.4],scaleanchor:"x2"},margin:{l:30,r:20,b:30,t:55}},controls:[{label:"Liczba nawinięć k",min:-3,max:3,step:1,value:1},{label:"Faza (°)",min:0,max:360,step:15,value:0}],compute};
  },
  "at_22_compact_support.html":()=>{
    const x=Array.from({length:601},(_,i)=>-3+i*.01);
    const bump=t=>Math.abs(t)<.8?Math.exp(-1/(1-(t/.8)**2)):0;
    const norm=x.reduce((s,t)=>s+.01*bump(t),0);
    const rho=t=>bump(t)/norm;
    const compute=([lambda])=>{
      const y=x.map(t=>rho(t+1)-lambda*rho(t-1)),F=[0];
      for(let i=1;i<x.length;i++)F.push(F[i-1]+.005*(y[i-1]+y[i]));
      return {data:[
        {type:"scatter",mode:"lines",x,y,name:"Współczynnik formy",line:{color:"#2563eb"}},
        {type:"scatter",mode:"lines",x,y:F,xaxis:"x2",yaxis:"y2",name:"Funkcja pierwotna",line:{color:"#059669"}},
        {type:"scatter",mode:"lines",x:[1.8,3],y:[1-lambda,1-lambda],xaxis:"x2",yaxis:"y2",name:"Granica po prawej",line:{color:"#dc2626",dash:"dash"}}
      ],title:"Całka = "+(1-lambda).toFixed(2)+" — "+(lambda===1?"pierwotna o nośniku zwartym":"brak pierwotnej o nośniku zwartym")};
    };
    const initial=compute([1]);
    return {data:initial.data,layout:{title:{text:initial.title,font:{size:13}},xaxis:{range:[-3,3],anchor:"y"},yaxis:{domain:[.57,1],range:[-3,1.6]},xaxis2:{range:[-3,3],anchor:"y2"},yaxis2:{domain:[0,.43],range:[-1.2,1.2]},margin:{l:40,r:20,b:35,t:55}},controls:[{label:"Parametr λ",min:0,max:2,step:.05,value:1}],compute};
  },
  "at_22_borel_moore.html":()=>{
    const compute=([N])=>{
      const edges=new Map();
      const add=(a,b)=>{
        const p=a.join(","),q=b.join(","),key=p<q?p+";"+q:q+";"+p;
        if(!edges.has(key))edges.set(key,{a:p<q?a:b,b:p<q?b:a,c:0});
        edges.get(key).c+=p<q?1:-1;
      };
      for(let i=-N;i<N;i++)for(let j=0;j<N;j++){
        const a=[i,j],b=[i+1,j],c=[i+1,j+1],d=[i,j+1];
        for(const t of [[a,b,c],[a,c,d]])for(let k=0;k<3;k++)add(t[k],t[(k+1)%3]);
      }
      const trace=(name,color,width,filter,arrows=false)=>{
        const x=[],y=[];
        for(const e of edges.values())if(filter(e)){
          const [a,b]=e.c<0?[e.b,e.a]:[e.a,e.b];
          x.push(a[0],b[0],null);y.push(a[1],b[1],null);
          if(arrows){const u=b[0]-a[0],v=b[1]-a[1],m=(a[0]+b[0])/2,n=(a[1]+b[1])/2;
            x.push(m-.15*u+.1*v,m,m-.15*u-.1*v,null);
            y.push(n-.15*v-.1*u,n,n-.15*v+.1*u,null);}
        }
        return {type:"scatter",mode:"lines",x,y,name,line:{color,width},hoverinfo:"skip"};
      };
      return {data:[trace("Krawędzie znoszące się","#94a3b8",1,e=>e.c===0),trace("Brzeg pomocniczy","#d97706",2,e=>e.c!==0&&(e.a[1]!==0||e.b[1]!==0),true),trace("Brzeg półpłaszczyzny","#dc2626",3,e=>e.c!==0&&e.a[1]===0&&e.b[1]===0,true)],title:"N = "+N+"; liczba trójkątów: "+4*N*N};
    };
    const initial=compute([3]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{range:[-8.5,8.5]},yaxis:{range:[-.5,8.5],scaleanchor:"x"},margin:{l:35,r:15,b:35,t:55}},controls:[{label:"Rozmiar fragmentu N",min:1,max:8,step:1,value:3}],compute};
  },
  "at_30_tubular_neighborhood.html":()=>{
    const a=Array.from({length:181},(_,i)=>2*Math.PI*i/180);
    const circle=(r,name,color,dash)=>({type:"scatter",mode:"lines",x:a.map(t=>r*Math.cos(t)),y:a.map(t=>r*Math.sin(t)),name,line:{color,dash,width:2}});
    const compute=([e,deg])=>{
      const t=deg*Math.PI/180,c=Math.cos(t),s=Math.sin(t);
      return {data:[circle(1+e,"Brzeg zewnętrzny","#94a3b8","dash"),circle(1-e,"Brzeg wewnętrzny","#94a3b8","dash"),circle(1,"S¹","#2563eb","solid"),{type:"scatter",mode:"lines+markers",x:[(1-e)*c,(1+e)*c],y:[(1-e)*s,(1+e)*s],name:"Odcinek normalny",line:{color:"#dc2626",width:4}},{type:"scatter",mode:"markers",x:[c],y:[s],name:"Punkt bazowy",marker:{size:9,color:"#2563eb"}}],title:"Otoczenie tubularne: ε = "+e.toFixed(2)};
    };
    const initial=compute([.3,45]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{range:[-2,2]},yaxis:{range:[-2,2],scaleanchor:"x"},margin:{t:60}},controls:[{label:"ε",min:.05,max:.95,step:.05,value:.3},{label:"Kąt",min:0,max:360,step:5,value:45}],compute};
  },
  "at_30_transversality.html":()=>{
    const a=Array.from({length:181},(_,i)=>2*Math.PI*i/180);
    const compute=([h])=>{
      const xs=Math.abs(h)<1?[-Math.sqrt(1-h*h),Math.sqrt(1-h*h)]:Math.abs(h)===1?[0]:[];
      return {data:[{type:"scatter",mode:"lines",x:a.map(t=>Math.cos(t)),y:a.map(t=>Math.sin(t)),name:"S¹",line:{color:"#2563eb"}},{type:"scatter",mode:"lines",x:[-1.6,1.6],y:[h,h],name:"y = h",line:{color:"#dc2626"}},{type:"scatter",mode:"markers",x:xs,y:xs.map(()=>h),name:"Punkty przecięcia",marker:{size:10,color:"#059669"}},...xs.map(x=>({type:"scatter",mode:"lines",x:[x-.3*h,x+.3*h],y:[h+.3*x,h-.3*x],name:"Styczna do okręgu",showlegend:false,line:{color:"#059669",dash:"dash"}}))],title:Math.abs(h)<1?"Dwa przecięcia transwersalne":Math.abs(h)===1?"Styczność — brak transwersalności":"Brak przecięcia (transwersalność pusta)"};
    };
    const initial=compute([.5]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{range:[-1.7,1.7]},yaxis:{range:[-1.7,1.7],scaleanchor:"x"},margin:{t:60}},controls:[{label:"Wysokość h",min:-1.5,max:1.5,step:.1,value:.5}],compute};
  },
  "at_29_suspension.html":()=>{
    const us=Array.from({length:61},(_,i)=>Math.PI*i/60);
    const vs=Array.from({length:81},(_,i)=>2*Math.PI*i/80);
    const compute=([s])=>{
      const radius=u=>1-s+s*Math.sin(u);
      const height=u=>(1-s)*(1-2*u/Math.PI)+s*Math.cos(u);
      const boundary=u=>({type:"scatter3d",mode:"lines",x:vs.map(v=>radius(u)*Math.cos(v)),y:vs.map(v=>radius(u)*Math.sin(v)),z:vs.map(()=>height(u)),line:{color:u===0?"#dc2626":"#2563eb",width:6},name:u===0?"Górny brzeg":"Dolny brzeg"});
      return {data:[{type:"surface",x:us.map(u=>vs.map(v=>radius(u)*Math.cos(v))),y:us.map(u=>vs.map(v=>radius(u)*Math.sin(v))),z:us.map(u=>vs.map(()=>height(u))),opacity:.65,showscale:false,colorscale:[[0,"#94a3b8"],[1,"#94a3b8"]]},boundary(0),boundary(Math.PI),{type:"scatter3d",mode:"markers",x:[0,0],y:[0,0],z:[1,-1],marker:{size:s===1?6:0,color:["#dc2626","#2563eb"]},showlegend:false}],title:s===1?"Zawieszenie S¹ ≅ S²":"Cylinder: promień brzegu = "+(1-s).toFixed(2)};
    };
    const initial=compute([0]);
    return {data:initial.data,layout:{title:{text:initial.title},scene:{aspectmode:"cube",xaxis:{range:[-1.2,1.2]},yaxis:{range:[-1.2,1.2]},zaxis:{range:[-1.2,1.2]},uirevision:"suspension"},margin:{t:60,l:0,r:0,b:0}},controls:[{label:"Stopień ściągnięcia",min:0,max:1,step:.05,value:0}],compute};
  },
  "at_29_inverse_limit.html":()=>{
    const compute=([p,n,a])=>{
      const ex=[],ey=[],x=[],y=[],labels=[],colors=[];
      for(let k=0;k<=n;k++){
        const m=p**k;
        for(let j=0;j<m;j++){
          const digits=Array.from({length:k},(_,i)=>Math.floor(j/p**i)%p);
          const pos=digits.reduce((s,d,i)=>s+d/p**(i+1),0)+.5/m;
          x.push(pos);y.push(-k);labels.push(j+" mod "+m);colors.push(j===a%m?"#2563eb":"#94a3b8");
          if(k){const parent=j%(m/p);const pp=digits.slice(0,-1).reduce((s,d,i)=>s+d/p**(i+1),0)+.5/(m/p);ex.push(pp,pos,null);ey.push(1-k,-k,null);}
        }
      }
      return {data:[{type:"scatter",mode:"lines",x:ex,y:ey,line:{color:"#94a3b8",width:1},hoverinfo:"skip"},{type:"scatter",mode:"markers",x,y,text:labels,hovertemplate:"%{text}<extra></extra>",marker:{color:colors,size:8}}],title:"Zgodne redukcje liczby "+a+" modulo "+p+"ⁿ"};
    };
    const initial=compute([2,4,11]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{visible:false,range:[-.03,1.03]},yaxis:{title:"Poziom −n",dtick:1,range:[-5.5,.5]},showlegend:false,margin:{t:60}},controls:[{label:"Liczba pierwsza p",options:[{"value":2,"label":"2"},{"value":3,"label":"3"}],min:2,max:3,step:1,value:2},{label:"Głębokość",min:1,max:5,step:1,value:4},{label:"Liczba całkowita",min:0,max:31,step:1,value:11}],compute};
  },
  "at_28_blowup_intersection.html":()=>{
    const compute=([r])=>{
      const labels=["H",...Array.from({length:r},(_,i)=>"E"+(i+1))];
      const z=labels.map((_,i)=>labels.map((_,j)=>i===j?(i===0?1:-1):0));
      return {data:[{type:"heatmap",x:labels,y:labels,z,zmin:-1,zmax:1,colorscale:[[0,"#dc2626"],[.5,"#f1f5f9"],[1,"#2563eb"]],showscale:false,text:z.map(row=>row.map(String)),texttemplate:"%{text}",hovertemplate:"%{y} · %{x} = %{z}<extra></extra>"}],title:"b₂ = "+(1+r)+"; sygnatura = "+(1-r)+"; b₂⁺ = 1, b₂⁻ = "+r};
    };
    const initial=compute([2]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{side:"top",type:"category"},yaxis:{autorange:"reversed",type:"category",scaleanchor:"x"},margin:{t:85}},controls:[{label:"Liczba rozdmuchań",min:0,max:6,step:1,value:2}],compute};
  },
  "at_28_blowup_directions.html":()=>{
    const ts=Array.from({length:101},(_,i)=>-1+2*i/100);
    const us=Array.from({length:61},(_,i)=>Math.PI*i/60);
    const vs=Array.from({length:101},(_,i)=>2*Math.PI*i/100);
    const compute=([theta,phi])=>{
      const a=theta*Math.PI/180,b=phi*Math.PI/180;
      const p=[Math.sin(a)*Math.cos(b),Math.sin(a)*Math.sin(b),Math.cos(a)];
      return {data:[
        {type:"scatter3d",mode:"lines",x:ts.map(t=>t*Math.cos(a/2)),y:ts.map(t=>t*Math.sin(a/2)*Math.cos(b)),z:ts.map(t=>t*Math.sin(a/2)*Math.sin(b)),name:"Rzeczywisty przekrój prostej zespolonej",line:{color:"#2563eb",width:6}},
        {type:"scatter3d",mode:"markers",x:[0],y:[0],z:[0],name:"0",marker:{size:5,color:"#dc2626"}},
        {type:"surface",scene:"scene2",x:us.map(u=>vs.map(v=>Math.sin(u)*Math.cos(v))),y:us.map(u=>vs.map(v=>Math.sin(u)*Math.sin(v))),z:us.map(u=>vs.map(()=>Math.cos(u))),opacity:.35,showscale:false,colorscale:[[0,"#94a3b8"],[1,"#94a3b8"]],name:"CP¹"},
        {type:"scatter3d",scene:"scene2",mode:"markers",x:[p[0]],y:[p[1]],z:[p[2]],name:"Wybrany kierunek",marker:{size:7,color:"#2563eb"}}
      ],title:"Rozdmuchanie: kierunek [cos(θ/2): exp(iφ) sin(θ/2)]"};
    };
    const initial=compute([60,45]);
    return {data:initial.data,layout:{title:{text:initial.title,font:{size:13}},scene:{domain:{x:[0,.48]},xaxis:{title:"Re z₁",range:[-1,1]},yaxis:{title:"Re z₂",range:[-1,1]},zaxis:{title:"Im z₂",range:[-1,1]},aspectmode:"cube",uirevision:"blowup-left"},scene2:{domain:{x:[.52,1]},aspectmode:"cube",uirevision:"blowup-right"},margin:{l:0,r:0,b:0,t:60}},controls:[{label:"θ",min:0,max:180,step:5,value:60},{label:"φ",min:0,max:360,step:5,value:45}],compute};
  },
  "at_27_compact_support.html":()=>{
    const point=x=>[2*x/(1+x*x),(x*x-1)/(1+x*x)];
    const angles=Array.from({length:181},(_,i)=>2*Math.PI*i/180);
    const compute=([r])=>{
      const xs=Array.from({length:201},(_,i)=>-r+2*r*i/200);
      const ps=xs.map(point);
      return {data:[
        {type:"scatter",mode:"lines",x:[-10,10],y:[0,0],name:"ℝ",line:{color:"#94a3b8"}},
        {type:"scatter",mode:"lines",x:xs,y:xs.map(()=>0),name:"[-R,R]",line:{color:"#2563eb",width:6}},
        {type:"scatter",mode:"lines",x:angles.map(a=>Math.cos(a)),y:angles.map(a=>Math.sin(a)),xaxis:"x2",yaxis:"y2",name:"S¹",line:{color:"#94a3b8"}},
        {type:"scatter",mode:"lines",x:ps.map(p=>p[0]),y:ps.map(p=>p[1]),xaxis:"x2",yaxis:"y2",name:"Obraz [-R,R]",line:{color:"#2563eb",width:5}},
        {type:"scatter",mode:"markers+text",x:[0],y:[1],text:["∞"],textposition:"top center",xaxis:"x2",yaxis:"y2",name:"Punkt w nieskończoności",marker:{color:"#dc2626",size:9}}
      ],title:"R = "+r.toFixed(1)+"; H⁰c(ℝ)=0, H¹c(ℝ)≅k"};
    };
    const initial=compute([2]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{domain:[0,.45],range:[-10.5,10.5],title:"x"},yaxis:{range:[-1,1],visible:false},xaxis2:{domain:[.55,1],range:[-1.3,1.3]},yaxis2:{anchor:"x2",range:[-1.3,1.3],scaleanchor:"x2"},margin:{t:60}},controls:[{label:"R",min:.5,max:10,step:.5,value:2}],compute};
  },
  "at_27_punctured_disk.html":()=>{
    const angles=Array.from({length:121},(_,i)=>2*Math.PI*i/120);
    const circle=(r,name,color,fill)=>({type:"scatter",mode:"lines",x:angles.map(a=>r*Math.cos(a)),y:angles.map(a=>r*Math.sin(a)),name,line:{color,width:2},fill:fill?"toself":"none",fillcolor:"rgba(148,163,184,.15)"});
    const compute=([r])=>({data:[
      circle(1,"Dysk D","#94a3b8",true),
      circle(r,"Otoczenie punktu 0","#64748b",false),
      circle(r/2,"Generator H₁","#2563eb",false),
      {type:"scatter",mode:"markers",x:[0],y:[0],name:"Usunięty punkt",marker:{symbol:"circle-open",size:12,color:"#dc2626",line:{width:2}}},
      {type:"bar",x:["j_!","j_*","R¹j_*"],y:[0,1,1],xaxis:"x2",yaxis:"y2",name:"Wymiar kiełka w 0",marker:{color:["#94a3b8","#059669","#2563eb"]}}
    ],title:"Promień otoczenia: "+r.toFixed(2)+"; H¹ przekłutego dysku ≅ k"});
    const initial=compute([.6]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{domain:[0,.48],range:[-1.1,1.1]},yaxis:{range:[-1.1,1.1],scaleanchor:"x"},xaxis2:{domain:[.59,1],anchor:"y2",type:"category",categoryorder:"array",categoryarray:["j_!","j_*","R¹j_*"]},yaxis2:{anchor:"x2",range:[0,1.3],dtick:1,title:"Wymiar nad k"},margin:{t:60}},controls:[{label:"Promień",min:.05,max:1,step:.05,value:.6}],compute};
  },
  "at_26_legendre_monodromy.html":()=>{
    const angles=Array.from({length:121},(_,i)=>2*Math.PI*i/120);
    const compute=([n])=>{
      const a=2*Math.PI*n;
      const data=[
        {type:"scatter",mode:"lines",x:angles.map(b=>.35*Math.cos(b)),y:angles.map(b=>.35*Math.sin(b)),name:"Pętla λ",line:{color:"#94a3b8"}},
        {type:"scatter",mode:"markers",x:[.35*Math.cos(a)],y:[.35*Math.sin(a)],name:"λ",marker:{color:"#dc2626",size:12}},
        {type:"scatter",mode:"markers",x:[0,1],y:[0,0],name:"Punkty osobliwe",marker:{color:"#111827",size:8}},
        {type:"scatter",mode:"lines+markers",x:[0,1],y:[0,0],xaxis:"x2",yaxis:"y2",name:"u",line:{color:"#2563eb",width:4}},
        {type:"scatter",mode:"lines+markers",x:[0,2*n],y:[0,1],xaxis:"x2",yaxis:"y2",name:"v + 2nu",line:{color:"#059669",width:4}}
      ];
      return {data,title:"Liczba pełnych okrążeń: "+n+"; v → v + "+2*n+"u"};
    };
    const initial=compute([1]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{domain:[0,.43],range:[-.6,1.2],title:"Re λ"},yaxis:{range:[-.9,.9],scaleanchor:"x"},xaxis2:{domain:[.57,1],range:[-6.5,6.5],title:"Współczynnik u"},yaxis2:{anchor:"x2",range:[-.2,1.4],title:"Współczynnik v"},margin:{t:60}},controls:[{label:"Pełne okrążenia",min:-3,max:3,step:1,value:1}],compute};
  },
  "at_26_legendre_periods.html":()=>{
    // AGM evaluation of 2F1(1/2,1/2;1;x) on the real interval.
    const u=x=>{let a=1,b=Math.sqrt(1-x);for(let i=0;i<20;i++){const c=(a+b)/2;b=Math.sqrt(a*b);a=c;}return 1/a;};
    const xs=Array.from({length:199},(_,i)=>(i+1)/200);
    const ys=xs.map(x=>u(1-x)/u(x));
    const compute=([lambda])=>{
      const y=u(1-lambda)/u(lambda);
      return {data:[
        {type:"scatter",mode:"lines",x:xs,y:ys,name:"Im τ(λ)",line:{color:"#2563eb"}},
        {type:"scatter",mode:"markers",x:[lambda],y:[y],name:"Wybrany parametr",marker:{size:11,color:"#dc2626"}}
      ],title:"λ = "+lambda.toFixed(3)+"; τ = "+y.toFixed(3)+" i"};
    };
    const initial=compute([.5]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{title:"λ",range:[0,1]},yaxis:{title:"Im τ",rangemode:"tozero"}},controls:[{label:"λ",min:.005,max:.995,step:.005,value:.5}],compute};
  },
  "at_25_vanishing_cycle.html":()=>{
    const angles=Array.from({length:101},(_,i)=>2*Math.PI*i/100);
    // Real projection (Re z, Im z - Im w, Re w) of zw=t in the unit bidisk.
    const compute=([t])=>{
      const radii=Array.from({length:61},(_,i)=>t+(1-t)*i/60);
      const surface=(rs,other=false)=>({type:"surface",x:rs.map(r=>angles.map(a=>other?0:r*Math.cos(a))),y:rs.map(r=>angles.map(a=>(other?-r:t===0?r:r+t/r)*Math.sin(a))),z:rs.map(r=>angles.map(a=>other?r*Math.cos(a):t===0?0:t/r*Math.cos(a))),showscale:false,opacity:.45,colorscale:[[0,"#94a3b8"],[1,"#94a3b8"]]});
      const q=Math.sqrt(t);
      const data=[surface(radii)];
      if(t===0)data.push(surface(radii,true));
      data.push({type:"scatter3d",mode:t===0?"markers":"lines",x:angles.map(a=>q*Math.cos(a)),y:angles.map(a=>2*q*Math.sin(a)),z:angles.map(a=>q*Math.cos(a)),line:{color:"#2563eb",width:7},marker:{color:"#2563eb",size:5},name:"Cykl zanikający"});
      return {data,title:"zw = "+t.toFixed(2)+"; promień w zmiennej z = "+q.toFixed(3)};
    };
    const initial=compute([.25]);
    return {data:initial.data,layout:{title:{text:initial.title},scene:{xaxis:{range:[-1,1],title:"Re z"},yaxis:{range:[-2,2],title:"Im z − Im w"},zaxis:{range:[-1,1],title:"Re w"},aspectmode:"cube",uirevision:"milnor"},margin:{l:0,r:0,b:0,t:55}},controls:[{label:"t",min:0,max:.9,step:.01,value:.25}],compute};
  },
  "at_25_root_monodromy.html":()=>{
    const colors=["#2563eb","#059669","#d97706","#9333ea","#db2777","#64748b"];
    const angles=Array.from({length:121},(_,i)=>2*Math.PI*i/120);
    const compute=([m,deg])=>{
      const a=deg*Math.PI/180;
      const circle=(c)=>({type:"scatter",mode:"lines",x:angles.map(b=>c+Math.cos(b)),y:angles.map(b=>Math.sin(b)),line:{color:"#94a3b8",dash:"dot"},showlegend:false});
      const data=[circle(-1.6),circle(1.6),{type:"scatter",mode:"markers",x:[-1.6+Math.cos(a)],y:[Math.sin(a)],marker:{color:"#dc2626",size:12},name:"t"}];
      for(let j=0;j<m;j++){const b=(a+2*Math.PI*j)/m;data.push({type:"scatter",mode:"markers+text",x:[1.6+Math.cos(b)],y:[Math.sin(b)],text:[String(j)],textposition:"top center",marker:{color:colors[j],size:12},name:"z"+j});}
      return {data,title:"m = "+m+"; kąt = "+deg+"°"+(deg===360?"; j → j+1 (mod m)":"")};
    };
    const initial=compute([3,0]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{range:[-3,3],title:"t (lewo), z (prawo)"},yaxis:{range:[-1.5,1.5],scaleanchor:"x",scaleratio:1},showlegend:false},controls:[{label:"m",min:2,max:6,step:1,value:3},{label:"Kąt",min:0,max:360,step:1,value:0}],compute};
  },
  "at_24_cone_perversity.html":()=>{
    // Projection of the cone in R^4: (r*T(u,v),1-r) -> (r*T_x,r*T_y,1-r+.2*r*T_z).
    const ts=Array.from({length:81},(_,i)=>2*Math.PI*i/80);
    const point=(u,v,r)=>[r*(2+.65*Math.cos(v))*Math.cos(u),r*(2+.65*Math.cos(v))*Math.sin(u),1-r+.13*r*Math.sin(v)];
    const surface=(grid,name,color,opacity)=>({type:"surface",x:grid.map(a=>a.map(p=>p[0])),y:grid.map(a=>a.map(p=>p[1])),z:grid.map(a=>a.map(p=>p[2])),name,opacity,showscale:false,colorscale:[[0,color],[1,color]]});
    const line=(pts,name,color)=>({type:"scatter3d",mode:"lines",x:pts.map(p=>p[0]),y:pts.map(p=>p[1]),z:pts.map(p=>p[2]),name,line:{color,width:6}});
    const base=surface(ts.map(u=>ts.map(v=>point(u,v,.8))),"Przekrój torusowy","#94a3b8",.3);
    const cycle=ts.map(u=>point(u,0,.8));
    const compute=([p])=>{
      const disk=surface(Array.from({length:21},(_,i)=>ts.map(u=>point(u,0,.8*i/20))),"Stożek nad cyklem",p===1?"#059669":"#dc2626",.45);
      return {data:[base,line(cycle,"Cykl z","#2563eb"),disk,{type:"scatter3d",mode:"markers",x:[0],y:[0],z:[1],name:"Wierzchołek v",marker:{color:"#dc2626",size:5}}],title:p===1?"p(3) = 1: stożek dopuszczalny; IH₁ = 0":"p(3) = 0: stożek niedopuszczalny; IH₁ ≅ k²"};
    };
    const initial=compute([0]);
    return {data:initial.data,layout:{title:{text:initial.title,font:{size:13}},scene:{aspectmode:"data",uirevision:"cone-perversity"},margin:{l:0,r:0,b:0,t:55}},controls:[{label:"Perwersyjność p(3)",options:[{"value":0,"label":"0"},{"value":1,"label":"1"}],min:0,max:1,step:1,value:0}],compute};
  },
  "at_21_annulus_field.html":()=>{
    const ts=Array.from({length:241},(_,i)=>2*Math.PI*i/240);
    const circle=(r,name,color,dash="solid")=>({type:"scatter",mode:"lines",x:ts.map(t=>r*Math.cos(t)),y:ts.map(t=>r*Math.sin(t)),name,line:{color,dash}});
    const arrows=(samples,name,color,scale)=>{
      const x=[],y=[];
      for(const [a,b,u,v] of samples){
        const dx=scale*u,dy=scale*v,L=Math.hypot(dx,dy);
        if(L<1e-12)continue;
        const c=a+dx,d=b+dy,h=Math.min(.07,L*.35),q=Math.atan2(dy,dx);
        x.push(a,c,null,c-h*Math.cos(q-.5),c,c-h*Math.cos(q+.5),null);
        y.push(b,d,null,d-h*Math.sin(q-.5),d,d-h*Math.sin(q+.5),null);
      }
      return {type:"scatter",mode:"lines",x,y,name,line:{color,width:2},hoverinfo:"skip"};
    };
    const compute=([lambda])=>{
      const field=[],normals=[];
      for(let j=0;j<24;j++){
        const t=2*Math.PI*j/24,c=Math.cos(t),s=Math.sin(t);
        for(const r of [1,1.25,1.5,1.75,2])field.push([r*c,r*s,(r-1.5)*c-lambda*s,(r-1.5)*s+lambda*c]);
        if(j%3===0)for(const r of [1,2])normals.push([r*c,r*s,(r===1?-1:1)*c,(r===1?-1:1)*s]);
      }
      return {data:[circle(1,"Brzeg wewnętrzny","#64748b"),circle(2,"Brzeg zewnętrzny","#64748b"),arrows(field,"Pole X","#2563eb",.22),arrows(normals,"Normalne zewnętrzne","#059669",.25),lambda===0?circle(1.5,"Okrąg zer","#dc2626","dash"):{type:"scatter",x:[],y:[],showlegend:false}],title:lambda===0?"λ = 0: nieizolowane zera":"λ = "+lambda.toFixed(2)+": brak zer; χ(M) = 0"};
    };
    const initial=compute([1]);
    return {data:initial.data,layout:{title:{text:initial.title},xaxis:{range:[-2.6,2.6]},yaxis:{range:[-2.6,2.6],scaleanchor:"x"},margin:{l:30,r:20,b:30,t:55}},controls:[{label:"Składowa styczna λ",min:-1.5,max:1.5,step:.1,value:1}],compute};
  },
  "at_20_morse_flow.html":()=>{
    const lin=n=>Array.from({length:n},(_,i)=>2*Math.PI*i/(n-1));
    const point=(u,v)=>[(2+.7*Math.cos(v))*Math.cos(u),(2+.7*Math.cos(v))*Math.sin(u),.7*Math.sin(v)];
    const grid=lin(41).map(u=>lin(31).map(v=>point(u,v)));
    const surface={type:"surface",x:grid.map(r=>r.map(p=>p[0])),y:grid.map(r=>r.map(p=>p[1])),z:grid.map(r=>r.map(p=>p[2])),opacity:.25,showscale:false,colorscale:[[0,"#94a3b8"],[1,"#94a3b8"]],showlegend:false};
    const trace=(pts,name,color,mode="lines")=>({type:"scatter3d",mode,x:pts.map(p=>p[0]),y:pts.map(p=>p[1]),z:pts.map(p=>p[2]),name,line:{color,width:5},marker:{color,size:6}});
    // Negative gradient of cos(u)+cos(v) in the induced metric.
    const velocity=([u,v])=>[Math.sin(u)/(2+.7*Math.cos(v))**2,Math.sin(v)/.49];
    const advance=(p,h)=>{const a=velocity(p),b=velocity(p.map((x,i)=>x+h*a[i]/2)),c=velocity(p.map((x,i)=>x+h*b[i]/2)),d=velocity(p.map((x,i)=>x+h*c[i]));return p.map((x,i)=>x+h*(a[i]+2*b[i]+2*c[i]+d[i])/6);};
    const compute=([u,v,time])=>{
      let p=[u*Math.PI/180,v*Math.PI/180];const pts=[point(...p)],n=Math.ceil(time/.025);
      for(let i=0;i<n;i++){p=advance(p,time/n);pts.push(point(...p));}
      return {data:[surface,trace(lin(61).map(t=>point(t,0)),"Niestabilna: v=0","#d97706"),trace(lin(61).map(t=>point(Math.PI,t)),"Stabilna: u=π","#059669"),trace(lin(61).map(t=>point(0,t)),"Niestabilna: u=0","#d97706"),trace(lin(61).map(t=>point(t,Math.PI)),"Stabilna: v=π","#059669"),trace([point(0,0),point(0,Math.PI),point(Math.PI,0),point(Math.PI,Math.PI)],"Punkty krytyczne","#64748b","markers"),trace(pts,"Trajektoria","#2563eb"),trace([pts[pts.length-1]],"Punkt w chwili t","#dc2626","markers")],title:"f(t) = "+(Math.cos(p[0])+Math.cos(p[1])).toFixed(3)};
    };
    const initial=compute([45,60,8]);
    return {data:initial.data,layout:{title:{text:initial.title},scene:{aspectmode:"data",uirevision:"morse-flow"},margin:{l:0,r:0,b:0,t:55}},controls:[{label:"Początkowy u (°)",min:0,max:360,step:5,value:45},{label:"Początkowy v (°)",min:0,max:360,step:5,value:60},{label:"Czas przepływu",min:0,max:20,step:.5,value:8}],compute};
  }
};
