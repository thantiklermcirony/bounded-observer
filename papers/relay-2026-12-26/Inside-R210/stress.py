"""Stress spectrum and trace arithmetic. Synthetic and exact checks only."""
import numpy as np
from scipy.integrate import quad
from math import pi,sqrt
from fractions import Fraction as F
import itertools
rng=np.random.default_rng(210)
def coeff(s,m,n,d):
    v=sqrt(max(0,1-4*m*m/s))
    return n*v**5+d*(10*v**3-4*v**5)
for j in range(120):
    radii=np.sort(rng.uniform(.4,4,4))
    n=rng.integers(1,5,4)
    d=rng.integers(0,4,4)
    rad=rng.integers(0,14)
    t=4*radii**2
    def G(s): return rad+sum(coeff(s,m,r,b) for m,r,b in zip(radii,n,d))
    sub=[]
    for i,x in enumerate(t):
        # Onsets supplied as interval boundaries. The two species counts are inferred.
        delta=t[i+1]-x if i<3 else x
        s=x+delta*np.array([.37,.89])
        y=[(G(k)-rad-sum(coeff(k,*entry) for entry in sub))/(1-x/k)**1.5 for k in s]
        b,a=np.linalg.solve(np.array([np.ones(2),1-x/s]).T,y)
        rD=round(b/10)
        rN=round(a+4*rD)
        assert (rN,rD)==(n[i],d[i])
        sub.append((sqrt(x)/2,rN,rD))
print('480 massive multiplicity pairs recovered with supplied onsets.')
for s in np.linspace(.2,52,43):
    data=[0.,.7,1.6,2.,2.]
    onsets=4*np.array(data)**2
    # s-u=z^2 removes the square-root singularity.
    g=lambda z:sum(max(s-z*z-t,0)**2.5 for t in onsets)
    points=[sqrt(s-t) for t in set(onsets) if 0<t<s]
    val=32/(5*pi)*quad(g,0,sqrt(s),points=points,epsrel=1e-11)[0]
    assert abs(val-sum(max(s-t,0)**3 for t in onsets))<1e-8*(1+val)
print('43 integrated scalar counts, including threshold zero and a repeated mass.')
M=[[F(20,27),-2,-48],[F(-2,9),2,32],[F(8,27),0,-16]]
det=sum(M[0][j]*(M[1][(j+1)%3]*M[2][(j+2)%3]-M[2][(j+1)%3]*M[1][(j+2)%3]) for j in range(3))
assert det==F(-64,9)
print('Radiation triple determinant',det)
# Compare the trace and explicit cycle sum after changing the basis inside mass blocks.
D=rng.normal(size=(5,5)); D=(D+D.T)/2
P=[np.diag([1,1,0,0,0]),np.diag([0,0,1,0,0]),np.diag([0,0,0,1,1])]
O=np.eye(5)
O[:2,:2]=np.linalg.qr(rng.normal(size=(2,2)))[0]
O[-2:,-2:]=np.linalg.qr(rng.normal(size=(2,2)))[0]
Dr=O.T@D@O
count=0
for n in range(2,8):
    for path in itertools.product(range(3),repeat=n):
        W=Wr=np.eye(5)
        for a in path:
            W=W@P[a]@D
            Wr=Wr@P[a]@Dr
        tt=0.
        for indices in itertools.product(*(np.flatnonzero(P[a].diagonal()) for a in path)):
            term=1.
            for j,i in enumerate(indices):
                term*=D[i,indices[j-1]]
            tt+=term
        assert abs(np.trace(W)-tt)<1e-10 and abs(tt-np.trace(Wr))<1e-10
        count+=1
print(count,'cycle traces matched direct sums and rotated blocks.')
# Two signs of one off-diagonal cannot be told apart at order two.
A=np.array([[1.,2.,3.],[2.,4.,5.],[3.,5.,6.]])
B=A.copy();B[0,1]=B[1,0]=-2
assert np.all(A*A==B*B)
print('Identical entry squares, three-cycle',A[0,1]*A[1,2]*A[2,0],B[0,1]*B[1,2]*B[2,0])
