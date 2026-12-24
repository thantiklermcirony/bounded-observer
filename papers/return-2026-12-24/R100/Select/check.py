"""Internal record calculations. All trials are manufactured here."""
from itertools import product
from fractions import Fraction as F
import numpy as np
from scipy.linalg import eigh,solve_sylvester
rng=np.random.default_rng(100)
I,X,Y,Z=np.array([np.eye(2),[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
def eq(a,b):assert np.allclose(a,b,atol=1e-10,rtol=1e-10),(a,b)
def star(a):return a.conj().T
def random(n):
    return rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
def observation(n,m):
    A=np.array([random(n) for _ in range(m)])
    v,U=eigh(sum(star(q)@q for q in A))
    B=(U/np.sqrt(v))@star(U)
    return [B@star(q)@q@B for q in A]
for n in [2,3,4,6,8]:
    for _ in range(30):
        R=np.array([random(n) for _ in range(5)])
        R=np.array([star(q)@q for q in R]);R/=sum(R).trace()
        rho=sum(R)
        y=rng.uniform(-1,1,len(R))
        K=sum(t*q for t,q in zip(y,R))
        L=solve_sylvester(rho,rho,2*K)
        eq(L,star(L))
        const=sum(t*t*q.trace().real for q,t in zip(R,y))-np.trace(rho@L@L).real
        v,U=eigh(L)
        for E in [observation(n,5),[np.outer(a,a.conj()) for a in U.T]]:
            joint=np.array([[np.trace(o@r).real for r in R] for o in E])
            forecast=joint@y/joint.sum(1)
            risk=np.sum(joint*(y[None,:]-forecast[:,None])**2)
            S=[L-t*np.eye(n) for t in forecast]
            excess=sum(np.trace(rho@s@e@s).real for s,e in zip(S,E))
            eq(risk-const,excess)
        eq(excess,0)
print('150 finite sources, 300 forecast risk identities and all eigenbasis optima passed.')
for _ in range(250):
    eta=rng.uniform(.04,.97)
    c=np.sqrt(1-eta*eta)
    U,_=np.linalg.qr(rng.normal(size=(3,3)))
    a=c*U[:,0]
    d=eta**2*U[:,2]
    N=np.eye(3)-np.outer(a,a)
    eig,V=eigh(np.outer(d,d),N)
    eq(eig[-1],eta**4)
    eq(abs(V[:,-1]@U[:,2]),1)
    E=observation(2,6)
    w=np.array([e.trace().real/2 for e in E])
    t=np.array([[(e@q).trace().real for q in [X,Y,Z]] for e in E])/(2*w[:,None])
    gain=sum(w*(t@d)**2/(1+t@a))
    x,y,z=(t@U).T
    loss=sum(w*((1-x*x-y*y-z*z)+eta**2*x*x+y*y)/(1+c*x))
    eq(eta**4-gain,eta**4*loss)
print('250 rotated signal axes recovered up to sign. Full six-outcome loss identities passed.')
def update(u,v):return (u+v)/(1+u*v)
for a,b in product(range(-9,10),repeat=2):
    u,v=F(a,10),F(b,10)
    eqn=update(u,v)
    assert update(eqn,-v)==u
    assert (1-eqn**2)*(1+u*v)**2==(1-u**2)*(1-v**2)
print('361 exact reversible updates. Two biases of 3/5 give',update(F(3,5),F(3,5)))
eta=.6
for flip in [1,-1]:
    out={}
    for mask in [False,True]:
        D=np.zeros((2,2))
        direct=0
        for r,m,x,y in product([-1,1],repeat=4):
            h=m*r if mask else r
            p=(1+x*h*eta)*(1+y*flip*h*eta)/16
            D[int(x>0),int(y>0)]+=p
            direct+=p*x*r
        out[mask]=D
        eq(direct,0 if mask else eta)
    eq(out[False],out[True])
    print('Switch %+d. Fresh agreement %.3f, shared mask identical. Copied label 1.000.'%(flip,D.trace()))
rho=(I+.8*X)/2
K=.36*Z/2
eq(solve_sylvester(rho,rho,2*K),.36*Z)
def pos(H):
    vals,U=eigh(H);return (U*(vals>0))@star(U)
P=pos(K);Q=pos(K-.2*rho)
assert np.linalg.norm(P@Q-Q@P)>.1
print('One optimal squared forecast, incompatible binary thresholds, commutator norm %.9f'%np.linalg.norm(P@Q-Q@P))
