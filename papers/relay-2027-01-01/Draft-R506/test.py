"""Reproducible examples for Records and Trial. No hardware data."""
from itertools import product
from math import exp, log, sqrt
from fractions import Fraction as Q
import numpy as np
rng=np.random.default_rng(2661506)
TOL=2e-9
def check(a,b):
    np.testing.assert_allclose(a,b,rtol=TOL,atol=TOL)
def ge(x):
    assert x >= -TOL, x
def roots(u,v,l,p):
    a=1-2*u
    B=1-4*u+4*v
    cap=(B-a*a)*(p-p*p-l)
    ge(B-a*a)
    ge(p-p*p-l)
    ge(l)
    ge(1-p-l-B)
    ge(cap-max(0.,abs(a)*p-l)**2)
    ge(1-4*l-max(0.,2*sqrt(max(0.,B))-1)**2)
    # Nearest point in [-l,l] to the unconstrained covariance center.
    k=np.clip(a*p,-l,l)
    W=np.array([[1,a,p],[a,B,k],[p,k,p-l]])
    S=np.array([[1,1,-1],[1,-1,-1],[0,0,2]])/2
    H=S@W@S.T
    ge(np.min(H))
    ge(np.linalg.eigvalsh(H)[0])
    return H

def positive_columns(H):
    # Peel off at most three nonnegative outer products. At least one
    # pivot leaves an entrywise nonnegative Schur complement.
    M=H.copy()
    cols=[]
    for _ in range(3):
        for j in range(3):
            if M[j,j]<1e-12: continue
            w=M[:,j]/sqrt(M[j,j])
            remainder=M-np.outer(w,w)
            if min(remainder.flatten()) < -1e-10: continue
            ge(min(w))
            cols.append(w.clip(min=0))
            M=remainder
            break
        else: break
    check(M,0)
    V=np.array(cols)
    check(V.T@V,H)
    return V.sum(1)**2,V/V.sum(1)[:,None]

def features(weights,L):
    w=L[:,0]-L[:,1]
    c=L[:,2]
    f=(1-w)/2
    return weights@np.array([f,f*f,c*(1-c),c]).T

def realize(target):
    H=roots(*target)
    prob,L=positive_columns(H)
    check(prob.sum(),1)
    check(features(prob,L),target)
    u,v,l,p=target
    ge(p-l)
    ge(4*v-p+l)
    ge(4*(u-v)-p-l)

for _ in range(500):
    L=rng.dirichlet(np.ones(3),size=6)
    params=features(rng.dirichlet(np.ones(6)),L)
    realize(params)
    u,v,l,p=params
    a,B=1-2*u,1-4*u+4*v
    c=(1-sqrt(max(0,1-4*l)))/2
    phi=(1+a/sqrt(B))/2
    T=np.array([[(1-c+s)/2,(1-c-s)/2,c] for s in (sqrt(B),-sqrt(B))])
    ge(T.min())
    check(features(np.array([phi,1-phi]),T),[u,v,l,c])
    realize([u,v,l,c])
for i in range(13):
    for j in range(13-i):
        realize(features(np.ones(1),np.array([[i,j,12-i-j]])/12))
print("Static data. Rebuilt 500 mixtures, 500 lower endpoints and 91 singletons.")
# A compressed record can be impossible even if each frequency lies in [0,1].
try:
    roots(.1,.1,.10,.10)
except AssertionError:
    print("Rejected inconsistent statistics.")
else:
    raise AssertionError("negative control")
count=0
for i in range(13):
    for j in range(i+1):
        for k in range(2*(i-j)+1):
            U,V,L=Q(i,12),Q(j,12),Q(k,12)
            C=min(4*V,4*(U-V)-2*L)
            r=[L,V-C/4,C,U-V-L/2-C/4]
            assert min(r)>=0
            for z in (Q(0),Q(1,3),Q(1)):
                rows=[[Q(1,2),0,1,1],[1,1,0,0],[Q(1,2),Q(1,4),0,z],[1,0,0,0]]
                vals=[sum(a*b for a,b in zip(r,col)) for col in zip(*rows)]
                assert vals==[U,V,L,L+z*C]
                assert (C==0)==(V==0 or 2*L==4*(U-V))
                count+=1
