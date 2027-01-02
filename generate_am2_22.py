import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Fixed triangulation by marching tetrahedra.
n = 65
x = np.linspace(-1.3, 1.3, n)
z = np.linspace(-.4, .4, n)
Z, Y, X = np.meshgrid(z, x, x, indexing="ij")
P = np.column_stack((X.ravel(), Y.ravel(), Z.ravel()))
V = (P[:,0]**4-P[:,0]**2+P[:,1]**2)**2+.25*P[:,2]**2-.03
vertices, faces, cache = [], [], {}
def edge(a,b):
    key = tuple(sorted((a,b)))
    if key not in cache:
        t = V[a]/(V[a]-V[b])
        cache[key] = len(vertices)
        vertices.append(P[a]+t*(P[b]-P[a]))
    return cache[key]
def tri(a,b,c):
    A,B,C = (vertices[i] for i in (a,b,c))
    x,y,z = (A+B+C)/3
    q = x**4-x*x+y*y
    grad = [4*q*x*(2*x*x-1),4*q*y,.5*z]
    if np.dot(np.cross(B-A,C-A),grad)<0:
        b,c = c,b
    faces.append((a,b,c))
tetra = [(0,1,3,7),(0,3,2,7),(0,2,6,7),
         (0,6,4,7),(0,4,5,7),(0,5,1,7)]
for k in range(n-1):
    for j in range(n-1):
        for i in range(n-1):
            p = i+n*j+n*n*k
            cube = [p,p+1,p+n,p+n+1,p+n*n,
                    p+n*n+1,p+n*n+n,p+n*n+n+1]
            for t in tetra:
                ids = [cube[l] for l in t]
                a = [l for l in ids if V[l]<0]
                b = [l for l in ids if V[l]>=0]
                if len(a)==1:
                    tri(*(edge(a[0],l) for l in b))
                elif len(b)==1:
                    tri(*(edge(b[0],l) for l in a))
                elif len(a)==2:
                    u,v = (edge(a[0],l) for l in b)
                    w,s = (edge(a[1],l) for l in b)
                    tri(u,v,s); tri(u,s,w)
M = np.array(vertices)
F = np.array(faces)
fig = make_subplots(rows=1, cols=2,
    specs=[[{"type":"scene"},{"type":"xy"}]],
    column_widths=[.56,.44])
fig.add_trace(go.Mesh3d(x=M[:,0],y=M[:,1],z=M[:,2],
    i=F[:,0],j=F[:,1],k=F[:,2],intensity=M[:,2],
    opacity=.35,colorscale="Greens",
    flatshading=False,showscale=False),row=1,col=1)
def section(h):
    d = np.sqrt(max(0,.03-.25*h*h))
    cx,cy,ex,ey = [],[],[],[]
    for c in ([] if abs(h)>np.sqrt(.12) else [-d,d]):
        B = np.sqrt((1+np.sqrt(1+4*c))/2)
        A = np.sqrt(max(0,(1-np.sqrt(1+4*c))/2))
        intervals = [(-B,-A),(A,B)] if c<0 else [(-B,B)]
        for l,r in intervals:
            u = np.linspace(l,r,241)
            v = np.sqrt(np.maximum(0,c+u*u-u**4))
            cx.extend([*u,*u[::-1],l,None])
            cy.extend([*v,*(-v[::-1]),0,None])
            ex.extend([l,r]); ey.extend([0,0])
    return cx,cy,ex,ey
def traces(h):
    cx,cy,ex,ey = section(h)
    line = dict(color="#b45309",width=3)
    marker = dict(color="#b91c1c",size=6)
    return [
        go.Surface(x=[-1.3,1.3],y=[-1.3,1.3],
            z=[[h,h],[h,h]],opacity=.22,
            colorscale=[[0,"#eab308"],[1,"#eab308"]],
            showscale=False),
        go.Scatter3d(x=cx,y=cy,
            z=[h if u is not None else None for u in cx],
            mode="lines",line=line),
        go.Scatter3d(x=ex,y=ey,z=[h]*len(ex),
            mode="markers",marker=marker),
        go.Scatter(x=cx,y=cy,mode="lines",line=line),
        go.Scatter(x=ex,y=ey,mode="markers",marker=marker)]
for i,t in enumerate(traces(0)):
    fig.add_trace(t,row=1,col=1 if i<3 else 2)
frames=[]
for h in np.arange(-7,8)/20:
    frames.append(go.Frame(name=str(h),data=traces(h),
        traces=[1,2,3,4,5]))
fig.frames=frames
fig.update_layout(showlegend=False,
    scene=dict(aspectmode="data",uirevision="implicit",
        xaxis=dict(range=[-1.3,1.3]),
        yaxis=dict(range=[-1.3,1.3]),
        zaxis=dict(range=[-.4,.4])),
    xaxis=dict(range=[-1.3,1.3],title="x"),
    yaxis=dict(range=[-1.3,1.3],title="y",scaleanchor="x"),
    sliders=[dict(active=next(i for i,f in enumerate(frames)
        if float(f.name)==0),currentvalue=dict(prefix="h = "),
        steps=[dict(label=f"{float(f.name):.2f}",
            method="animate",args=[[f.name],
            dict(mode="immediate",frame=dict(duration=0,
            redraw=True),transition=dict(duration=0))])
            for f in frames])])
static = go.Figure(data=fig.data, layout=fig.layout)
static.update_layout(sliders=[])
static.write_image("am2_22_implicit_static.png",
    width=1400, height=700, scale=2)
fig.write_html("am2_19_implicit.html",include_plotlyjs=True)