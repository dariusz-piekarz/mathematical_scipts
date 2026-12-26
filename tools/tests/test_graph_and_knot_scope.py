"""Regression for the AGRF-05 (former GW44) source vs Reader-only dependency routing."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from ci_scope_router import catalog,route
root=Path(__file__).resolve().parents[2]
state=catalog(root)
paths={'.github/workflows/graph-and-knot-gw44.yml',
       'application/frontend/plots/gw_44_avl_rotations.html'}
r=route(state,state,paths)
assert r['scope_resolved'] and r['books']==['graph_algorithms']
assert r['compile_books']==[]
r=route(state,state,paths|{'application/frontend/preview.js'})
assert r['scope_resolved'] and r['reference_required'] and r['compile_books']==[]
gw=next(b for b in state[1]['graph_algorithms']['chapters'] if '/05-' in b)
r=route(state,state,paths|{'application/frontend/preview.js',gw})
assert r['scope_resolved'] and r['compile_books']==['graph_algorithms']
r=route(state,state,{'application/frontend/plots/unreviewed_unknown.html'})
assert not r['scope_resolved']
print('PASS: new GW44 inputs, shared Reader display, scoped source and unknown fail-closed')