print(count,"exact nonnegative generator realizations. Both collapse cases checked.")
I=np.eye(2)
X=I[::-1].copy()
Z=np.diag([1.,-1.])
Y=1j*X@Z
def channel(K,x):
    return sum(v@x@v.conj().T for v in K)
def effect(K,x):
    return sum(v.conj().T@x@v for v in K)

# Derive raw counts from a full non-product Kraus map, without masks.
def prob(K,S):
    W=np.eye(len(S))
    return sum(np.trace(channel(K,(W+sgn*S)/2)@(W-sgn*S)/2)
               for sgn in (-1,1)).real/len(S)
for _ in range(96):
    K=np.linalg.qr(rng.normal(size=(16,4)))[0].reshape(4,4,4)
    E=np.zeros(3)
    for P,Qa,i,j in product((X,Z),(X,Z),(-1,1),(-1,1)):
        out=channel(K,np.kron(I+i*P,I+j*Qa)/4)
        for h,k in product((-1,1),repeat=2):
            E[int(i!=h)+int(j!=k)]+=np.trace(out@np.kron(I+h*P,I+k*Qa)/4)/16
    check(E.sum(),1)
    v=E[2]
    u=E[1]/2+v
    l=prob(K,np.kron(Y,Y))/2
    p=prob([np.kron(x,I) for x in K],np.kron(np.kron(Y,I),Y))/2
    p+=prob([np.kron(x,I) for x in K],np.kron(np.kron(I,Y),Y))/2
    for q in (p-l,4*v-p+l,4*(u-v)-p-l): ge(q)
print("96 arbitrary real pair channels checked with raw preparations and protected readings.")

# Compress complex channels only after generating them, so plane leakage
# and transfer between real symmetric and imaginary directions are present.
for d in (2,3,5,8):
    for _ in range(80):
        z=rng.normal(size=(4*d,d))+1j*rng.normal(size=(4*d,d))
        K=np.linalg.qr(z)[0].reshape(4,d,d)[:,:2,:2]
        q,x,y,r=[np.trace(V@channel(K,V)).real/2 for V in [I,X,Y,Z]]
        surv=[]
        for S,h in product([X,Z],[1,-1]):
            P=(I+h*S)/2
            surv.append(np.trace(P@channel(K,P)).real)
        f=1-np.mean(surv)
        check(f,1-q/2-(x+r)/4)
        ge(4*f-1+y)
        bell=np.eye(2).reshape(4)/sqrt(2)
        J=channel([np.kron(I,L) for L in K],np.outer(bell,bell))
        Jt=J.reshape(2,2,2,2).transpose(2,1,0,3).reshape(4,4)
        check(bell@J@bell,(q+x+r+y)/4)
        check(bell@Jt@bell,(q+x+r-y)/4)
        if np.linalg.eigvalsh(Jt)[0]>=0:
            ge(4*f-1-abs(y))
        for a in (x,-r,1,-1):
            ge(24*f*f-abs(a-a*(3*y-y**3)/2))
print("320 complex channels in dimensions 2, 3, 5 and 8. Corner and recovery tests passed.")
# Actual two-copy recurrence in Bell coordinates.
for w in range(51,101):
    s=w/100
    for _ in range(200):
        p=[s]+[(1-s)/3]*3
        keep=ok=0.
        for i,j in product(range(4),repeat=2):
            if (i//2)==(j//2):
                keep+=p[i]*p[j]
                if i==j and i<2: ok+=p[i]*p[j]
        nxt=ok/keep
        assert abs(nxt-(10*s*s-2*s+1)/(8*s*s-4*s+5))<1e-12
        ge(nxt-s)
        s=nxt
    check(s,1)
print("50 starting fidelities and 10,000 recurrence steps passed.")
# Shared-event example at t=1.
for P in [.2,.4,.6]:
    print("Protected rate %.2f, flip probability %.8f"%(P,(1-exp(-2*P))/2))
print("Illustrative joint rejection thresholds",*[round(x*sqrt(log(160)/200000),8) for x in (1.5,5.5,3.5)])
