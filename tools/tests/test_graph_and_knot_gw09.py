"""Exact finite curvature sums on actual sphere rotations."""
from fractions import Fraction
from itertools import product
from test_graph_and_knot_topology_laplacian_planarity import edge_pairs, is_connected, planar_rotation


def curvature(n, edges, faces):
    deg=[0]*n
    for u,v in edges:
        deg[u]+=1;deg[v]+=1
    assert min(deg)>0
    k=[Fraction(1)-Fraction(d,2) for d in deg]
    counts=[0]*n
    for face in faces:
        assert face
        for u,v in face:
            counts[u]+=1
            k[u]+=Fraction(1,len(face))
    assert counts==deg
    assert sum(k)==2
    return k


def audit():
    graphs=faces_checked=corners=0
    for n in range(2,6):
        E=edge_pairs(n)
        for mask in range(1<<len(E)):
            edges=[e for j,e in enumerate(E) if mask>>j&1]
            if not is_connected(n,edges):
                continue
            faces,face_of=planar_rotation(n,edges)
            if faces is None:
                continue
            k=curvature(n,edges,faces)
            graphs+=1
            faces_checked+=len(faces)
            corners+=sum(map(len,faces))
    tetra=edge_pairs(4)
    faces,_=planar_rotation(4,tetra)
    assert curvature(4,tetra,faces)==[Fraction(1,2)]*4
    # Explicit oriented sphere faces of a cube, not searched by formula.
    # Label bottom 0,1,2,3 and top 4,5,6,7 cyclically.
    cycles=[[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]]
    cube_faces=[list(zip(c,c[1:]+c[:1])) for c in cycles]
    cube_edges=sorted({tuple(sorted(e)) for f in cube_faces for e in f})
    assert len(cube_edges)==12
    assert len({e for f in cube_faces for e in f})==24
    assert curvature(8,cube_edges,cube_faces)==[Fraction(1,4)]*8
    # The repeated vertex of P3 counts twice in its only face.
    path=[(0,1),(1,2)]
    f,_=planar_rotation(3,path)
    assert curvature(3,path,f)==[Fraction(3,4),Fraction(1,2),Fraction(3,4)]
    print(f"local Euler curvature: {graphs} connected sphere rotations, {faces_checked} faces, {corners} corners; K4, cube, P3 PASS")


if __name__=="__main__":
    audit()
