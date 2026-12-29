"""Reproduce the finite-sector tests in Constraint.md. Python 3.11 and NumPy."""
from fractions import Fraction as Q
from math import floor, ceil
from itertools import product
import numpy as np


def cube(L):
    cells = list(product(range(L), repeat=3))
    index = {v:i for i,v in enumerate(cells)}
    edges = []
    for v in cells:
        for a in range(3):
            z = list(v)
            z[a] = (z[a]+1) % L
            edges.append((index[v], index[tuple(z)]))
    q = [0]*len(cells)
    q[0],q[index[(L//2,0,0)]] = 1,-1
    return cells,edges,q


def div(edges, values, n):
    c = [0]*n
    for (i,j),v in zip(edges,values):
        c[i] += v
        c[j] -= v
    return c


def coulomb(edges,q):
    # Ground the last vertex. Solve exactly, allowing parallel bonds.
    n = len(q)
    A = [[Q(0)]*n for _ in range(n)]
    for i,j in edges:
        A[i][i] += 1
        A[j][j] += 1
        A[i][j] -= 1
        A[j][i] -= 1
    for i in range(n-1):
        A[i][-1] = Q(q[i])
    for i in range(n-1):
        w = A[i][i]
        assert w>0
        A[i] = [x/w for x in A[i]]
        for j in range(n-1):
            z = A[j][i]
            if j != i and z:
                A[j] = [a-z*b for a,b in zip(A[j],A[i])]
    p = [a[-1] for a in A[:-1]]+[Q(0)]
    J = [p[i]-p[j] for i,j in edges]
    assert div(edges,J,n)==q
    assert sum(v*v for v in J)==sum(u*v for u,v in zip(p,q))
    assert max(map(abs,J))<=Q(n-1,3*n)
    return J


def one_round(edges,n,f):
    """Round along cycles. The first repeated vertex closes a cycle."""
    g = f[:]
    while True:
        adj = [[] for _ in range(n)]
        for e,((i,j),x) in enumerate(zip(edges,g)):
            if x.denominator != 1:
                adj[i].append((j,e,1))
                adj[j].append((i,e,-1))
        v = next((i for i,a in enumerate(adj) if a),None)
        if v is None:
            return g
        path,seen,last = [],{},None
        while v not in seen:
            seen[v] = len(path)
            assert len(adj[v])>=2
            v,e,d = next(t for t in adj[v] if t[1]!=last)
            path.append((e,d))
            last = e
        cycle = path[seen[v]:]
        t = min(ceil(g[e])-g[e] if d==1 else g[e]-floor(g[e]) for e,d in cycle)
        assert t>0
        for e,d in cycle:
            g[e] += d*t


def decompose(edges,q,f):
    """Peel integral states until the convex remainder is integral too."""
    assert all(Q(z).denominator==1 for z in div(edges,f,len(q)))
    remaining = Q(1)
    for _ in range(len(edges)+1):
        x = one_round(edges,len(q),f)
        assert div(edges,x,len(q))==div(edges,f,len(q))
        t = min([Q(1)]+[(y-floor(y) if z>y else ceil(y)-y)
                         for y,z in zip(f,x) if y!=z])
        assert 0<t<=1
        yield remaining*t,x
        if t==1:
            return
        f = [(y-t*z)/(1-t) for y,z in zip(f,x)]
        remaining *= 1-t
    raise AssertionError("Too many pieces")


def test_exact(L):
    cells,edges,q = cube(L)
    J = coulomb(edges,q)
    for M in (0,1,2,5):
        # M=0 denotes the two-state offset ladder with spacing one.
        scale,offset = (M,Q(0)) if M else (1,Q(1,2))
        f = [scale*y+offset for y in J]
        vals = [z-floor(z) for z in f]
        opt = sum(y*y+a*(1-a)/scale**2 for y,a in zip(J,vals))/2
        E,prob,mean,EW,EW2 = Q(0),Q(0),[Q(0)]*len(edges),Q(0),Q(0)
        for s,(w,x) in enumerate(decompose(edges,q,f),start=1):
            v = [(z-offset)/scale for z in x]
            assert div(edges,v,len(q))==q
            if M:
                assert all(abs(y)<=1 and (M*y).denominator==1 for y in v)
            else:
                assert all(abs(y)==Q(1,2) for y in v)
            assert all(floor(y)<=z<=ceil(y) for z,y in zip(x,f))
            mean = [a+w*y for a,y in zip(mean,v)]
            prob += w
            E += w*sum(y*y for y in v)/2
            W = sum(v[3*i] for i,z in enumerate(cells) if z[0]==L-1)
            assert (scale*W).denominator==1
            EW += w*W
            EW2 += w*W*W
            for a in range(L):
                F = sum(v[3*i] for i,z in enumerate(cells) if z[0]==a)
                assert F == W + int(a<L//2)
        assert prob==1 and mean==J and E==opt and EW==-Q(1,2)
        assert EW2-EW**2>=Q(scale%2,4*scale**2)
        if not M:
            assert E==Q(len(edges),8)
        if M==1:
            assert E==sum(map(abs,J))/2 and EW2-EW**2==Q(1,4)
        print("L=%d levels=%2d states=%3d  energy=%s  Var(W)=%s"%
              (L,2*M+1 if M else 2,s,E,EW2-EW**2))


def torus(L):
    # Inspect the positive x bond going out of a site and likewise for y,z.
    q = np.zeros((L,)*3)
    q[0,0,0],q[L//2,0,0] = 1,-1
    a = 4*np.sin(np.pi*np.arange(L)/L)**2
    lam = a[:,None,None]+a[None,:,None]+a[None,None,:]
    lam[0,0,0] = 1
    ph = np.fft.fftn(q)/lam
    assert abs(ph[1,0,0]*a[1]-2)<1e-11
    p = np.fft.ifftn(ph).real
    J = np.stack([p-np.roll(p,-1,axis=d) for d in range(3)])
    b = sum(J[d]-np.roll(J[d],1,axis=d) for d in range(3))
    assert np.max(abs(b-q))<1e-11
    assert abs(J).max()<1/3
    assert np.max(abs(J[0].sum(axis=(1,2))-np.where(np.arange(L)<L//2,.5,-.5)))<1e-10
    S = abs(J).sum()
    E = (J*J).sum()/2
    assert L/2-1e-9<=S<=1.5*L+1e-9 and E<=3
    assert abs(2*E-(p*q).sum())<1e-11
    extra = []
    for M in (1,L,L*L):
        f = np.mod(abs(J)*M,1)
        d = np.sum(f*(1-f))/(2*M*M)
        assert E+d >= S/(2*M)-1e-9 and d<=S/(2*M)+1e-9
        if M==1:
            assert abs(E+d-S/2)<1e-9
        extra.append(d)
    print("%2d    %.6f   %.6f    %.6f    %.6f     %.6f"%
          (L,S/L,E,E+extra[0],E+extra[1],E+extra[2]))


if __name__=="__main__":
    assert __debug__
    print("Exact mixtures and winding. L=2 uses parallel bonds.")
    for side in (2,4):
        test_exact(side)
    print("Minimum expected bare energy with prescribed Coulomb mean")
    print(" L    flow/L     real        M=1         M=L          M=L^2")
    for side in (4,8,16,32,64):
        torus(side)
    print("All finite checks passed. Constructed examples only.")
