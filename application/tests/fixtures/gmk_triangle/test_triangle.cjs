const fs=require("fs"),assert=require("assert");
const file=__dirname+"/gmk_13_spherical_triangle_centers.html";
const src=fs.readFileSync(file,"utf8").match(/<script id="math-core">([\s\S]*?)<\/script>/)[1],m={exports:{}};new Function("module",src)(m);
const {geometry,presets,spherePt,arc,circle,smallCircle,dot,cross,sub,add,mul,norm,unit,dist,tangent,onArc}=m.exports;
const close=(a,b,tol=2e-7)=>assert.ok(Math.abs(a-b)<tol,`${a} vs ${b}`),pts=(v)=>close(norm(v),1),line=(n,v)=>close(dot(n,v),0),unique=(x,y)=>close(dist(x,y),0);
let state=12345678;function rand(){state=(1664525*state+1013904223)>>>0;return state/2**32}
function verify(g){
 const {V,legs,G,I,K,U,H}=g;
 [G,I,K,U,...V].forEach(pts);if(H)pts(H);const h=dot(U,V[0]);assert.ok(h>0);for(const P of smallCircle(U,h,16)){pts(P);close(dot(P,U),h)}for(const v of V)close(dot(U,v),h);
 for(let i=0;i<3;i++){let l=legs[i],{a,b,c,mid,bis,sym,foot,side,normal,pole}=l;[mid,bis,sym].forEach(pts);[mid,bis,sym].forEach(P=>assert.ok(onArc(P,b,c)));close(dist(b,mid),dist(mid,c));
 const tu=tangent(a,b),tv=tangent(a,c),tm=tangent(a,mid),tb=tangent(a,bis),ts=tangent(a,sym);
 close(dot(tb,tu),dot(tb,tv));unique(ts,sub(mul(tb,2*dot(tm,tb)),tm));
 close(Math.sin(dist(b,sym))/Math.sin(dist(sym,c)),(Math.sin(dist(a,b))/Math.sin(dist(a,c)))**2,1e-5);
 line(normal.med,G);line(normal.bis,I);line(normal.sym,K);line(normal.perp,U);line(normal.perp,mid);
 close(dot(normal.perp,side),0);close(dot(normal.ext,normal.bis),0);close(dot(U,a),dot(U,b));
 assert.ok(dot(side,G)>0);assert.ok(dot(side,I)>0);assert.ok(dot(side,K)>0);close(dot(side,I),dot(legs[(i+1)%3].side,I));
 if(foot){pts(foot);line(side,foot);line(normal.alt,foot);line(normal.alt,a);close(dot(normal.alt,side),0);close(dist(a,foot),Math.asin(Math.min(1,Math.abs(dot(side,a)))));if(H)line(normal.alt,H)}
 else {assert.ok(pole);close(Math.abs(dot(side,a)),1);for(const F of [b,mid,c])close(dist(a,F),Math.PI/2)}
 for(const P of arc(a,mid,9)){pts(P);line(normal.med,P)}for(const P of circle(normal.perp,9)){pts(P);line(normal.perp,P)}
 }
}
for(const v of Object.values(presets))verify(geometry(v.map(p=>spherePt(...p))));
let count=0,rejected=0,outside=0,poles=0;
for(let k=0;k<3000;k++){
 const V=Array.from({length:3},()=>spherePt(Math.asin(2*rand()-1)*180/Math.PI,360*rand()-180)),g=geometry(V);
 if(!g){rejected++;continue}verify(g);count++;if(g.legs.some(l=>l.inside===false))outside++;if(g.legs.some(l=>l.pole))poles++;
}
const acute=geometry(presets.acute.map(p=>spherePt(...p))),right=geometry(presets.right.map(p=>spherePt(...p))),obtuse=geometry(presets.obtuse.map(p=>spherePt(...p))),oct=geometry(presets.octant.map(p=>spherePt(...p))),polar=geometry(presets.polar.map(p=>spherePt(...p))),wide=geometry(presets.wide.map(p=>spherePt(...p)));
assert.ok(acute.legs.every(l=>l.angle<Math.PI/2));close(right.legs[0].angle,Math.PI/2);assert.ok(obtuse.legs[0].angle>Math.PI/2);assert.ok(oct.legs.every(l=>l.pole)&&!oct.H);assert.ok(polar.legs.filter(l=>l.pole).length===1&&!polar.H);unique(wide.legs[0].foot,mul(wide.legs[0].mid,-1));
assert.strictEqual(geometry([[1,0,0],[0,1,0],[-1,0,0]]),null);
console.log({presets:6,random:3000,accepted:count,rejected,outside,poles});
