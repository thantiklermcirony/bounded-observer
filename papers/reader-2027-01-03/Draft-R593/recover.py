"""End-to-end angular recovery from differences of frequency jets.
Target: two unknown angular populations; known mass shell, density and second moment.
Only the forward generator can see the populations. The inverse uses linear systems.
"""
from fractions import Fraction as F
from itertools import product
from random import Random
from math import comb
from moments import dyad,polynomials,jets
import numpy as np

def directions():
    rng=Random(5931)
    return [tuple(rng.randint(-5,5) for _ in range(3)) for _ in range(9)]
def tetra(basis):
    # Four tetrahedral momenta transformed by an orthogonal matrix.
    return [(F(1),dyad(*(basis@np.array([x,y,x*y],dtype=object))))
            for x,y in product([-1,1],repeat=2)]
def solve(rows):
    rows=[list(map(F,row)) for row in rows]
    n=len(rows)
    for j in range(n):
        k=next(i for i in range(j,n) if rows[i][j])
        rows[k],rows[j]=rows[j],rows[k]
        rows[j]=[e/rows[j][j] for e in rows[j]]
        for i in range(n):
            if i==j:continue
            rows[i]=[x-rows[i][j]*u for x,u in zip(rows[i],rows[j])]
    return [row[-1] for row in rows]
def recover(observations):
    # Both populations have M2=4I. Unknown Delta M4 therefore has zero trace.
    cols=polynomials(4)
    table=[]
    for alpha in polynomials(2):
        row=[0]*15
        for j in range(3):
            v=list(alpha);v[j]+=2
            row[cols.index(tuple(v))]=1
        table.append(row+[0])
    for (a,b,c),coeff in observations:
        row=[comb(4,i)*comb(4-i,j)*a**i*b**j*c**k for i,j,k in cols]
        # b_probe=7, coupling 1/3, E=2; coefficient -7/1728.
        table.append(row+[-coeff*F(1728,7)*(a*a+b*b+c*c)**2])
    return dict(zip(cols,solve(table)))
def truth(C,alpha):
    i,j,k,l=[a for a in range(3) for _ in range(alpha[a])]
    return sum(w*M[i,j]*M[k,l] for w,M in C)
def main():
    # Use a rational orthogonal matrix with one fixed vector.
    R=np.array([[1,-4,-8],[-4,7,-4],[-8,-4,1]],dtype=object)*F(1,9)
    assert (R.T@R==np.eye(3,dtype=int)).all()
    A=tetra(R);B=tetra(np.eye(3,dtype=int))
    obs=[]
    for n in directions():
        x=jets(A,n,4);y=jets(B,n,4)
        assert x[:-1]==y[:-1]
        obs.append((n,x[-1]-y[-1]))
    est=recover(obs)
    assert all(v==truth(A,k)-truth(B,k) for k,v in est.items())
    print('Nine paired frequency series recovered all 15 fourth-moment differences exactly')
    print('Nonzero components',sum(x!=0 for x in est.values()),'Delta M400',est[4,0,0])
    # Every sign bias has identical metric moments but a different third moment.
    for bias in [F(-1),F(-1,3),F(0),F(1,2),F(1)]:
        points=[(x,y,z) for x,y,z in product([-1,1],repeat=3)]
        weights=[(1+bias*x*y*z)/2 for x,y,z in points]
        assert all(sum(t*w[j] for t,w in zip(weights,points))==0 for j in range(3))
        assert all(weights[i]+weights[7-i]==1 for i in range(4))
        assert sum(t*x*y*z for t,(x,y,z) in zip(weights,points))==4*bias
    print('Five distinct sign biases, same even distribution, zero momentum, differing third moments')
if __name__=='__main__':main()
