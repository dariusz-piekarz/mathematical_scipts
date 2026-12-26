/* Canonical AM II figure definitions. No code from TeX is executed. */
(function(root){
  "use strict";
  const lin=(a,b,n)=>Array.from({length:n},(_,i)=>a+(b-a)*i/(n-1));
  const grid=(x,y,f)=>y.map(v=>x.map(u=>f(u,v)));
  const surface=(x,y,z,extra={})=>({type:"surface",x,y,z,showscale:false,colorscale:"Viridis",...extra});
  const line=(x,y,z,name,color)=>({type:"scatter3d",mode:"lines",x,y,z,name,line:{color,width:5}});
  const axis=title=>({title,showbackground:true,backgroundcolor:"#f5f6f7",gridcolor:"#d5dbe0",zerolinecolor:"#b0b8bf",showspikes:false});
  const scene=(x="x",y="y",z="z")=>({xaxis:axis(x),yaxis:axis(y),zaxis:axis(z),aspectmode:"auto"});
  const base=(data,title,layout={})=>({data,layout:{title:{text:title,font:{size:16}},autosize:true,margin:{l:0,r:0,b:0,t:55},scene:scene(),...layout}});
  const sumPlot=(riemann)=>{
      const tri=[[0,2,1],[0,3,2],[4,5,6],[4,6,7],[0,1,5],[0,5,4],[1,2,6],[1,6,5],[2,3,7],[2,7,6],[3,0,4],[3,4,7]];
      const edges=[[0,1],[1,2],[2,3],[3,0],[4,5],[5,6],[6,7],[7,4],[0,4],[1,5],[2,6],[3,7]];
      const f=(x,y)=>(1+x+y)/3,t=lin(0,1,31);
      const compute=([n,q=.35])=>{
        const data=[],marks=[[],[],[]];let L=0,U=0,S=0;
        const box=(x,y,X,Y,l,h,color,opacity,name,legend)=>{
          const v=[[x,y,l],[X,y,l],[X,Y,l],[x,Y,l],[x,y,h],[X,y,h],[X,Y,h],[x,Y,h]];
          if(name!=="Suma górna")data.push({type:"mesh3d",x:v.map(p=>p[0]),y:v.map(p=>p[1]),z:v.map(p=>p[2]),i:tri.map(p=>p[0]),j:tri.map(p=>p[1]),k:tri.map(p=>p[2]),color,opacity,flatshading:true,name,showlegend:legend});
          const e=edges.flatMap(([i,j])=>[v[i],v[j],[null,null,null]]);
          data.push({type:"scatter3d",mode:"lines",x:e.map(p=>p[0]),y:e.map(p=>p[1]),z:e.map(p=>p[2]),line:{color,width:2},showlegend:false,hoverinfo:"skip"});
        };
        for(let i=0;i<n;i++)for(let j=0;j<n;j++){
          const x=i/n,y=j/n,X=(i+1)/n,Y=(j+1)/n,l=f(x,y),h=f(X,Y),u=x+q/n,v=y+q/n,m=f(u,v),first=i===0&&j===0;
          L+=l/n**2;U+=h/n**2;S+=m/n**2;
          if(riemann){box(x,y,X,Y,0,m,"#397db5",.65,"Suma Riemanna",first);marks[0].push(u);marks[1].push(v);marks[2].push(m);}
          else{box(x,y,X,Y,0,l,"#397db5",.8,"Suma dolna",first);box(x,y,X,Y,0,h,"#d97706",.22,"Suma górna",first);}
        }
        data.push(surface(t,t,grid(t,t,f),{colorscale:[[0,"#16834b"],[1,"#16834b"]],opacity:.48,name:"Wykres funkcji",showlegend:true}));
        if(riemann)data.push({type:"scatter3d",mode:"markers",x:marks[0],y:marks[1],z:marks[2],marker:{color:"#b91c1c",size:4},name:"Punkty pośrednie"});
        return {data,title:(riemann?"Suma Riemanna":"Sumy Darboux")+" · n = "+n+"<br><sup>"+(riemann?"Suma = "+S.toFixed(4):"Dolna = "+L.toFixed(4)+" · górna = "+U.toFixed(4))+"<br>Całka = 0.6667</sup>"};
      };
      const result=base(compute([2,.5]).data,compute([2,.5]).title,{scene:{...scene("x","y","z"),aspectmode:"data",uirevision:"sums",xaxis:{...axis("x"),range:[0,1]},yaxis:{...axis("y"),range:[0,1]},zaxis:{...axis("z"),range:[0,1.05]}}});
      result.layout.title={...result.layout.title,y:.99,yanchor:"top"};result.layout.margin={...result.layout.margin,t:85};
      result.controls=[{label:"Liczba podziałów n",min:2,max:5,step:1,value:2}];if(riemann)result.controls.push({label:"Położenie punktu pośredniego",min:0,max:1,step:.05,value:.5});result.compute=compute;return result;
    };
    const figures={
    "am2_29_lebesgue.html":()=>{
      const t=lin(0,1,31), f=(x,y)=>(1+x+y)/3;
      const palette=["#2563eb","#0891b2","#059669","#65a30d","#ca8a04","#ea580c","#9333ea","#be185d"];
      const clip=(p,c,sign)=>{
        const out=[];for(let i=0;i<p.length;i++){
          const a=p[i],b=p[(i+1)%p.length],u=sign*(a[0]+a[1]-c),v=sign*(b[0]+b[1]-c);
          if(u>=0)out.push(a);
          if((u>=0)!==(v>=0)){const k=u/(u-v);out.push(a.map((x,j)=>x+k*(b[j]-x)));}
        }return out.filter((a,i)=>i===0||Math.hypot(a[0]-out[i-1][0],a[1]-out[i-1][1])>1e-10);
      };
      const compute=([m])=>{
        const data=[];let sum=0;const n=2**m;
        for(let j=0;j<n;j++){
          let p=clip(clip([[0,0],[1,0],[1,1],[0,1]],2*j/n,1),2*(j+1)/n,-1);
          if(p.length>2&&Math.hypot(p[0][0]-p.at(-1)[0],p[0][1]-p.at(-1)[1])<1e-10)p.pop();
          const k=p.length,h=(1+2*j/n)/3;
          const area=Math.abs(p.reduce((a,v,i)=>a+v[0]*p[(i+1)%k][1]-v[1]*p[(i+1)%k][0],0))/2;sum+=h*area;
          const v=[...p.map(a=>[...a,0]),...p.map(a=>[...a,h])],faces=[];
          for(let i=1;i<k-1;i++)faces.push([0,i+1,i],[k,k+i,k+i+1]);
          for(let i=0;i<k;i++){const b=(i+1)%k;faces.push([i,b,k+b],[i,k+b,k+i]);}
          data.push({type:"mesh3d",x:v.map(a=>a[0]),y:v.map(a=>a[1]),z:v.map(a=>a[2]),i:faces.map(a=>a[0]),j:faces.map(a=>a[1]),k:faces.map(a=>a[2]),color:palette[j%palette.length],opacity:.78,flatshading:true,name:"Poziom "+(j+1),hovertemplate:"Wysokość "+h.toFixed(4)+"<br>Pole "+area.toFixed(4)+"<extra></extra>"});
        }
        data.push(surface(t,t,grid(t,t,f),{colorscale:[[0,"#374151"],[1,"#374151"]],opacity:.35,name:"Wykres funkcji",showlegend:true}));
        return {data,title:"Przedziały: "+n+"<br><sup>Całka funkcji prostej = "+sum.toFixed(4)+"<br>Całka = 0.6667</sup>"};
      };
      const initial=compute([2]),result=base(initial.data,initial.title,{scene:{...scene(),aspectmode:"data",uirevision:"lebesgue",zaxis:{...axis("z"),range:[0,1.05]}}});
      result.layout.title={...result.layout.title,y:.99,yanchor:"top"};result.layout.margin={...result.layout.margin,t:85};
      result.controls=[{label:"Zagęszczenie podziału (2^m)",min:1,max:4,step:1,value:2}];result.compute=compute;return result;
    },

    "am2_01_norm_balls.html":()=>{
      const a=lin(0,Math.PI,61),t=lin(0,2*Math.PI,121);
      // Exact planar faces; show only geometric edges, never face diagonals.
      const oct=[[-1,0,0],[1,0,0],[0,-1,0],[0,1,0],[0,0,-1],[0,0,1]],octFaces=[[0,4,2],[0,2,5],[0,3,4],[0,5,3],[1,2,4],[1,5,2],[1,4,3],[1,3,5]],octEdges=[[0,2],[0,3],[0,4],[0,5],[1,2],[1,3],[1,4],[1,5],[2,4],[2,5],[3,4],[3,5]];
      const cube=[[-1,-1,-1],[-1,-1,1],[-1,1,-1],[-1,1,1],[1,-1,-1],[1,-1,1],[1,1,-1],[1,1,1]],cubeFaces=[[0,1,3],[0,3,2],[4,6,7],[4,7,5],[0,4,5],[0,5,1],[2,3,7],[2,7,6],[0,2,6],[0,6,4],[1,5,7],[1,7,3]],cubeEdges=[[0,1],[0,2],[0,4],[1,3],[1,5],[2,3],[2,6],[3,7],[4,5],[4,6],[5,7],[6,7]];
      const poly=(v,f,e,sc,name)=>{
        const coord=k=>v.map(p=>p[k]),idx=k=>f.map(p=>p[k]),edgeCoord=k=>e.flatMap(([a,b])=>[v[a][k],v[b][k],null]);
        return [{type:"mesh3d",scene:sc,name,x:coord(0),y:coord(1),z:coord(2),i:idx(0),j:idx(1),k:idx(2),intensity:coord(2),colorscale:"Viridis",cmin:-1,cmax:1,flatshading:true,showscale:false,showlegend:false},
          {type:"scatter3d",scene:sc,mode:"lines",x:edgeCoord(0),y:edgeCoord(1),z:edgeCoord(2),line:{color:"#222222",width:5},hoverinfo:"skip",showlegend:false}];
      };
      const coord=k=>a.map(v=>t.map(u=>[Math.sin(v)*Math.cos(u),Math.sin(v)*Math.sin(u),Math.cos(v)][k]));
      const data=[...poly(oct,octFaces,octEdges,"scene","l1"),
        surface(coord(0),coord(1),coord(2),{scene:"scene2",name:"l2",cmin:-1,cmax:1,showlegend:false}),
        ...poly(cube,cubeFaces,cubeEdges,"scene3","l∞")];
      const layout={};
      for(let i=0;i<3;i++)layout[i?"scene"+(i+1):"scene"]={domain:{x:[i/3,(i+1)/3],y:[0,1]},aspectmode:"cube",...Object.fromEntries(["x","y","z"].map(k=>[k+"axis",{...axis(k),range:[-1.1,1.1]}]))};
      return base(data,"Brzegi kul jednostkowych",layout);
    },
    "am2_08_peaks.html":()=>{
      const colors=["#440154","#443983","#31688E","#21918C","#35B779","#90D743","#B8DE29"],indices=[1,2,3,5,8,13,20];
      const data=Array.from({length:20},(_,i)=>{
        const n=i+1,x=[...new Set([0,1/n,Math.min(1,2/n),1])].sort((a,b)=>a-b);
        const j=indices.reduce((best,k,j)=>Math.abs(k-n)<Math.abs(indices[best]-n)?j:best,0);
        return line(x,x.map(()=>n),x.map(v=>Math.max(1-n*Math.abs(v-1/n),0)),"n="+n,colors[j]);
      });
      data.push({type:"scatter3d",mode:"markers",x:lin(1,20,20).map(n=>1/n),y:lin(1,20,20),z:Array(20).fill(1),name:"maksima",marker:{size:4,color:"#c87900"}});
      return base(data,"Wędrujące maksima",{scene:scene("x","n","gₙ(x)")});
    },
    "am2_09_sums.html":()=>{
      const x=lin(0,1,501),indices=[1,2,4,8,16,32,64],colors=["#440154","#443983","#31688E","#21918C","#35B779","#90D743","#B8DE29"];
      const axes=scene("x","N (log₂)","Sₙ(x)");
      axes.yaxis={...axes.yaxis,type:"log",tickmode:"array",tickvals:indices,ticktext:indices.map(String)};
      const data=indices.map((n,i)=>line(x,x.map(()=>n),x.map(v=>v-v**(n+1)),"N="+n,colors[i]));
      data.push({type:"scatter3d",mode:"markers",x:indices.map(()=>1),y:indices,z:indices.map(()=>0),marker:{size:3,color:colors},name:"S_N(1)=0",showlegend:false});
      return base(data,"Sumy częściowe",{scene:axes});
    },
    "am2_11_paths.html":()=>{
      const x=lin(.025,.75,81),c=lin(-2,2,81),t=lin(.001,.75,201);
      const f=surface(grid(x,c,u=>u),grid(x,c,(u,v)=>v*u*u),grid(x,c,(u,v)=>v/(1+v*v)),{opacity:.65,cmin:-.5,cmax:.5});
      const origin={type:"scatter3d",mode:"markers",x:[0],y:[0],z:[0],name:"f(0,0)=0"};
      const result=base([f,origin],"Granice wzdłuż krzywych",{scene:{...scene(),uirevision:"paths",zaxis:{...axis("f(x,y)"),range:[-.6,.6]}}});
      result.controls=[{label:"Parametr c w y = cx²",min:-2,max:2,step:.05,value:1}];
      result.compute=([a])=>{
        const z=a/(1+a*a);
        return {data:[f,origin,line(t,t.map(u=>a*u*u),t.map(()=>z),"y = cx²","red"),{type:"scatter3d",mode:"markers",x:[0],y:[0],z:[z],marker:{symbol:"circle-open",size:6,color:"red"},name:"Granica"}],title:"Granica wzdłuż y = "+a.toFixed(2)+"x²: "+z.toFixed(4)};
      };
      return result;
    },
    "am2_12_direction.html":()=>{
      const x=lin(-2,2,81),t=lin(-1,1,201);
      const data=[surface(x,x,grid(x,x,(a,b)=>a*a+2*b*b+a+b),{opacity:.55})];
      const result=base(data,"Pochodna kierunkowa",{scene:{...scene(),uirevision:"direction",domain:{x:[0,.58],y:[0,1]}},xaxis:{domain:[.65,1],title:"t",range:[-1,1]},yaxis:{title:"g(t)",range:[-4,12]},margin:{l:30,r:20,b:30,t:55}});
      result.controls=[{label:"Kąt (°)",min:0,max:360,step:5,value:45}];
      result.compute=([a])=>{
        const u=Math.cos(a*Math.PI/180),v=Math.sin(a*Math.PI/180),d=u+v;
        const X=t.map(q=>u*q),Y=t.map(q=>v*q),Z=t.map(q=>(u*u+2*v*v)*q*q+d*q),T=t.map(q=>d*q);
        return {data:[data[0],line(X,Y,Z,"przekrój","black"),line(X,Y,T,"styczna","red"),line([0,u,null,.82*u-.09*v,u,.82*u+.09*v],[0,v,null,.82*v+.09*u,v,.82*v-.09*u],[0,0,null,0,0,0],"wektor jednostkowy","blue"),{type:"scatter",x:t,y:Z,name:"g(t)",line:{color:"black"}},{type:"scatter",x:t,y:T,name:"styczna",line:{color:"red"}}],title:"Pochodna kierunkowa = "+d.toFixed(4)};
      };
      return result;
    },
    "am2_15_tangent_plane.html":()=>{
      const x=lin(-2,2,61),f=surface(x,x,grid(x,x,(u,v)=>u*u+2*v*v),{opacity:.8});
      const result=base([f],"Płaszczyzna styczna",{scene:{...scene(),uirevision:"tangent"}});
      result.controls=[{label:"a",min:-1,max:1,step:.1,value:0},{label:"b",min:-1,max:1,step:.1,value:0}];
      result.compute=([a,b])=>({data:[f,surface(x,x,grid(x,x,(u,v)=>2*a*u+4*b*v-a*a-2*b*b),{colorscale:"Oranges",opacity:.55}),{type:"scatter3d",mode:"markers",x:[a],y:[b],z:[a*a+2*b*b],marker:{color:"red",size:6}}],title:"Gradient = ("+(2*a).toFixed(2)+", "+(4*b).toFixed(2)+")"});
      return result;
    },
    "am2_40_divcurl.html":()=>{
      const compute=([a,b])=>{
        const X=[],Y=[];
        for(let x=-2;x<=2;x+=.5)for(let y=-2;y<=2;y+=.5){
          const u=.065*(a*x-b*y),v=.065*(b*x+a*y);
          if(Math.hypot(u,v)<1e-10)continue;
          X.push(x,x+u,null,x+u-.28*u+.18*v,x+u,x+u-.28*u-.18*v,null);
          Y.push(y,y+v,null,y+v-.28*v-.18*u,y+v,y+v-.28*v+.18*u,null);
        }
        const t=lin(0,2*Math.PI,121);
        return {data:[{type:"scatter",mode:"lines",x:X,y:Y,line:{color:"#2563eb",width:2},name:"F"},{type:"scatter",mode:"lines",x:t.map(Math.cos),y:t.map(Math.sin),line:{color:"#d97706",width:2},name:"Okrąg jednostkowy"}],title:"div F = "+(2*a).toFixed(2)+" | rot F = "+(2*b).toFixed(2)};
      };
      const initial=compute([1,0]),result={data:initial.data,layout:{title:{text:initial.title,font:{size:16}},autosize:true,margin:{l:45,r:20,b:55,t:55},xaxis:{range:[-2.6,2.6],title:"x"},yaxis:{range:[-2.6,2.6],title:"y",scaleanchor:"x"},legend:{orientation:"h",y:-.15},uirevision:"divcurl"}};
      result.controls=[{label:"Część radialna a",min:-2,max:2,step:.25,value:1},{label:"Część wirowa b",min:-2,max:2,step:.25,value:0}];result.compute=compute;return result;
    },
    "am2_40_green.html":()=>{
      const t=lin(0,2*Math.PI,161);
      const compute=([angle])=>{
        const a=1.5,b=1,h=angle*Math.PI/180,C=Math.cos(h),S=Math.sin(h);
        const data=[{type:"scatter",mode:"lines",x:t.map(v=>a*Math.cos(v)),y:t.map(v=>b*Math.sin(v)),fill:"toself",fillcolor:"rgba(8,145,178,.18)",line:{color:"#0891b2",width:3},name:"Obszar D"}];
        const arrows=(pts,color,name)=>{
          const x=[],y=[];
          for(const [u,v,p,q] of pts){const h=Math.atan2(q,p),c=u+p,d=v+q;
            x.push(u,c,null,c-.06*Math.cos(h-.5),c,c-.06*Math.cos(h+.5),null);
            y.push(v,d,null,d-.06*Math.sin(h-.5),d,d-.06*Math.sin(h+.5),null);}
          return {type:"scatter",mode:"lines",x,y,line:{color,width:2},name};
        };
        const field=[],boundary=[];
        for(let i=-4;i<=4;i++)for(let j=-4;j<=4;j++){const x=i*.4,y=j*.4;if((x/a)**2+(y/b)**2<1&&(i||j))field.push([x,y,.15*(-C*y-S*x),.15*(-S*y+C*x)]);}
        for(let k=0;k<12;k++){const v=k*Math.PI/6,x=a*Math.cos(v),y=b*Math.sin(v),u=-a*Math.sin(v),w=b*Math.cos(v),d=Math.hypot(u,w);boundary.push([x,y,.23*u/d,.23*w/d]);}
        data.push(arrows(field,"#2563eb","Pole F"),arrows(boundary,"#d97706","Orientacja brzegu"));
        const curl=Math.abs(C)<1e-12?0:C;
        return {data,title:"rot F = "+curl.toFixed(3)+" | całka po brzegu = "+(Math.PI*a*b*curl).toFixed(5)};
      };
      const initial=compute([0]),result={data:initial.data,layout:{title:{text:initial.title,font:{size:16}},autosize:true,margin:{l:45,r:20,b:45,t:65},xaxis:{range:[-2.4,2.4],title:"x",constrain:"domain"},yaxis:{range:[-2.4,2.4],title:"y",scaleanchor:"x",scaleratio:1,constrain:"domain"},showlegend:true,legend:{orientation:"h",y:-.15},uirevision:"green"}};
      result.controls=[{label:"Obrót pola (°)",min:0,max:360,step:5,value:0}];result.compute=compute;return result;
    },
    "am2_40_gauss.html":()=>{
      const t=lin(0,Math.PI,41),p=lin(0,2*Math.PI,81);
      const X=t.map(a=>p.map(b=>Math.sin(a)*Math.cos(b))),Y=t.map(a=>p.map(b=>Math.sin(a)*Math.sin(b))),Z=t.map(a=>p.map(()=>Math.cos(a)));
      const compute=([shift])=>{
        const data=[{type:"surface",x:X,y:Y,z:Z,opacity:.27,colorscale:"Blues",showscale:false,name:"Sfera"}];
        const boundary=[];
        for(const a of [Math.PI/6,Math.PI/3,Math.PI/2,2*Math.PI/3,5*Math.PI/6])for(let k=0;k<8;k++){const b=k*Math.PI/4;boundary.push([Math.sin(a)*Math.cos(b),Math.sin(a)*Math.sin(b),Math.cos(a)]);}
        const cone=(name,color,P)=>({type:"cone",name,x:P.map(p=>shift*p[0]),y:P.map(p=>shift*p[1]),z:P.map(p=>shift*p[2]),u:P.map(p=>p[0]),v:P.map(p=>p[1]),w:P.map(p=>p[2]),anchor:"tail",sizemode:"absolute",sizeref:.25,colorscale:[[0,color],[1,color]],showscale:false,showlegend:true});
        data.push(cone("Wektory promieniowe","#2563eb",boundary));
        return {data,title:"F(p) = p | strumień przez sferę = "+(4*Math.PI).toFixed(5)};
      };
      const initial=compute([0]),result=base(initial.data,initial.title,{scene:{...scene(),aspectmode:"cube",uirevision:"gauss",xaxis:{...axis("x"),range:[-1.8,1.8]},yaxis:{...axis("y"),range:[-1.8,1.8]},zaxis:{...axis("z"),range:[-1.8,1.8]}},showlegend:true});
      result.controls=[{label:"Odległość od środka",min:0,max:1.4,step:.05,value:0}];result.compute=compute;return result;
    },
    "am2_40_stokes.html":()=>{
      const t=lin(0,2*Math.PI,81),r=lin(0,Math.PI/2,41),c=Math.cos(Math.PI/6),d=Math.sin(Math.PI/6),rho=Math.PI/4;
      const rotate=(x,y,z)=>[c*x+d*z,y,c*z-d*x];
      const P=lin(0,rho,41).map(v=>t.map(a=>rotate(Math.sin(v)*Math.cos(a),Math.sin(v)*Math.sin(a),Math.cos(v))));
      const B=t.map(a=>rotate(Math.sin(rho)*Math.cos(a),Math.sin(rho)*Math.sin(a),Math.cos(rho)));
      const compute=([angle])=>{
        const a=angle*Math.PI/180,F=[Math.sin(a),0,Math.cos(a)];
        const data=[{type:"surface",x:P.map(row=>row.map(p=>p[0])),y:P.map(row=>row.map(p=>p[1])),z:P.map(row=>row.map(p=>p[2])),opacity:.55,colorscale:[[0,"#0891b2"],[1,"#0891b2"]],showscale:false,name:"Półsfera"},
          line(B.map(p=>p[0]),B.map(p=>p[1]),B.map(p=>p[2]),"Brzeg","#334155")];
        const cone=(name,color,pts,vec)=>({type:"cone",name,x:pts.map(p=>p[0]),y:pts.map(p=>p[1]),z:pts.map(p=>p[2]),u:vec.map(p=>p[0]),v:vec.map(p=>p[1]),w:vec.map(p=>p[2]),anchor:"tail",sizemode:"absolute",sizeref:.22,colorscale:[[0,color],[1,color]],showscale:false,showlegend:true});
        const Q=[],T=[],N=[];
        for(let k=0;k<12;k++){const a=k*Math.PI/6;Q.push(rotate(Math.sin(rho)*Math.cos(a),Math.sin(rho)*Math.sin(a),Math.cos(rho)));T.push(rotate(-Math.sin(a),Math.cos(a),0));}
        for(const v of [.2,.45,.7])for(let k=0;k<8;k++){const a=k*Math.PI/4;N.push(rotate(Math.sin(v)*Math.cos(a),Math.sin(v)*Math.sin(a),Math.cos(v)));}
        data.push(cone("Orientacja brzegu","#d97706",Q,T),cone("Normalna","#059669",N,N),cone("rot F","#2563eb",N,N.map(()=>F)));
        data.push({type:"surface",x:r.map(v=>t.map(a=>Math.sin(v)*Math.cos(a))),y:r.map(v=>t.map(a=>Math.sin(v)*Math.sin(a))),z:r.map(v=>t.map(()=>Math.cos(v))),opacity:.16,colorscale:"Greys",showscale:false,name:"Półsfera jednostkowa"});
        return {data,title:"Całka po brzegu = strumień rotacji = "+(Math.PI*Math.sin(rho)**2*(d*F[0]+c*F[2])).toFixed(5)};
      };
      const initial=compute([0]),result=base(initial.data,initial.title,{scene:{...scene(),aspectmode:"cube",uirevision:"stokes",xaxis:{...axis("x"),range:[-1.4,1.4]},yaxis:{...axis("y"),range:[-1.4,1.4]},zaxis:{...axis("z"),range:[-1.4,1.4]}},showlegend:true});
      result.controls=[{label:"Kąt wektora rotacji (°)",min:0,max:360,step:5,value:0}];result.compute=compute;return result;
    },
    "am2_39_flux.html":()=>{
      const t=lin(0,1,41),f=(x,y)=>x*x+y*y;
      const compute=([angle,orientation])=>{
        const a=angle*Math.PI/180,sign=orientation===0?1:-1,F=[Math.sin(a),0,Math.cos(a)];
        const normal=(x,y)=>{const d=Math.hypot(1,2*x,2*y);return [-2*x*sign/d,-2*y*sign/d,sign/d];};
        const dot=(u,v)=>u.reduce((s,x,i)=>s+x*v[i],0);
        const density=grid(t,t,(x,y)=>dot(F,normal(x,y)));
        const data=[surface(t,t,grid(t,t,f),{surfacecolor:density,colorscale:[[0,"#b91c1c"],[.5,"#f8fafc"],[1,"#15803d"]],cmin:-1,cmax:1,showscale:true,colorbar:{title:"F·ν"},opacity:.8})];
        const vectors=(name,color,fn,shift=0)=>{
          const x=[],y=[],z=[],u=[],v=[],w=[];
          for(const p of [.15,.5,.85])for(const q of [.15,.5,.85]){
            const d=fn(p,q);x.push(p);y.push(q+shift);z.push(f(p,q)+.025);u.push(d[0]);v.push(d[1]);w.push(d[2]);
          }
          return {type:"cone",x,y,z,u,v,w,anchor:"tail",sizemode:"absolute",sizeref:.22,colorscale:[[0,color],[1,color]],showscale:false,name,showlegend:true};
        };
        data.push(vectors("Pole F","#2563eb",()=>F),vectors("Normalna ν","#d97706",normal,.025));
        const flux=sign*(F[2]-F[0]);
        return {data,title:"Strumień = "+(Math.abs(flux)<1e-12?0:flux).toFixed(5)+" | orientacja: "+(sign===1?"w górę":"w dół")};
      };
      const initial=compute([0,0]),result=base(initial.data,initial.title,{scene:{...scene(),aspectmode:"data",uirevision:"flux"},showlegend:true});
      result.controls=[{label:"Kąt pola (°)",min:0,max:360,step:5,value:0},{label:"Orientacja",options:[{"value":0,"label":"W górę"},{"value":1,"label":"W dół"}],min:0,max:1,step:1,value:0}];result.compute=compute;return result;
    },
    "am2_39_circulation.html":()=>{
      const t=lin(0,2*Math.PI,161);
      const compute=([orientation])=>{
        const sign=orientation===0?1:-1,data=[{type:"scatter",mode:"lines",x:t.map(Math.cos),y:t.map(Math.sin),line:{color:"#334155",width:2},name:"Okrąg"}];
        const arrows=(points,color,name)=>{
          const x=[],y=[];
          for(const [u,v,p,q] of points){
            const h=Math.atan2(q,p),a=u+p,b=v+q;
            x.push(u,a,null,a-.08*Math.cos(h-.5),a,a-.08*Math.cos(h+.5),null);
            y.push(v,b,null,b-.08*Math.sin(h-.5),b,b-.08*Math.sin(h+.5),null);
          }
          return {type:"scatter",mode:"lines",x,y,line:{color,width:2},name};
        };
        const field=[],tangent=[],projection=[];
        for(let i=-2;i<=2;i++)for(let j=-2;j<=2;j++)if(i||j)field.push([i*.6,j*.6,-j*.12,i*.12]);
        for(let k=0;k<8;k++){const a=k*Math.PI/4,u=Math.cos(a),v=Math.sin(a);
          tangent.push([u,v,-sign*.32*v,sign*.32*u]);
          projection.push([1.08*u,1.08*v,-.23*v,.23*u]);
        }
        data.push(arrows(field,"#94a3b8","Pole F"),arrows(tangent,sign===1?"#059669":"#dc2626","Styczna T"),arrows(projection,"#d97706","Rzut (F·T)T"));
        return {data,title:"F·T = "+sign+" | całka = "+(sign*2*Math.PI).toFixed(5)};
      };
      const initial=compute([0]),result=base(initial.data,initial.title,{xaxis:{range:[-1.65,1.65]},yaxis:{range:[-1.65,1.65],scaleanchor:"x",scaleratio:1},showlegend:true});
      result.controls=[{label:"Orientacja",options:[{"value":0,"label":"Dodatnia"},{"value":1,"label":"Ujemna"}],min:0,max:1,step:1,value:0}];result.compute=compute;return result;
    },
    "am2_36_curtain.html":()=>{
      const t=lin(0,Math.PI,161),h=t=>1+.4*Math.sin(t);
      const compute=([n])=>{
        const x=[],y=[],z=[],I=[],J=[],K=[],colors=[];
        let sum=0;
        for(let i=0;i<n;i++){
          const a=i*Math.PI/n,b=(i+1)*Math.PI/n,c=h((a+b)/2),k=x.length;
          for(const [u,v] of [[a,0],[b,0],[b,c],[a,c]]){x.push(Math.cos(u));y.push(Math.sin(u));z.push(v);}
          I.push(k,k);J.push(k+1,k+2);K.push(k+2,k+3);
          colors.push(...Array(2).fill(i%2?"#2563eb":"#0891b2"));
          sum+=2*Math.sin(Math.PI/(2*n))*c;
        }
        const data=[{type:"surface",x:[t.map(Math.cos),t.map(Math.cos)],y:[t.map(Math.sin),t.map(Math.sin)],z:[t.map(()=>0),t.map(h)],opacity:.25,colorscale:"Greys",showscale:false,name:"Kurtyna"},
          {type:"mesh3d",x,y,z,i:I,j:J,k:K,facecolor:colors,flatshading:true,opacity:.85,name:"Prostokąty"},
          line(t.map(Math.cos),t.map(Math.sin),t.map(()=>0),"Krzywa","#334155"),
          line(t.map(Math.cos),t.map(Math.sin),t.map(h),"Wysokość","#d97706")];
        return {data,title:"Sₙ = "+sum.toFixed(5)+" | całka = "+(Math.PI+.8).toFixed(5)+" | błąd = "+Math.abs(sum-Math.PI-.8).toFixed(5)};
      };
      const initial=compute([6]),result=base(initial.data,initial.title,{scene:{...scene(),aspectmode:"data",uirevision:"curtain",zaxis:{...axis("z"),range:[0,1.5]}}});
      result.controls=[{label:"Liczba podziałów n",min:2,max:40,step:1,value:6}];result.compute=compute;return result;
    },
    "am2_37_density.html":()=>{
      const t=lin(0,1,41),f=(x,y)=>x*x+y*y;
      const compute=([n])=>{
        const x=[],y=[],z=[],I=[],J=[],K=[],intensity=[];
        let mass=0,area=0,ref=0;
        for(let i=0;i<n;i++)for(let j=0;j<n;j++){
          const u=(i+.5)/n,v=(j+.5)/n,h=1+f(u,v),d=Math.hypot(1,2*u,2*v)/n**2,k=x.length;
          mass+=h*d;area+=d;
          for(const [p,q] of [[i/n,j/n],[(i+1)/n,j/n],[(i+1)/n,(j+1)/n],[i/n,(j+1)/n]]){
            x.push(p);y.push(q);z.push(f(u,v)+2*u*(p-u)+2*v*(q-v));intensity.push(h);
          }
          I.push(k,k);J.push(k+1,k+2);K.push(k+2,k+3);
        }
        const N=256;
        for(let i=0;i<N;i++)for(let j=0;j<N;j++){const u=(i+.5)/N,v=(j+.5)/N;ref+=(1+f(u,v))*Math.hypot(1,2*u,2*v)/N**2;}
        return {data:[surface(t,t,grid(t,t,f),{opacity:.15,colorscale:"Greys",showscale:false}),{type:"mesh3d",x,y,z,i:I,j:J,k:K,intensity,colorscale:"Viridis",cmin:1,cmax:3,showscale:true,colorbar:{title:"Gęstość"},flatshading:true,name:"Fragmenty ważone"}],title:"Masa ≈ "+mass.toFixed(5)+" | pole ≈ "+area.toFixed(5)+" | błąd masy ≈ "+Math.abs(ref-mass).toFixed(5)};
      };
      const initial=compute([4]),result=base(initial.data,initial.title,{scene:{...scene(),aspectmode:"data",uirevision:"density",zaxis:{...axis("z"),range:[-.3,2.1]}}});
      result.controls=[{label:"Podział n",min:2,max:20,step:1,value:4}];result.compute=compute;return result;
    },
    "am2_37_surface_projection.html":()=>{
      const t=lin(0,1,41);
      const compute=([n])=>{
        const a=1;
        const f=(x,y)=>a*(x*x+y*y),J=(x,y)=>Math.hypot(1,2*a*x,2*a*y);
        const x=[],y=[],z=[],I=[],K=[],L=[],colors=[],gx=[],gy=[],gz=[];
        let sum=0,exact=0;
        for(let i=0;i<n;i++)for(let j=0;j<n;j++){
          const u=(i+.5)/n,v=(j+.5)/n,h=J(u,v),k=x.length;
          sum+=h/n**2;
          for(const [p,q] of [[i/n,j/n],[(i+1)/n,j/n],[(i+1)/n,(j+1)/n],[i/n,(j+1)/n]]){
            x.push(p);y.push(q);z.push(f(u,v)+2*a*(u*(p-u)+v*(q-v)));
          }
          I.push(k,k);K.push(k+1,k+2);L.push(k+2,k+3);
          colors.push(...Array(2).fill(i===0&&j===0?"#d97706":(i+j)%2?"#2563eb":"#0891b2"));
        }
        for(let i=0;i<=n;i++){gx.push(i/n,i/n,null,0,1,null);gy.push(0,1,null,i/n,i/n,null);gz.push(0,0,null,0,0,null);}
        // Composite midpoint reference, independently of the displayed partition.
        const N=256;
        for(let i=0;i<N;i++)for(let j=0;j<N;j++)exact+=J((i+.5)/N,(j+.5)/N)/N**2;
        const data=[surface(t,t,grid(t,t,f),{opacity:.24,colorscale:"Greys",name:"Paraboloida",showlegend:true}),
          {...line(gx,gy,gz,"Podział rzutu","#64748b"),showlegend:true},
          {type:"mesh3d",x,y,z,i:I,j:K,k:L,facecolor:colors,flatshading:true,opacity:.88,name:"Fragmenty styczne",showlegend:true},
          {...line([0,1/n,1/n,0,0],[0,0,1/n,1/n,0],[0,0,0,0,0],"Wyróżniony rzut","#d97706"),showlegend:true,line:{color:"#d97706",width:6}}];
        return {data,title:"Sₙ = "+sum.toFixed(5)+" | pole ≈ "+exact.toFixed(5)+" | błąd ≈ "+Math.abs(exact-sum).toFixed(5)};
      };
      const initial=compute([4]),result=base(initial.data,initial.title,{scene:{...scene(),aspectmode:"data",uirevision:"projection",zaxis:{...axis("z"),range:[-.3,2.1]}}});
      result.controls=[{label:"Podział n",min:2,max:20,step:1,value:4}];
      result.compute=compute;return result;
    },
    "am2_13_frechet.html":()=>{
      const x=lin(-1,1,161),data=[surface(x,x,grid(x,x,(u,v)=>u===0&&v===0?null:Math.abs(u**3*v)/((u**4+v*v)*Math.hypot(u,v))),{connectgaps:false,colorscale:"Viridis"})];
      for(const t of [lin(-1,-.001,301),lin(.001,1,301)])data.push(line(t,t.map(v=>v*v),t.map(v=>1/(2*Math.sqrt(1+v*v))),"y=x²","red"));
      return base(data,"Iloraz błędu Frécheta",{scene:scene("x","y","|f(x,y)|/‖(x,y)‖")});
    },
    "am2_14_remainder.html":()=>{
      const x=lin(-1,1,81);
      return base([surface(x,x,grid(x,x,(u,v)=>u*u+2*v*v),{name:"reszta",showlegend:true,opacity:.65,colorscale:"Viridis",cmin:0,cmax:4}),surface(x,x,grid(x,x,(u,v)=>2*(u*u+v*v)),{name:"ograniczenie",showlegend:true,opacity:.65,colorscale:"YlOrRd",cmin:0,cmax:4})],"Kwadratowe oszacowanie reszty");
    },
    "am2_15_mixed.html":()=>{
      const x=lin(-1,1,121);
      return base([surface(x,x,grid(x,x,(u,v)=>u===0&&v===0?0:u*v*(u*u-v*v)/(u*u+v*v)),{colorscale:"Viridis",cmid:0})],"Pochodne mieszane");
    },
    "am2_16_taylor.html":()=>{
      const x=lin(-1,1,81),f=surface(x,x,grid(x,x,(u,v)=>u*u+v*v+u**3/2),{name:"f",showlegend:true,opacity:.65,colorscale:"Viridis"});
      const result=base([f],"Funkcja i wielomian Taylora",{scene:{...scene(),uirevision:"taylor"}});
      result.controls=[{label:"Rząd wielomianu",min:0,max:3,step:1,value:2}];
      result.compute=([n])=>({data:[f,surface(x,x,grid(x,x,(u,v)=>(n>=2?u*u+v*v:0)+(n>=3?u**3/2:0)),{name:"T"+n,showlegend:true,opacity:.55,colorscale:"YlOrRd"})],title:"Wielomian Taylora rzędu "+n+" — maksymalny błąd: "+(n>=3?"0":n===2?"0.5":"2.5")});
      return result;
    },
    "am2_20_hessian.html":()=>{
      const x=lin(-1.5,1.5,61);
      const compute=([a,b])=>{
        const type=a*b<0?"punkt siodłowy":a===0||b===0?"hesjan zdegenerowany":a>0?"minimum ścisłe":"maksimum ścisłe";
        return {data:[surface(x,x,grid(x,x,(u,v)=>(a*u*u+b*v*v)/2),{colorscale:"RdBu",cmin:-5,cmax:5,showscale:false}),{type:"scatter3d",mode:"markers",x:[0],y:[0],z:[0],marker:{size:6,color:"#222222"},name:"Punkt krytyczny"}],title:"λ₁ = "+a.toFixed(1)+" | λ₂ = "+b.toFixed(1)+" | "+type};
      };
      const initial=compute([1,1]),result=base(initial.data,initial.title,{scene:{...scene(),uirevision:"hessian",xaxis:{...axis("x"),range:[-1.5,1.5]},yaxis:{...axis("y"),range:[-1.5,1.5]},zaxis:{...axis("f"),range:[-5,5]}}});
      result.controls=[{label:"Wartość własna λ₁",min:-2,max:2,step:.25,value:1},{label:"Wartość własna λ₂",min:-2,max:2,step:.25,value:1}];result.compute=compute;return result;
    },
    "am2_17_saddle.html":()=>{
      const x=lin(-1,1,121),y=lin(-.5,2,151),data=[surface(x,y,grid(x,y,(u,v)=>(v-u*u)*(v-2*u*u)),{opacity:.8,colorscale:"Viridis",cmid:0})];
      const result=base(data,"Punkt siodłowy",{scene:{...scene(),uirevision:"saddle"}});
      result.controls=[{label:"Parametr c w y = cx²",min:0,max:2,step:.05,value:1.5}];
      result.compute=([c])=>({data:[...data,line(x,x.map(v=>c*v*v),x.map(v=>(c-1)*(c-2)*v**4),"y="+c.toFixed(2)+"x²","#d95f02")],title:"Przekrój: f(x,cx²) = "+((c-1)*(c-2)).toFixed(3)+"x⁴"});
      return result;
    },
    "am2_18_inverse.html":()=>{
      const x=lin(-1,1,81);
      const result=base([],"Funkcja i odwrotność",{scene:{...scene("x","y","f₂"),domain:{x:[0,.48],y:[0,1]},uirevision:"inverse"},scene2:{...scene("u","v","(f⁻¹)₂"),domain:{x:[.52,1],y:[0,1]},uirevision:"inverse"}});
      result.controls=[{label:"Parametr a",min:-1,max:1,step:.1,value:1}];
      result.compute=([a])=>{
        const w=lin(-2,2,81);
        return {data:[surface(x,x,grid(x,x,(u,v)=>v+a*u*u),{colorscale:"Viridis",cmin:-3,cmax:3,scene:"scene",name:"f₂"}),surface(x,w,grid(x,w,(u,v)=>v-a*u*u),{colorscale:"YlOrRd",cmin:-3,cmax:3,scene:"scene2",name:"(f⁻¹)₂"}) ],title:"a = "+a.toFixed(1)+" | det DF = 1"};
      };
      return result;
    },
    "am2_22_local_implicit.html":()=>{
      const t=lin(0,2*Math.PI,121),p=lin(0,Math.PI,61);
      const body={type:"surface",x:p.map(v=>t.map(u=>Math.sin(v)*Math.cos(u))),y:p.map(v=>t.map(u=>Math.sin(v)*Math.sin(u))),z:p.map(v=>t.map(()=>Math.cos(v))),opacity:.35,colorscale:"Blues",showscale:false,name:"Sfera"};
      const compute=([angle])=>{
        const a=angle*Math.PI/180,x=Math.sin(a),z=Math.cos(a),u=lin(-.35,.35,9);
        const X=u.map(v=>u.map(w=>x+z*v)),Y=u.map(v=>u.map(w=>w)),Z=u.map(v=>u.map(w=>z-x*v));
        return {data:[body,{type:"surface",x:X,y:Y,z:Z,opacity:.65,colorscale:[[0,"#eab308"],[1,"#eab308"]],showscale:false,name:"Płaszczyzna styczna"},{type:"scatter3d",mode:"markers",x:[x],y:[0],z:[z],marker:{size:6,color:"#222222"},name:"Punkt p"},{type:"cone",x:[x],y:[0],z:[z],u:[x],v:[0],w:[z],anchor:"tail",sizemode:"absolute",sizeref:.35,showscale:false,name:"Normalna"}],title:"∂F/∂z = "+(Math.abs(z)<1e-10?0:2*z).toFixed(3)+" | "+(Math.abs(z)<1e-10?"brak lokalnego wykresu z(x,y)":"lokalny wykres z(x,y)")};
      };
      const initial=compute([30]),result=base(initial.data,initial.title,{scene:{...scene(),aspectmode:"cube",uirevision:"local-implicit",xaxis:{...axis("x"),range:[-1.5,1.5]},yaxis:{...axis("y"),range:[-1.5,1.5]},zaxis:{...axis("z"),range:[-1.5,1.5]}}});
      result.controls=[{label:"Położenie punktu (°)",min:0,max:180,step:5,value:30}];result.compute=compute;return result;
    },
    "am2_19_implicit.html":()=>{
      // Marching tetrahedra: triangulate the fixed implicit surface once.
      const n=65, xs=lin(-1.3,1.3,n), zs=lin(-.4,.4,n);
      const points=[],values=[],X=[],Y=[],Z=[],I=[],J=[],K=[],cache=new Map();
      for(const z of zs)for(const y of xs)for(const x of xs){points.push([x,y,z]);values.push((x**4-x*x+y*y)**2+.25*z*z-.03);}
      const edge=(a,b)=>{if(a>b)[a,b]=[b,a];const key=a+":"+b;if(cache.has(key))return cache.get(key);
        const t=values[a]/(values[a]-values[b]),p=points[a].map((v,k)=>v+t*(points[b][k]-v)),i=X.length;
        X.push(p[0]);Y.push(p[1]);Z.push(p[2]);cache.set(key,i);return i;};
      const tri=(a,b,c)=>{const u=[X[b]-X[a],Y[b]-Y[a],Z[b]-Z[a]],v=[X[c]-X[a],Y[c]-Y[a],Z[c]-Z[a]],x=(X[a]+X[b]+X[c])/3,y=(Y[a]+Y[b]+Y[c])/3,z=(Z[a]+Z[b]+Z[c])/3,q=x**4-x*x+y*y;
        const dot=(u[1]*v[2]-u[2]*v[1])*4*q*x*(2*x*x-1)+(u[2]*v[0]-u[0]*v[2])*4*q*y+(u[0]*v[1]-u[1]*v[0])*.5*z;
        I.push(a);J.push(dot<0?c:b);K.push(dot<0?b:c);};
      const tetra=[[0,1,3,7],[0,3,2,7],[0,2,6,7],[0,6,4,7],[0,4,5,7],[0,5,1,7]];
      for(let z=0;z<n-1;z++)for(let y=0;y<n-1;y++)for(let x=0;x<n-1;x++){
        const p=x+n*y+n*n*z,c=[p,p+1,p+n,p+n+1,p+n*n,p+n*n+1,p+n*n+n,p+n*n+n+1];
        for(const t of tetra){const ids=t.map(i=>c[i]),a=ids.filter(i=>values[i]<0),b=ids.filter(i=>values[i]>=0);
          if(a.length===1)tri(...b.map(j=>edge(a[0],j)));
          else if(b.length===1)tri(...a.map(j=>edge(b[0],j)));
          else if(a.length===2){const u=edge(a[0],b[0]),v=edge(a[0],b[1]),w=edge(a[1],b[0]),s=edge(a[1],b[1]);tri(u,v,s);tri(u,s,w);}
        }
      }
      const body={type:"mesh3d",x:X,y:Y,z:Z,i:I,j:J,k:K,intensity:Z,opacity:.35,colorscale:"Greens",flatshading:false,showscale:false,name:"Dwutorus"};
      const result=base([],"Dwutorus i przekrój",{scene:{...scene(),domain:{x:[0,.56],y:[0,1]},aspectmode:"data",uirevision:"implicit",xaxis:{...axis("x"),range:[-1.3,1.3]},yaxis:{...axis("y"),range:[-1.3,1.3]},zaxis:{...axis("z"),range:[-.4,.4]}},xaxis:{domain:[.62,1],range:[-1.3,1.3],title:"x"},yaxis:{domain:[.12,.88],range:[-1.3,1.3],title:"y",scaleanchor:"x"},showlegend:false});
      result.controls=[{label:"Wysokość h",min:-7,max:7,step:1,value:0,format:v=>(Math.abs(v)===7?Math.sign(v)*Math.sqrt(.12):v/20).toFixed(6)}];
      result.compute=([v])=>{
        const h=Math.abs(v)===7?Math.sign(v)*Math.sqrt(.12):v/20;
        const d=Math.sqrt(Math.max(0,.03-.25*h*h)),levels=d<1e-9?[0]:[-d,d],cx=[],cy=[],ex=[],ey=[];
        for(const c of levels){
          const B=Math.sqrt((1+Math.sqrt(1+4*c))/2),A=Math.sqrt(Math.max(0,(1-Math.sqrt(1+4*c))/2));
          const intervals=c<0?[[-B,-A],[A,B]]:[[-B,B]];
          for(const [l,r] of intervals){
            const x=lin(l,r,241),y=x.map(u=>Math.sqrt(Math.max(0,c+u*u-u**4)));
            cx.push(...x,...x.slice().reverse(),l,null);cy.push(...y,...y.slice().reverse().map(v=>-v),0,null);
            ex.push(l,r);ey.push(0,0);
          }
        }
        const color="#b45309",marker={color:"#b91c1c",size:6};
        return {data:[body,surface([-1.3,1.3],[-1.3,1.3],[[h,h],[h,h]],{opacity:.22,colorscale:[[0,"#eab308"],[1,"#eab308"]]}),line(cx,cy,cx.map(x=>x===null?null:h),"Przekrój",color),{type:"scatter3d",mode:"markers",x:ex,y:ey,z:ex.map(()=>h),marker},{type:"scatter",mode:"lines",x:cx,y:cy,line:{color,width:3}},{type:"scatter",mode:"markers",x:ex,y:ey,marker}],title:"h = "+h.toFixed(6)+" | "+(d<1e-9?"przekrój krytyczny":"przekrój regularny")};
      };
      return result;
    },
    "am2_20_rank.html":()=>{
      const t=lin(-.65,.65,61);
      const result=base([],"Zmiana rzędu różniczki",{scene:{...scene("X","Y","Z"),aspectmode:"data",uirevision:"rank",xaxis:{...axis("X"),range:[-.7,.7]},yaxis:{...axis("Y"),range:[-1.25,1.25]},zaxis:{...axis("Z"),range:[0,.45]}}});
      result.controls=[{label:"Parametr a",min:0,max:1,step:.05,value:1}];
      result.compute=([a])=>({data:[{type:"surface",x:grid(t,t,(u,v)=>u),y:grid(t,t,(u,v)=>v*(a+u*u+v*v)),z:grid(t,t,(u,v)=>v*v),colorscale:"Viridis",showscale:false,opacity:.9},{type:"scatter3d",mode:"markers",x:[0],y:[0],z:[0],marker:{size:6,color:"#d62728"},name:"Gₐ(0,0)"}],title:"a = "+a.toFixed(2)+" | rank DGₐ(0,0) = "+(a===0?1:2)});
      return result;
    },
    "am2_21_tangent.html":()=>{
      const x=lin(-1.5,1.5,61),f=surface(x,x,grid(x,x,(u,v)=>u*u+v*v),{opacity:.7,name:"S",showlegend:true});
      const result=base([f],"Przestrzeń styczna i wektor normalny",{scene:{...scene(),aspectmode:"data",uirevision:"normal"}});
      result.controls=[{label:"a",min:-1,max:1,step:.1,value:0},{label:"b",min:-1,max:1,step:.1,value:0},{label:"Orientacja",options:[{"value":-1,"label":"Wewnętrzna"},{"value":1,"label":"Zewnętrzna"}],min:-1,max:1,step:2,value:1}];
      result.compute=([a,b,s])=>{
        const z=a*a+b*b,k=s/Math.hypot(2*a,2*b,1),u=2*a*k,v=2*b*k,w=-k;
        return {data:[f,surface(x,x,grid(x,x,(i,j)=>2*a*i+2*b*j-z),{colorscale:"YlOrRd",opacity:.45,name:"p + TₚS",showlegend:true}),line([a,a+u],[b,b+v],[z,z+w],"wektor normalny","#aa4137"),{type:"cone",x:[a+u],y:[b+v],z:[z+w],u:[u],v:[v],w:[w],anchor:"tip",sizemode:"absolute",sizeref:.18,showscale:false,colorscale:[[0,"#aa4137"],[1,"#aa4137"]]},{type:"scatter3d",mode:"markers",x:[a],y:[b],z:[z],name:"p"}],title:"Wektor normalny "+(s===1?"zewnętrzny":"wewnętrzny")+" względem z ≥ x²+y²"};
      };
      return result;
    },
    "am2_26_lagrange.html":()=>{
      const t=lin(0,2*Math.PI,181);
      const compute=([angle])=>{
        const h=angle*Math.PI/180,x=2*Math.cos(h),y=Math.sin(h),k=x+y;
        const arrow=(u,v,name,color)=>({type:"scatter",mode:"lines+markers",x:[x,x+u],y:[y,y+v],line:{color,width:4},marker:{size:[0,9],symbol:["circle","arrow"],angleref:"previous",color},name});
        const data=[{type:"scatter",mode:"lines",x:t.map(v=>2*Math.cos(v)),y:t.map(v=>Math.sin(v)),line:{color:"#0891b2",width:3},name:"Więzy g=0"},{type:"scatter",mode:"lines",x:[-3,3],y:[k+3,k-3],line:{color:"#64748b",dash:"dash"},name:"Poziomica f"},arrow(.6,.6,"∇f","#2563eb"),arrow(.6*x/2,1.2*y,"∇g","#d97706"),{type:"scatter",mode:"markers",x:[x],y:[y],marker:{size:9,color:"#222222"},name:"Punkt"}];
        return {data,title:"f(p) = "+k.toFixed(3)+" | det(∇f, ∇g) = "+(2*y-x/2).toFixed(3)};
      };
      const initial=compute([0]),result={data:initial.data,layout:{title:{text:initial.title,font:{size:16}},autosize:true,margin:{l:45,r:20,b:55,t:55},xaxis:{range:[-3.5,3.5],title:"x"},yaxis:{range:[-3.5,3.5],title:"y",scaleanchor:"x"},legend:{orientation:"h",y:-.15},uirevision:"lagrange"}};
      result.controls=[{label:"Położenie na elipsie (°)",min:0,max:360,step:1,value:0}];result.compute=compute;return result;
    },
    "am2_22_constrained.html":()=>{
      const x=lin(-2.5,2.5,81),t=lin(0,2*Math.PI,121),rho=lin(0,1,41);
      const f=(u,v)=>(u-2)**2+v*v;
      const full=surface(x,x,grid(x,x,f),{scene:"scene",colorscale:"Viridis",cmin:0,cmax:27,name:"pełny wykres"});
      const panel=(domain)=>({...scene("x","y","f"),domain:{x:domain,y:[0,1]},aspectmode:"data",uirevision:"constrained",xaxis:{...axis("x"),range:[-2.5,2.5]},yaxis:{...axis("y"),range:[-2.5,2.5]},zaxis:{...axis("f"),range:[0,27]}});
      const result=base([full],"Minimum na kole",{scene:panel([0,.48]),scene2:panel([.52,1]),annotations:[{text:"Pełny wykres",xref:"paper",yref:"paper",x:.24,y:1,showarrow:false},{text:"Część dopuszczalna",xref:"paper",yref:"paper",x:.76,y:1,showarrow:false}]});
      result.controls=[{label:"Promień koła R",min:.25,max:2.5,step:.05,value:1}];
      result.compute=([R])=>{
        const U=rho.map(v=>t.map(a=>R*v*Math.cos(a))),V=rho.map(v=>t.map(a=>R*v*Math.sin(a))),m=Math.min(R,2);
        const data=[full,surface(U,V,U.map((row,i)=>row.map((u,j)=>f(u,V[i][j]))),{scene:"scene2",colorscale:"YlOrRd",cmin:0,cmax:27,name:"część dopuszczalna"})];
        for(const sc of ["scene","scene2"]){
          data.push({...line(t.map(a=>R*Math.cos(a)),t.map(a=>R*Math.sin(a)),t.map(a=>R*R+4-4*R*Math.cos(a)),"brzeg koła","#222222"),scene:sc,showlegend:false});
          data.push({type:"scatter3d",mode:"markers",x:[m],y:[0],z:[f(m,0)],scene:sc,name:"minimum związane",marker:{color:"red",size:6},showlegend:false});
          data.push({type:"scatter3d",mode:"markers",x:[-R],y:[0],z:[f(-R,0)],scene:sc,name:"maksimum związane",marker:{color:"#7b3294",size:6},showlegend:false});
        }
        data.push({type:"scatter3d",mode:"markers",x:[2],y:[0],z:[0],scene:"scene",name:"minimum swobodne",marker:{color:"blue",size:5},showlegend:false});
        return {data,title:"R = "+R.toFixed(2)+" | min = "+f(m,0).toFixed(3)+" | max = "+f(-R,0).toFixed(3)};
      };
      return result;
    },
    "am2_23_gradient.html":()=>{
      const theta=lin(0,Math.PI,61),phi=lin(0,2*Math.PI,121);
      const X=theta.map(t=>phi.map(a=>Math.sin(t)*Math.cos(a))),Y=theta.map(t=>phi.map(a=>Math.sin(t)*Math.sin(a))),Z=theta.map(t=>phi.map(()=>Math.cos(t)));
      const sphere=surface(X,Y,Z,{cmin:-1,cmax:1,opacity:.65});
      const result=base([],"Gradient styczny na sferze",{scene:{...scene(),aspectmode:"data",uirevision:"gradient",xaxis:{...axis("x"),range:[-2.1,2.1]},yaxis:{...axis("y"),range:[-2.1,2.1]},zaxis:{...axis("z"),range:[-2.1,2.1]}}});
      result.controls=[{label:"Kąt biegunowy (°)",min:1,max:179,step:1,value:37},{label:"Azymut (°)",min:0,max:360,step:1,value:0}];
      result.compute=([t,a])=>{
        t*=Math.PI/180;a*=Math.PI/180;
        const p=[Math.sin(t)*Math.cos(a),Math.sin(t)*Math.sin(a),Math.cos(t)],e=[0,0,1],w=p.map(v=>p[2]*v),g=e.map((v,i)=>v-w[i]);
        const e1=g.map(v=>v/Math.hypot(...g)),e2=[Math.sin(a),-Math.cos(a),0];
        const arrow=(v,name,color)=>{
          const tip=p.map((q,i)=>q+v[i]),side=name==="e2"?p:e2,n=Math.hypot(...v);
          const left=tip.map((q,i)=>q-.18*v[i]+.09*n*side[i]),right=tip.map((q,i)=>q-.18*v[i]-.09*n*side[i]);
          const points=[p,tip,null,tip,left,null,tip,right],coord=i=>points.map(q=>q===null?null:q[i]);
          return {type:"scatter3d",mode:"lines",x:coord(0),y:coord(1),z:coord(2),name,line:{color,width:6}};
        };
        return {data:[sphere,{type:"scatter3d",mode:"markers",x:[p[0]],y:[p[1]],z:[p[2]],marker:{color:"black",size:5},name:"p"},arrow(e1,"e1 — kierunek gradientu","#b52332"),arrow(p,"ν — normalna","#c87900"),arrow(e2,"e2","#234ab5")],title:"Gradient styczny: norma = "+Math.hypot(...g).toFixed(3)};
      };
      result.data=result.compute(result.controls.map(c=>c.value)).data;
      return result;
    },
    "am2_28_darboux.html":()=>sumPlot(false),
    "am2_28_riemann.html":()=>sumPlot(true),
    "am2_24_local_volume.html":()=>{
      const faces=[[0,2,1],[0,3,2],[4,5,6],[4,6,7],[0,1,5],[0,5,4],[1,2,6],[1,6,5],[2,3,7],[2,7,6],[3,0,4],[3,4,7]];
      const edges=[[0,1],[1,2],[2,3],[3,0],[4,5],[5,6],[6,7],[7,4],[0,4],[1,5],[2,6],[3,7]];
      const prism=(a,b,c,d,f,color,name,opacity)=>{
        const v=[[a,c,0],[b,c,0],[b,d,0],[a,d,0],[a,c,f(a,c)],[b,c,f(b,c)],[b,d,f(b,d)],[a,d,f(a,d)]];
        const pts=edges.flatMap(([i,j])=>[v[i],v[j],[null,null,null]]);
        return [{type:"mesh3d",x:v.map(p=>p[0]),y:v.map(p=>p[1]),z:v.map(p=>p[2]),i:faces.map(p=>p[0]),j:faces.map(p=>p[1]),k:faces.map(p=>p[2]),color,opacity,flatshading:true,name,showlegend:true},
          {type:"scatter3d",mode:"lines",x:pts.map(p=>p[0]),y:pts.map(p=>p[1]),z:pts.map(p=>p[2]),line:{color,width:4},showlegend:false,hoverinfo:"skip"}];
      };
      const f=(x,y)=>.3+.4*x+.3*y;
      const compute=([n])=>{const a=1-1/n,h=f(a,a);return {data:[...prism(0,1,0,1,f,"#397db5","Bryła pod wykresem",.32),...prism(a,1,a,1,()=>h,"#d97706","Wkład lokalny",1)],title:"n = "+n+" | f(ξ)|C| = "+(h/(n*n)).toFixed(6)};};
      const result=base(compute([4]).data,"Lokalny wkład do całki",{scene:{...scene(),aspectmode:"data",uirevision:"local-volume",camera:{eye:{x:1.55,y:1.55,z:1.15}}}});
      result.controls=[{label:"Liczba podziałów n",min:2,max:5,step:1,value:4}];result.compute=compute;return result;
    },
    "am2_24_signed_volume.html":()=>{
      const faces=[[0,1,2],[3,5,4],[0,3,4],[0,4,1],[1,4,5],[1,5,2],[2,5,3],[2,3,0]];
      const edges=[[0,1],[1,2],[2,0],[3,4],[4,5],[5,3],[0,3],[1,4],[2,5]];
      const wedge=(a,color,name)=>{
        const v=[[0,0,0],[a,0,0],[a,0,a],[0,1,0],[a,1,0],[a,1,a]];
        const pts=edges.flatMap(([i,j])=>[v[i],v[j],[null,null,null]]);
        return [{type:"mesh3d",x:v.map(p=>p[0]),y:v.map(p=>p[1]),z:v.map(p=>p[2]),i:faces.map(p=>p[0]),j:faces.map(p=>p[1]),k:faces.map(p=>p[2]),color,flatshading:true,name,showlegend:true},
          {type:"scatter3d",mode:"lines",x:pts.map(p=>p[0]),y:pts.map(p=>p[1]),z:pts.map(p=>p[2]),line:{color,width:4},showlegend:false,hoverinfo:"skip"}];
      };
      const compute=([a,b])=>({data:[...wedge(-a,"#d97706","Wkład ujemny"),...wedge(b,"#397db5","Wkład dodatni")],title:"Całka ze znakiem: "+(-a*a/2).toFixed(3)+" + "+(b*b/2).toFixed(3)+" = "+((b*b-a*a)/2).toFixed(3)});
      const result=base(compute([1,1]).data,compute([1,1]).title,{scene:{...scene(),aspectmode:"data",uirevision:"signed-volume",xaxis:{...axis("x"),range:[-2,2]},yaxis:{...axis("y"),range:[0,1]},zaxis:{...axis("z"),range:[-2,2]},camera:{eye:{x:1.3,y:1.6,z:.8}}}});
      result.controls=[{label:"Zasięg ujemny a",min:0,max:2,step:.1,value:1},{label:"Zasięg dodatni b",min:0,max:2,step:.1,value:1}];result.compute=compute;return result;
    },
    "am2_26_layers.html":()=>{
      const v=[[0,0,0],[1,0,0],[1,1,0],[0,1,0],[0,0,1]],f=[[0,2,1],[0,3,2],[0,1,4],[1,2,4],[2,3,4],[3,0,4]];
      const edges=[[0,1],[1,2],[2,3],[3,0],[0,4],[1,4],[2,4],[3,4]],p=edges.flatMap(([i,j])=>[v[i],v[j],[null,null,null]]);
      const data=[{type:"mesh3d",x:v.map(q=>q[0]),y:v.map(q=>q[1]),z:v.map(q=>q[2]),i:f.map(q=>q[0]),j:f.map(q=>q[1]),k:f.map(q=>q[2]),color:"#397db5",opacity:.35,flatshading:true,name:"Bryła pod wykresem",showlegend:true},
      {...line(p.map(q=>q[0]),p.map(q=>q[1]),p.map(q=>q[2]),"Krawędzie","#24517d"),showlegend:false}];
      const levels=Array.from({length:20},(_,i)=>i/20);
      for(const [i,t] of levels.entries()){const a=1-t;data.push({type:"mesh3d",x:[0,a,a,0],y:[0,0,a,a],z:[t,t,t,t],i:[0,0],j:[1,2],k:[2,3],color:"#d97706",opacity:.85,visible:i===8,name:"Przekrój",showlegend:false});}
      const steps=levels.map((t,i)=>({label:t.toFixed(2),method:"update",args:[{visible:[true,true,...levels.map((_,j)=>j===i)]},{"title.text":"Przekrój na wysokości "+t.toFixed(2)+" — pole "+((1-t)**2).toFixed(4)}]}));
      return base(data,"Przekrój na wysokości 0.40 — pole 0.3600",{scene:{...scene(),aspectmode:"data",xaxis:{...axis("x"),range:[0,1]},yaxis:{...axis("y"),range:[0,1]},zaxis:{...axis("z"),range:[0,1]}},margin:{l:0,r:0,b:70,t:55},sliders:[{active:8,currentvalue:{prefix:"t = "},steps}]});
    },
    "am2_26_gram.html":()=>{
      const x=lin(0,1,5);
      const compute=([alpha,beta])=>{const q=[.5,.75],f=(u,v)=>alpha*u+beta*v,z=grid(x,x,f),factor=Math.hypot(1,alpha,beta);
      const data=[surface(x,x,grid(x,x,()=>0),{colorscale:[[0,"#aeb6bf"],[1,"#aeb6bf"]],opacity:.35,name:"Rzut na dziedzinę",showlegend:true}),surface(x,x,z,{colorscale:[[0,"#82b5df"],[1,"#397db5"]],name:"Płaszczyzna",showlegend:true,opacity:.75}),surface(q,q,grid(q,q,f),{colorscale:[[0,"#d97706"],[1,"#d97706"]],name:"Pole "+(factor/16).toFixed(4),showlegend:true})];
      const a=[.5,.75,.75,.5,.5],b=[.5,.5,.75,.75,.5];
      data.push(line(a,b,a.map((u,i)=>f(u,b[i])),"Brzeg komórki","#8d4b00"),line(a,b,a.map(()=>0),"Rzut: pole 1/16","#444"));
      for(let i=0;i<4;i++)data.push({...line([a[i],a[i]],[b[i],b[i]],[0,f(a[i],b[i])],"Rzutowanie","#888"),showlegend:false,line:{color:"#888",width:2,dash:"dash"}});
      return {data,title:"det G = "+(1+alpha*alpha+beta*beta).toFixed(3)+" | mnożnik pola = "+factor.toFixed(4)};};
      const initial=compute([1,1]),result=base(initial.data,initial.title,{scene:{...scene(),aspectmode:"data",uirevision:"gram",zaxis:{...axis("z"),range:[0,4]},camera:{eye:{x:1.55,y:1.55,z:1.1}}}});
      result.controls=[{label:"Nachylenie α",min:0,max:2,step:.1,value:1},{label:"Nachylenie β",min:0,max:2,step:.1,value:1}];result.compute=compute;return result;
    },
    "am2_27_tubes.html":()=>{
      const faces=[[0,2,1],[0,3,2],[4,5,6],[4,6,7],[0,1,5],[0,5,4],[1,2,6],[1,6,5],[2,3,7],[2,7,6],[3,0,4],[3,4,7]];
      const edges=[[0,1],[1,2],[2,3],[3,0],[4,5],[5,6],[6,7],[7,4],[0,4],[1,5],[2,6],[3,7]];
      const radii=[.025,.05,.1,.2,.3,.4,.5,.6,.7,.8],data=[],layouts={};
      const sc=k=>k?"scene"+(k+1):"scene";
      for(let k=0;k<3;k++){
        layouts[sc(k)]={...scene(),aspectmode:"cube",uirevision:"tubes-"+k,domain:{x:[k/3,(k+1)/3],y:[0,1]},...Object.fromEntries(["x","y","z"].map(a=>[a+"axis",{...axis(a),range:[-1.1,1.1]}]))};
      }
      data.push({type:"scatter3d",mode:"markers",scene:"scene",x:[0],y:[0],z:[0],marker:{size:6,color:"#d97706"},showlegend:false},
        {...line([0,0],[0,0],[-1,1],"Oś","#d97706"),scene:"scene2",showlegend:false},
        {type:"mesh3d",scene:"scene3",x:[-1,1,1,-1],y:[-1,-1,1,1],z:[0,0,0,0],i:[0,0],j:[1,2],k:[2,3],color:"#d97706",opacity:.8,showlegend:false});
      radii.forEach((r,j)=>{
        [[r,r,r],[r,r,1],[1,1,r]].forEach(([a,b,d],k)=>{
          const v=[[-a,-b,-d],[a,-b,-d],[a,b,-d],[-a,b,-d],[-a,-b,d],[a,-b,d],[a,b,d],[-a,b,d]];
          const pts=edges.flatMap(([i,l])=>[v[i],v[l],[null,null,null]]);
          data.push({type:"mesh3d",scene:sc(k),x:v.map(p=>p[0]),y:v.map(p=>p[1]),z:v.map(p=>p[2]),i:faces.map(p=>p[0]),j:faces.map(p=>p[1]),k:faces.map(p=>p[2]),color:"#397db5",opacity:.26,flatshading:true,visible:j===5,name:"Otoczenie",showlegend:false},
            {...line(pts.map(p=>p[0]),pts.map(p=>p[1]),pts.map(p=>p[2]),"Krawędzie","#24517d"),scene:sc(k),visible:j===5,showlegend:false});
        });
      });
      const title=r=>"r = "+r.toFixed(3)+" | V: "+[8*r**3,8*r**2,8*r].map(v=>v.toFixed(6)).join(" / ")+" | V/rᵐ = 8";
      const steps=radii.map((r,j)=>({label:r.toFixed(3),method:"update",args:[{visible:[true,true,true,...radii.flatMap((_,i)=>Array(6).fill(i===j))]},{"title.text":title(r)}]}));
      return base(data,title(.4),{...layouts,margin:{l:0,r:0,b:70,t:80},annotations:[0,1,2].map(k=>({xref:"paper",yref:"paper",x:(k+.5)/3,y:1.04,text:["Punkt: m=3","Oś: m=2","Płaszczyzna: m=1"][k],showarrow:false,xanchor:"center"})),sliders:[{active:5,currentvalue:{prefix:"r = "},steps}]});
    },
    "am2_29_arclength.html":()=>{
      const q=lin(0,1,201),ell=Math.hypot(2*Math.PI,2),ts=lin(0,1,21);
      const H=s=>[Math.cos(2*Math.PI*s),Math.sin(2*Math.PI*s),2*s];
      const curve=(s,name,color,sc,visible)=>{const p=s.map(H);return {...line(p.map(v=>v[0]),p.map(v=>v[1]),p.map(v=>v[2]),name,color),scene:sc,visible,showlegend:false};};
      const data=[curve(q,"Helisa","#a4adb8","scene",true),curve(q,"Helisa","#a4adb8","scene2",true)];
      const marker=(s,sc,color,visible)=>{const p=H(s);return {type:"scatter3d",mode:"markers",scene:sc,x:[p[0]],y:[p[1]],z:[p[2]],marker:{size:6,color},visible,showlegend:false};};
      ts.forEach((t,i)=>{
        const visible=i===10;
        data.push(curve(lin(0,t,101),"Droga","#397db5","scene",visible),marker(t,"scene","#397db5",visible),curve(lin(0,t*t,101),"Droga","#d97706","scene2",visible),marker(t*t,"scene2","#d97706",visible));
      });
      const title=t=>"t = "+t.toFixed(2)+" | s₁ = "+(ell*t).toFixed(3)+" | s₂ = "+(ell*t*t).toFixed(3);
      const steps=ts.map((t,i)=>({label:t.toFixed(2),method:"update",args:[{visible:[true,true,...ts.flatMap((_,j)=>Array(4).fill(i===j))]},{"title.text":title(t)}]}));
      const sc=k=>({...scene(),domain:{x:[k/2,(k+1)/2],y:[0,1]},aspectmode:"cube",xaxis:{...axis("x"),range:[-1.1,1.1]},yaxis:{...axis("y"),range:[-1.1,1.1]},zaxis:{...axis("z"),range:[0,2.1]}});
      return base(data,title(.5),{scene:sc(0),scene2:sc(1),margin:{l:0,r:0,b:70,t:80},annotations:[{xref:"paper",yref:"paper",x:.25,y:1.04,text:"γ₁(t) = H(t)",showarrow:false},{xref:"paper",yref:"paper",x:.75,y:1.04,text:"γ₂(t) = H(t²)",showarrow:false}],sliders:[{active:10,currentvalue:{prefix:"t = "},steps}]});
    },
    "am2_29_oscillations.html":()=>{
      const alphas=Array.from({length:12},(_,i)=>(i+1)/4),data=[];
      const t=lin(1,200,2401).map(u=>1/u).reverse();
      for(const [i,a] of alphas.entries()){
        const visible=i===3;
        data.push({type:"scatter",mode:"lines",x:t,y:t.map(x=>x**a*Math.sin(1/x)),name:"Wykres",line:{color:"#397db5",width:2},visible},
          ...[-1,1].map(s=>({type:"scatter",mode:"lines",x:[0,...t],y:[0,...t.map(x=>s*x**a)],name:"Obwiednia",line:{color:"#8c98a4",dash:"dash"},visible,showlegend:false})));
      }
      const title=a=>"α = "+a.toFixed(2)+" — "+(a>1?"krzywa prostowalna":"krzywa nieprostowalna");
      const steps=alphas.map((a,i)=>({label:a.toFixed(2),method:"update",args:[{visible:alphas.flatMap((_,j)=>Array(3).fill(i===j))},{"title.text":title(a)}]}));
      return {data,layout:{title:{text:title(1)},xaxis:{title:"t",range:[0,1]},yaxis:{title:"gα(t)",range:[-1.05,1.05]},margin:{l:65,r:15,t:60,b:85},showlegend:false,sliders:[{active:3,currentvalue:{prefix:"α = "},steps}]}};
    },
    "am2_29_cantor.html":()=>{
      const data=[],levels=Array.from({length:9},(_,i)=>i);
      let p=[[0,0],[1,1]];
      for(const n of levels){
        const x=p.map(v=>v[0]),y=p.map(v=>v[1]),dx=[],dy=[];
        for(let i=0;i<p.length-1;i++){dx.push(x[i],x[i+1],null);const slope=(y[i+1]-y[i])/(x[i+1]-x[i]);dy.push(slope,slope,null);}
        data.push({type:"scatter",mode:"lines",x,y,name:"Cⱼ",line:{color:"#397db5",width:2},visible:n===3},
          {type:"scatter",mode:"lines",x:dx,y:dy,xaxis:"x2",yaxis:"y2",name:"Cⱼ′",line:{color:"#d97706",width:2},visible:n===3});
        p=[...p.map(([x,y])=>[x/3,y/2]),...p.map(([x,y])=>[(2+x)/3,(1+y)/2])];
      }
      const heading=n=>"j = "+n+" | miara = "+((2/3)**n).toFixed(5)+" | całka pochodnej = 1";
      const steps=levels.map(n=>({label:String(n),method:"update",args:[{visible:levels.flatMap(j=>[j===n,j===n])},{"title.text":heading(n),"yaxis2.range":[0,1.1*(1.5**n)]}]}));
      return {data,layout:{title:{text:heading(3)},xaxis:{domain:[0,1],anchor:"y",range:[0,1]},yaxis:{title:"Cⱼ(t)",domain:[.58,1],range:[0,1.05]},xaxis2:{domain:[0,1],anchor:"y2",title:"t",range:[0,1]},yaxis2:{title:"Cⱼ′(t)",domain:[0,.43],range:[0,1.1*1.5**3]},margin:{l:65,r:15,t:60,b:85},showlegend:false,sliders:[{active:3,currentvalue:{prefix:"j = "},steps}]}};
    },
    "am2_30_sections.html":()=>{
      const faces=[[0,2,1],[0,3,2],[4,5,6],[4,6,7],[0,1,5],[0,5,4],[1,2,6],[1,6,5],[2,3,7],[2,7,6],[3,0,4],[3,4,7]];
      const vertices=[[0,0,0],[1,0,0],[1,1,0],[0,1,0],[0,0,0],[1,0,1],[1,1,3],[0,1,2]];
      const mesh=(v,f,color,name,visible=true,opacity=1)=>({type:"mesh3d",x:v.map(p=>p[0]),y:v.map(p=>p[1]),z:v.map(p=>p[2]),i:f.map(p=>p[0]),j:f.map(p=>p[1]),k:f.map(p=>p[2]),color,opacity,visible,name,showlegend:false,flatshading:true});
      const data=[mesh(vertices,faces,"#397db5","Bryła",true,.25)];
      const edges=[[0,1],[1,2],[2,3],[3,0],[4,5],[5,6],[6,7],[7,4],[1,5],[2,6],[3,7]];
      const ep=edges.flatMap(([i,j])=>[vertices[i],vertices[j],[null,null,null]]);
      data.push({...line(ep.map(p=>p[0]),ep.map(p=>p[1]),ep.map(p=>p[2]),"Krawędzie","#24517d"),showlegend:false});
      const values=lin(0,1,21);
      const opts=[];
      for(let axisId=0;axisId<2;axisId++)for(const [i,t] of values.entries()){
        const v=axisId===0?[[t,0,0],[t,1,0],[t,1,t+2],[t,0,t]]:[[0,t,0],[1,t,0],[1,t,1+2*t],[0,t,2*t]];
        const color=axisId===0?"#d97706":"#15988c";
        data.push(mesh(v,[[0,1,2],[0,2,3]],color,"Przekrój",axisId===0&&i===10,.9));
        opts.push({axisId,t,index:data.length-1});
      }
      const title=o=>(o.axisId===0?"x = ":"y = ")+o.t.toFixed(2)+" | pole przekroju = "+(o.axisId===0?1+o.t:.5+2*o.t).toFixed(3);
      const steps=opts.map(o=>({label:(o.axisId===0?"x=":"y=")+o.t.toFixed(2),method:"update",args:[{visible:data.map((_,i)=>i<2||i===o.index)},{"title.text":title(o)}]}));
      return base(data,title(opts[10]),{scene:{...scene(),aspectmode:"manual",aspectratio:{x:1,y:1,z:1.6},xaxis:{...axis("x"),range:[0,1.05]},yaxis:{...axis("y"),range:[0,1.05]},zaxis:{...axis("z"),range:[0,3.1]}},margin:{l:0,r:0,b:70,t:55},sliders:[{active:10,currentvalue:{prefix:"Przekrój: "},steps}]});
    },
    "am2_30_jacobian.html":()=>{
      const us=lin(1,2,11),vs=lin(0,1,11),data=[];
      const polygon=(u,v,trans,axisId,color,visible=true)=>{
        const x=u.map((a,i)=>a),y=v.map((b,i)=>trans?u[i]*b:b);
        return {type:"scatter",mode:"lines",x,y,xaxis:axisId===1?"x2":"x",yaxis:axisId===1?"y2":"y",fill:"toself",fillcolor:color,line:{color:"#456d92",width:1},visible,showlegend:false};
      };
      for(let k=0;k<2;k++){
        data.push(polygon([1,2,2,1,1],[0,0,1,1,0],!!k,k,"rgba(57,125,181,.18)"));
        for(let i=1;i<10;i++){
          data.push({...polygon([us[i],us[i]],[0,1],!!k,k,"transparent"),fill:"none"});
          data.push({...polygon([1,2],[vs[i],vs[i]],!!k,k,"transparent"),fill:"none"});
        }
      }
      const compute=([u,h])=>{
        const U=[u-h,u+h,u+h,u-h,u-h],V=[.5-h,.5-h,.5+h,.5+h,.5-h];
        return {data:[...data,...[0,1].map(k=>polygon(U,V,!!k,k,"rgba(217,119,6,.55)"))],title:"u = "+u.toFixed(2)+" | h = "+h.toFixed(3)+" | stosunek pól = "+u.toFixed(2)};
      };
      const initial=compute([1.5,.1]);
      return {data:initial.data,controls:[{label:"Środek u",min:1.25,max:1.75,step:.05,value:1.5},{label:"Półboku h",min:.025,max:.25,step:.025,value:.1}],compute,layout:{title:{text:initial.title},xaxis:{domain:[0,.46],range:[.9,2.1],title:"u",scaleanchor:"y",scaleratio:1},yaxis:{domain:[0,1],range:[-.1,2.1],title:"v"},xaxis2:{domain:[.54,1],range:[.9,2.1],title:"x",scaleanchor:"y2",scaleratio:1},yaxis2:{domain:[0,1],anchor:"x2",range:[-.1,2.1],title:"y"},margin:{l:55,r:20,b:85,t:55},showlegend:false,uirevision:"jacobian"}};
    },
    "am2_30_curvilinear_cells.html":()=>{
      const N=16,ds=[.05,.075,.1,.15,.2,.3,.4],r=1.2,p=.65,a=.3,z=.2,data=[];
      const maps=[(r,a,z)=>[r*Math.cos(a),r*Math.sin(a),z],(r,p,a)=>[r*Math.sin(p)*Math.cos(a),r*Math.sin(p)*Math.sin(a),r*Math.cos(p)]];
      const starts=[[r,a,z],[r,p,a]];
      // Six consistently oriented faces and twelve geometric edges.
      const cell=(k,d,visible)=>{
        const start=starts[k],map=maps[k],sc=k?"scene2":"scene",v=[],f=[],e=[];
        const point=q=>map(...q.map((x,i)=>start[i]+d*x));
        for(let ax=0;ax<3;ax++)for(let side=0;side<2;side++){
          const b=(ax+1)%3,c=(ax+2)%3,off=v.length;
          for(let i=0;i<=N;i++)for(let j=0;j<=N;j++){
            const q=[0,0,0];q[ax]=side;q[b]=i/N;q[c]=j/N;v.push(point(q));
          }
          for(let i=0;i<N;i++)for(let j=0;j<N;j++){
            const l=off+i*(N+1)+j,m=l+N+1;
            const tris=[[l,m,m+1],[l,m+1,l+1]];
            f.push(...tris.map(t=>side?t:[t[0],t[2],t[1]]));
          }
        }
        for(let ax=0;ax<3;ax++)for(let b=0;b<2;b++)for(let c=0;c<2;c++){
          for(let i=0;i<=N;i++){const q=[0,0,0];q[ax]=i/N;q[(ax+1)%3]=b;q[(ax+2)%3]=c;e.push(point(q));}
          e.push([null,null,null]);
        }
        const color=k?"#15988c":"#397db5";
        return [{type:"mesh3d",scene:sc,x:v.map(q=>q[0]),y:v.map(q=>q[1]),z:v.map(q=>q[2]),i:f.map(q=>q[0]),j:f.map(q=>q[1]),k:f.map(q=>q[2]),color,opacity:.85,flatshading:false,visible,showlegend:false},
          {...line(e.map(q=>q[0]),e.map(q=>q[1]),e.map(q=>q[2]),"Krawędzie","#24465c"),scene:sc,visible,showlegend:false}];
      };
      ds.forEach((d,i)=>{for(let k=0;k<2;k++)data.push(...cell(k,d,i===4));});
      const heading=d=>"δ = "+d.toFixed(3)+" | V/δ³: walcowa "+(r+d/2).toFixed(4)+"; sferyczna "+((((r+d)**3-r**3)/3)*(Math.cos(p)-Math.cos(p+d))/d**2).toFixed(4);
      const steps=ds.map((d,i)=>({label:String(d),method:"update",args:[{visible:ds.flatMap((_,j)=>Array(4).fill(i===j))},{"title.text":heading(d)}]}));
      const sc=k=>({...scene(),domain:{x:[k/2,(k+1)/2],y:[0,1]},aspectmode:"data",xaxis:{...axis("x"),range:[.4,1.7]},yaxis:{...axis("y"),range:[0,1.2]},zaxis:{...axis("z"),range:[0,1.7]}});
      return base(data,heading(.2),{scene:sc(0),scene2:sc(1),margin:{l:0,r:0,b:70,t:85},annotations:[{xref:"paper",yref:"paper",x:.25,y:1.04,text:"Walcowa: J = "+r.toFixed(3),showarrow:false},{xref:"paper",yref:"paper",x:.75,y:1.04,text:"Sferyczna: J = "+(r*r*Math.sin(p)).toFixed(3),showarrow:false}],sliders:[{active:4,currentvalue:{prefix:"δ = "},steps}]});
    },
    "am2_33_spherical_cap.html":()=>{
      const t=lin(0,Math.PI/3,80),p=lin(0,2*Math.PI,140);
      const X=grid(t,p,(a,b)=>Math.sin(a)*Math.cos(b)),Y=grid(t,p,(a,b)=>Math.sin(a)*Math.sin(b)),Z=grid(t,p,a=>Math.cos(a));
      const data=[surface(X,Y,Z,{surfacecolor:Z,showscale:true,colorbar:{title:"z"},name:"Czasza"}),line(p.map(a=>Math.sin(Math.PI/3)*Math.cos(a)),p.map(a=>Math.sin(Math.PI/3)*Math.sin(a)),p.map(()=>.5),"Brzeg","#24465c")];
      return base(data,"Czasza jednostkowa: h = 1/2, pole = π",{scene:{...scene(),aspectmode:"data"}});
    },
    "am2_33_torus.html":()=>{
      const t=lin(0,2*Math.PI,90),p=lin(0,2*Math.PI,140),r=a=>2+.6*Math.cos(a);
      const X=grid(t,p,a=>.6*Math.sin(a)),Y=grid(t,p,(a,b)=>r(a)*Math.cos(b)),Z=grid(t,p,(a,b)=>r(a)*Math.sin(b));
      const data=[surface(X,Y,Z,{surfacecolor:grid(t,p,a=>r(a)),showscale:true,colorbar:{title:"r"},name:"Torus"})];
      return base(data,"Torus: R = 2, b = 0.6",{scene:{...scene(),aspectmode:"data"}});
    },
    "am2_36_geometric.html":()=>{
      const r=lin(0,.97,61),t=lin(0,2*Math.PI,121),X=t.map(a=>r.map(v=>v*Math.cos(a))),Y=t.map(a=>r.map(v=>v*Math.sin(a)));
      const norm=(a,v,n)=>n===null?1/Math.hypot(1-v*Math.cos(a),v*Math.sin(a)):Math.hypot(1-v**(n+1)*Math.cos((n+1)*a),v**(n+1)*Math.sin((n+1)*a))/Math.hypot(1-v*Math.cos(a),v*Math.sin(a));
      const data=[null,4,16,64].map(n=>surface(X,Y,t.map(a=>r.map(v=>norm(a,v,n))),{name:n===null?"suma":"N="+n,showlegend:true,visible:n===null?true:"legendonly",colorscale:"Viridis"}));
      return base(data,"Moduł sumy szeregu geometrycznego",{scene:scene("Re z","Im z","moduł")});
    }
  };
  root.atlasAM2Figures=Object.freeze(figures);
})(typeof module==="object"&&module.exports?module.exports:globalThis);
