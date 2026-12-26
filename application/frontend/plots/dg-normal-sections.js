"use strict";

// Geometry shared by the two registered DG-14 standalone plots.
(() => {
  const sectionName = "Krzywa przecięcia";
  const sectionColor = "#6d28d9";

  function planeBasis(p, n, tangent, degrees) {
    const b = [n[1]*tangent[2]-n[2]*tangent[1], n[2]*tangent[0]-n[0]*tangent[2],
      n[0]*tangent[1]-n[1]*tangent[0]];
    const angle = degrees*Math.PI/180;
    const d = tangent.map((v, i) => v*Math.cos(angle)+b[i]*Math.sin(angle));
    return (s, h) => p.map((v, i) => v+s*d[i]+h*n[i]);
  }

  function planeTrace(at, halfWidth, halfHeight) {
    const points = [-halfHeight, halfHeight].map(h => [-halfWidth, halfWidth].map(s => at(s,h)));
    return {
      type:"surface", name:"Płaszczyzna przekroju", showlegend:true, showscale:false, opacity:.28,
      x:points.map(row=>row.map(p=>p[0])), y:points.map(row=>row.map(p=>p[1])),
      z:points.map(row=>row.map(p=>p[2])), surfacecolor:[[0,0],[0,0]],
      colorscale:[[0,"#a78bfa"],[1,"#a78bfa"]], hoverinfo:"skip"
    };
  }

  // Numerically trace the zero contour of the actual implicit surface in
  // plane coordinates. Each edge root is bisected, not read from the 3D mesh.
  function contour(at, field, halfWidth, halfHeight, clip = []) {
    const N = 80;
    const point = (i,j) => at(halfWidth*(2*i/N-1),halfHeight*(2*j/N-1));
    const grid = Array.from({length:N+1}, (_,j) =>
      Array.from({length:N+1}, (_,i) => {const p=point(i,j); return {p,v:field(p)};}));
    const mix = (a,b,t) => a.map((v,i)=>v+t*(b[i]-v));
    function root(a,b) {
      if(a.v===0)return a.p;
      if(b.v===0)return b.p;
      let lo=0, hi=1;
      for(let k=0;k<32;k++){
        const mid=(lo+hi)/2;
        if((field(mix(a.p,b.p,mid))>=0)===(a.v>=0))lo=mid;
        else hi=mid;
      }
      return mix(a.p,b.p,(lo+hi)/2);
    }
    const parts=[];
    function append(a,b){
      let lo=0,hi=1;
      for(const [axis,min,max] of clip){
        const d=b[axis]-a[axis];
        if(d===0){
          if(a[axis]<min||a[axis]>max)return;
          continue;
        }
        const t0=(min-a[axis])/d,t1=(max-a[axis])/d;
        lo=Math.max(lo,Math.min(t0,t1));hi=Math.min(hi,Math.max(t0,t1));
      }
      if(lo<hi)parts.push(mix(a,b,lo),mix(a,b,hi),[null,null,null]);
    }
    for(let j=0;j<N;j++)for(let i=0;i<N;i++){
      const c=[grid[j][i],grid[j][i+1],grid[j+1][i+1],grid[j+1][i]];
      const edges=[];
      for(let k=0;k<4;k++){
        const a=c[k], b=c[(k+1)%4];
        if((a.v>=0)!==(b.v>=0))edges.push(root(a,b));
      }
      if(edges.length===2)append(...edges);
      else if(edges.length===4){
        const mid=field(point(i+.5,j+.5));
        if((mid>=0)===(c[0].v>=0)){
          append(edges[0],edges[1]);append(edges[2],edges[3]);
        }else{
          append(edges[3],edges[0]);append(edges[1],edges[2]);
        }
      }
    }
    return parts;
  }

  const trace = points => ({
    type:"scatter3d",mode:"lines",name:sectionName,
    x:points.map(p=>p[0]),y:points.map(p=>p[1]),z:points.map(p=>p[2]),
    line:{color:sectionColor,width:8},hoverinfo:"skip"
  });

  function general(kind,p,n,tangent,degrees,R=2,r=.75){
    const at=planeBasis(p,n,tangent,degrees), w=1.15,h=1.10;
    const field=[
      ([x,y,z])=>x*x+y*y+z*z-1,
      ([x,y])=>x*x+y*y-1,
      ([x,y,z])=>(Math.hypot(x,y)-R)**2+z*z-r*r,
      ([x,y,z])=>z-(x*x-y*y)/2
    ][kind];
    const clip=kind===1?[[2,-1.5,1.5]]:
      kind===3?[[0,-1.5,1.5],[1,-1.5,1.5]]:[];
    return [planeTrace(at,w,h),trace(contour(at,field,w,h,clip))];
  }

  function quadratic(a,b,degrees){
    const theta=degrees*Math.PI/180,c=Math.cos(theta),s=Math.sin(theta);
    const k=a*c*c+b*s*s, w=1/Math.max(Math.abs(c),Math.abs(s));
    const at=(t,h)=>[t*c,t*s,h];
    const points=Array.from({length:121},(_,i)=>{
      const t=w*(2*i/120-1);
      return at(t,k*t*t/2);
    });
    return [planeTrace(at,w,Math.max(.85,Math.abs(k)*w*w/2+.1)),trace(points)];
  }

  globalThis.atlasDGNormalSections={general,quadratic};
})();
