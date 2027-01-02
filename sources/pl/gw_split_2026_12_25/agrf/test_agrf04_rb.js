/* Independent verification of the deployed interactive RB implementation.
   Optional root argument accommodates a sparse checkout. */
const fs = require("fs"), vm = require("vm"), assert = require("assert"),
      path = require("path");
const root = process.argv[2] || process.cwd();
const html = fs.readFileSync(path.join(root, "application/frontend/plots/gw_02_red_black.html"), "utf8");
const ctx = vm.createContext({});
vm.runInContext("/* Engine:" + html.split("/* Engine:")[1].split("/* UI */")[0] + "\nthis.RBTree=RBTree;", ctx);
function check(t, model) {
    const nil=t.nil, seen=new Set(), keys=[];
    assert.equal(nil.c,"B");
    assert.equal(nil.l,nil); assert.equal(nil.r,nil); assert.equal(nil.p,nil);
    if(t.root!==nil) { assert.equal(t.root.p,nil); assert.equal(t.root.c,"B"); }
    function visit(v, p, lo, hi) {
        if(v===nil) return {black:0,height:-1};
        assert(!seen.has(v)); seen.add(v);
        assert.equal(v.p,p);
        assert(lo<v.k&&v.k<hi);
        assert(v.c==="R"||v.c==="B");
        if(v.c==="R") assert(v.l.c==="B"&&v.r.c==="B");
        const l=visit(v.l,v,lo,v.k);
        keys.push(v.k);
        const r=visit(v.r,v,v.k,hi);
        assert.equal(l.black,r.black);
        return {black:l.black+(v.c==="B"?1:0),height:1+Math.max(l.height,r.height)};
    }
    const s=visit(t.root,nil,-Infinity,Infinity);
    assert.deepStrictEqual(keys,[...model].sort((a,b)=>a-b));
    assert(s.height<=2*Math.log2(model.size+1)-1+1e-10);
    for(const k of model) assert.equal(t.find(k).v.k,k);
}
function instrument() {
    const t=new ctx.RBTree();
    let rotations=0;
    for(const side of ["left","right"]) {
        const original=t[side].bind(t);
        t[side]=(x)=>{rotations++;original(x);};
    }
    return {t,step(k,add,model) {
        rotations=0;
        if(add) {
            assert.equal(t.insert(k),!model.has(k)); model.add(k);
            assert(rotations<=2,"too many insertion rotations");
        } else {
            assert.equal(t.remove(k),model.has(k)); model.delete(k);
            assert(rotations<=3,"too many deletion rotations");
        }
        check(t,model);
    }};
}
function* permutations(a) {
    if(!a.length) {yield []; return;}
    for(let i=0;i<a.length;i++) {
        for(const q of permutations([...a.slice(0,i),...a.slice(i+1)]))
            yield [a[i],...q];
    }
}
let cases=0;
for(let n=0;n<=4;n++) {
    const seq=[...Array(n).keys()];
    for(const ins of permutations(seq)) for(const del of permutations(seq)) {
        const {t,step}=instrument(),m=new Set();
        for(const k of ins) step(k,true,m);
        check(t,m);
        for(const k of del) step(k,false,m);
        assert.equal(t.root,t.nil); cases++;
    }
}
console.log("PASS",cases,"insertion/deletion permutation pairs");
let seed=26042026, random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32;};
const {t,step}=instrument(),m=new Set();
for(let i=0;i<5000;i++) step(Math.floor(random()*101)-50,random()<.52,m);
while(m.size) step(m.values().next().value,false,m);
assert.equal(t.root,t.nil);
console.log("PASS 5000 mixed operations, final draining, independent structural/color/black-height/rotation checks");
