"""R577. Direct matrix tests for the finite sign certificate."""
import itertools
from math import sqrt,ceil,log
import numpy as np
if not __debug__:
    raise RuntimeError("Enable assertions")
rng=np.random.default_rng(576577)
def adj(x): return x.conj().T
def near(u,v): assert np.allclose(u,v,rtol=0,atol=2e-10),(u,v)
def dot(u,v): return np.vdot(u,v).real
def p(u): return dot(u,u)
def vec(n):
    y=rng.normal(size=n)+1j*rng.normal(size=n)
    return y/sqrt(p(y))
def sphere(n):
    y=rng.normal(size=n)
    return y/sqrt(p(y))
def mat(n):
    Y=(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))/sqrt(2*n)
    return (Y+adj(Y))/2
def cert(A,X,m,h,s):
    v,w=-X@h,-X@m
    t=dot(v,A@w)
    T=dot(h,A@m)
    loss=sum((s*s+1)*p(s*m-2*e*v)-p((s*A+e*X)@(s*m-2*e*v)) for e in (-1,1))/2
    slack=p(s*s*A@m-2*X@v-(s*s+1)*h)+s*s*p(w-2*A@v)
    near(slack+loss,(s*s+1)*(1+2*s*s*(1-T))-8*s*s*t)
    assert slack>=0
for n in (2,3,8,11):
    for _ in range(100):
        cert(mat(n),mat(n),vec(n),vec(n),rng.uniform(.05,4.))
print('400 random Hermitian tests of the exact identity, with either sign of the power deficit.')

pauli=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
base=np.kron(pauli,np.eye(2))
pilot=np.array([1.,0,0,1])/sqrt(2.)
pair=np.outer(pilot,pilot)
def pencil(r):
    H=pair-r*(np.eye(4)-pair)
    zero=np.zeros((4,4))
    return np.array([np.kron(np.diag([1,r]),a) for a in base]+[np.block([[zero,H],[H,zero]])])
def test(F,g):
    A,B,C=F[:3]
    m,h=B@g,1j*C@g
    near(dot(h,A@m),1)
    frames=np.array([g]+[a@g for a in F])
    near(frames.conj()@frames.T,np.eye(len(F)+1))
    def score(x):
        M=sum(a*b for a,b in zip(x,F))
        v,w=2j*x[2]*g-M@h,2*x[1]*g-M@m
        near(v,1j*C@M@g)
        near(w,B@M@g)
        near(M@M@g,(x@x)*g)
        near(dot(v,A@w),np.vdot(C@M@g,A@B@M@g).imag)
        return dot(v,A@w)
    E=np.eye(len(F))
    q=np.array([[.25*(score(x+y)-score(x-y)) for x in E] for y in E])
    for _ in range(120):
        x=sphere(len(F))
        M=sum(a*b for a,b in zip(x,F))
        near(score(x),x@q@x)
        assert max(abs(np.linalg.eigvalsh(M)))<=1+1e-12
        s=rng.uniform(.2,4.)
        v=2j*x[2]*g-M@h
        for e in (-1,1):
            z=s*m-2*e*v
            assert (s*s+1+2*s*e*x[0])*p(z)>=p((s*A+e*M)@z)-1e-10
    return q
near(test(base,pilot),np.eye(3))
launch=np.r_[pilot,np.zeros(4)]
for r in [0,.125,.25,.375,.5]:
    F=pencil(r)
    Q=test(F,launch)
    near(Q,np.diag([1.,1.,1.,r**3]))
    cert(F[0],F[3],F[1]@launch,1j*F[2]@launch,2)
    print('four directions, lower block scale %.3f, least signed score %.9f, uniform mean %.9f'%(r,Q[3,3],np.trace(Q)/4))
near(Q[3,3],1/8)
near(np.trace(Q)/4,25/32)
# Direction law with unequal weights. Rotating the pencil and recomputing
# the covariance spectrum verifies the mean bound independently of the axes.
for _ in range(300):
    Z=rng.normal(size=(4,8))
    R=Z@Z.T/np.sum(Z**2)
    assert np.trace(R@Q)<=1-.875*np.linalg.eigvalsh(R)[0]+1e-12
print('300 anisotropic covariance bounds passed.')
# Losing the power test can conceal four directions even at score one.
bad=pencil(1.)
near(np.vdot(bad[2]@bad[3]@launch,bad[0]@bad[1]@bad[3]@launch).imag,1.)
amp=max(abs(np.linalg.eigvalsh((bad[0]+bad[3])/sqrt(2.))))
near(amp,sqrt(2.))
print('Dropping calibration allows score 1 in four directions. Mixed gain %.9f.'%amp)
# A 4-dimensional Clifford alternative attaining a negative signed score.
G=np.array([np.kron(pauli[2],a) for a in base]+[np.kron(pauli[0],np.eye(4))])
near(test(G,launch),np.diag([1,1,1,-1]))
print('Clifford control. Triple sign on pilot +1, after fourth axis -1.')
for T in (1.,.995,.98,.92):
    beta=(1+sqrt(2*(1-T)))**2/8
    ceiling=(3+beta)/4
    n=ceil(2*log(1/.01)/(.95-ceiling)**2)
    print('T at least %.3f, outside ceiling %.6f, isotropic 4+ ceiling %.6f, fixed sample size for .95 at 1%% %d'%(T,beta,ceiling,n))
# Threshold statement assumes independent [-1,1] observations and fixed design.
