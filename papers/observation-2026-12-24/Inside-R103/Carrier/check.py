"""Finite-register and packet checks for the addressed reader."""
import numpy as np
from math import pi, sqrt
from itertools import permutations
from decimal import Decimal as D
d=8
w=np.array([884,3094,4760,4250,2380,833,168,15])/16384
c=np.sqrt(w[:-1]*w[1:]);s=c.sum()
I=np.eye(2*d,dtype=complex)
def adj(A):return A.conj().T
def near(x,y):assert np.allclose(x,y,rtol=2e-9,atol=2e-9)
def projector(x):return np.outer(x,x.conj())
def Fourier(n):return np.exp(2j*pi*np.outer(np.arange(n),np.arange(n))/n)/sqrt(n)
def step(x):return (0.0 if x<=-1 else 1.0 if x>=1 else .5+.75*x-.25*x**3)
def deriv(x):return 0.0 if abs(x)>=1 else .75*(1-x*x)
rng=np.random.default_rng(103)
for B in [np.eye(d),Fourier(d)]:
    # Negative eigenprojector of a dressed swap.
    P=[projector(np.r_[np.eye(d)[:,j],-B[:,j]]/sqrt(2)) for j in range(d)]
    N=[projector(I[:,j]) for j in range(d)]
    for i,j in permutations(range(d),2):
        near(P[i]@P[j],0);near(P[i]@N[j],0)
    gates=[I-2*r for r in P]
    # All permutations by dynamic programming over prefix subsets.
    A={0:I}
    for mask in range(1,2**d):
        for j in range(d):
            if mask&(1<<j):
                V=gates[j]@A[mask^(1<<j)]
                near(A.setdefault(mask,V),V)
    near(V[:d,:d],0);near(V[d:,:d],B)
    def G(rs,phi):
        T=I
        for j,r in enumerate(rs):
            T=(I+np.expm1(-1j*pi*step(r-2))*P[j])@(I+np.expm1(-1j*phi*j*step(r+2))*N[j])@T
        return T
    # Matrix connection i (partial G) G^dagger tested on overlapping smooth profiles.
    for _ in range(24):
        phi=rng.uniform(.1,2)
        rs=rng.choice([-2.,2.],d)+rng.uniform(-.9,.9,d)
        Y=G(rs,phi)
        near(Y@adj(Y),I)
        for j in range(d):
            h=1e-6*np.eye(d)[j]
            dG=(G(rs+h,phi)-G(rs-h,phi))/(2e-6)
            expect=deriv(rs[j]-2)*pi*P[j]+deriv(rs[j]+2)*phi*j*N[j]
            assert np.max(abs(1j*dG@adj(Y)-expect))<2e-8
    S=0
    for l in range(9):
        phi=2*pi*l/9
        W=G([5.]*d,phi)
        near(G([-5.]*d,phi),I)
        u=W@np.r_[np.sqrt(w),np.zeros(d)]
        near(u[:d],0);near(u[d:],B@(np.sqrt(w)*np.exp(-1j*phi*np.arange(d))))
        S+=np.dot(abs(u[d:])**2,np.cos(2*pi*np.arange(d)/d-phi))/9
    print('Mean cosine %.10f.'%abs(S))
    if np.allclose(B,np.eye(d)):near(S,0)
    else:near(S,s)
print('All 40320 orders in both settings checked by prefix induction. 384 simultaneous partial derivatives matched.')
# Distinct residual labels destroy the off-diagonal phase amplitudes in the reader.
for phi in np.arange(9)*2*pi/9:
    u=np.sqrt(w)*np.exp(-1j*phi*np.arange(d))
    near((Fourier(d)@(projector(u)*np.eye(d))@adj(Fourier(d))).diagonal(),1/d)
print('Orthogonal hidden records leave uniform Fourier outputs.')
# Upper round the packet estimate; 22/7 exceeds pi, decimals have slack.
b,T,R=D('.0002'),D('1e8'),D(4)
def spread(m):
    return ((D(22)/(14*b))**2+D(1)/(4*m*m)+(T*b/m)**2).sqrt()
delta=sum(((spread(2)+spread(m))/(D('.3')*T-R))**2 for m in range(2,10))
eta=4*delta.sqrt()
assert eta<D('.009') and eta**2<D('.0001')
assert s>.91564 and D('.91564')-2*eta>D('.8976')
print('Packet bound: delta < %.9f, eta < 0.009, error < 0.0001, mean cosine > 0.8976.'%(float(delta)+1e-9))
