"""Pressure orientations and resolution checks. Copies no continuum solution data."""
from itertools import product
from math import comb, prod
import numpy as np
from relation import rank, symbol, annihilator, dual_map, jet_gap

def main():
    grid=sorted((p for p in product(range(6),repeat=3) if sum(p)<=5),key=sum)
    M=np.array([[prod(comb(i,j) for i,j in zip(x,y)) for y in grid] for x in grid])
    assert M.shape==(56,56) and not np.triu(M,1).any() and (M.diagonal()==1).all()
    normals=[np.array((10,*p)) for p in grid]
    assert all(100>sum(x[1:]**2) for x in normals)
    print('56 timelike orientations, binomial interpolation determinant 1')
    assert all(rank(symbol(x))==6 for x in normals)
    assert rank(np.vstack([symbol(x) for x in normals]))==20
    print('All individual curvature ranks 6. Joint curvature rank 20')
    # Distinguishable vertical span for all the directions, including the rest axis.
    g=np.diag([1,-1,-1,-1])
    b=np.array([[0,1,0,0],[1,0,0,0],[0,0,1,0],[0,0,0,2]])
    for V in ([],[g],[g,b]):
        assert all(rank(np.array([v@x for v in V]).reshape(-1,4))==len(V) for x in normals)
        A=np.vstack([np.kron(annihilator(x,V),symbol(x)) for x in normals])
        Q=dual_map().reshape(200,10)
        assert not (A@Q).any()
        r=rank(A)
        print('Vertical dimension',len(V),'simultaneous constraint rank modulo 1009',r)
        assert r==190-20*len(V)
    # Exact patch obstruction. A nonzero column position is invertible here.
    # The three columns are H_i times a fixed vector y. Their determinant is y_j^3.
    from itertools import permutations
    for j in range(3):
        for y in product(range(-2,3),repeat=3):
            F=np.eye(3,dtype=int)*y[j]
            F[j,:]=y
            D=sum((-1)**sum(p[i]>p[k] for i in range(3) for k in range(i+1,3))*
                  prod(F[i,p[i]] for i in range(3)) for p in permutations(range(3)))
            assert D==y[j]**3
    print('375 transverse column determinants')
    for name,cost in [('Proca',lambda n:6*comb(n+3,3)+3*comb(n+3,2)-2*n-5),
                      ('Dirac',lambda n:8*comb(n+4,3))]:
        m=lambda n:jet_gap(n,0,1)-cost(n)
        t=next(n for n in range(2,100) if m(n)>0)
        assert t==(54 if name=='Proca' else 63)
        print(name,'implicit companion threshold',t,'margins',m(t-1),m(t))
if __name__=='__main__':main()
