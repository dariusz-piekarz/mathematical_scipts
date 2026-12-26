import itertools as I,collections as C,re,json
from pathlib import Path
src=next(Path('sources/pl/gw_split_2026_12_25/legacy/chapters/pl/graph_and_knot_theory').glob('01-*.tex')).read_text()
dst=Path('sources/pl/gw_split_2026_12_25/grf/01-podstawy-teorii-grafow.tex').read_text()
# Exact unchanged proof, example, TikZ environments; stable labels.
for env in ('proof','przyklad','tikzpicture'):
 old=re.findall(r'\\begin\{'+env+r'\}.*?\\end\{'+env+r'\}',src,re.S)
 new=re.findall(r'\\begin\{'+env+r'\}.*?\\end\{'+env+r'\}',dst,re.S)
 assert not (C.Counter(old)-C.Counter(new)),env
 print(env,'preserved',len(old),'new',len(new)-len(old))
old=set(re.findall(r'\\label\{([^}]+)\}',src));labels=re.findall(r'\\label\{([^}]+)\}',dst)
assert old<=set(labels) and len(labels)==len(set(labels))
print('labels preserved',len(old),'new',len(labels)-len(old))
for r in re.findall(r'\\(?:eqref|ref)\{([^}]+)\}',dst):assert r in labels,r
print('all local refs resolve')
# Multigraph endpoint multiplicities versus brute bijection on edge indices.
pairs=list(I.combinations_with_replacement(range(2),2))
gs=[(c,tuple(p for p,m in zip(pairs,c) for _ in range(m))) for c in I.product(range(3),repeat=3)]
n=0
for c,E in gs:
 for d,F in gs:
  if len(E)!=len(F):continue
  for f in I.permutations(range(2)):
   mapped=tuple(tuple(sorted((f[u],f[v]))) for u,v in E)
   condition=all(C.Counter(mapped)[p]==d[j] for j,p in enumerate(pairs))
   possible=any(all(mapped[i]==F[j] for i,j in enumerate(g)) for g in I.permutations(range(len(F))))
   assert possible==condition,(E,F,f)
   n+=1
print('multigraph cases',n)
# Exhaustive connected simple graphs through 5 vertices, automorphisms explicitly enumerated.
n=0;ec=0;arc=0
for k in range(2,6):
 ps=list(I.combinations(range(k),2));perms=list(I.permutations(range(k)))
 for m in range(1,1<<len(ps)):
  E={p for i,p in enumerate(ps) if m>>i&1}
  neighbors=[set() for _ in range(k)]
  for u,v in E:neighbors[u].add(v);neighbors[v].add(u)
  reach={0};front=[0]
  while front:
   for v in neighbors[front.pop()]-reach:reach.add(v);front.append(v)
  if len(reach)!=k:continue
  aut=[f for f in perms if {tuple(sorted((f[u],f[v]))) for u,v in E}==E]
  u,v=next(iter(E));ou={f[u] for f in aut};ov={f[v] for f in aut}
  vt=len(ou)==k
  et=len({tuple(sorted((f[u],f[v]))) for f in aut})==len(E)
  at=len({(f[u],f[v]) for f in aut})==2*len(E)
  if vt:assert len(set(map(len,neighbors)))==1
  if at:assert vt and et;arc+=1
  if et and not vt:
   assert ou.isdisjoint(ov) and ou|ov==set(range(k))
   assert all((u in ou and v in ov) or (v in ou and u in ov) for u,v in E)
   ec+=1
  n+=1
print('connected simple graph cases',n,'edge not vertex transitive',ec,'arc transitive',arc)
print('PASS')
