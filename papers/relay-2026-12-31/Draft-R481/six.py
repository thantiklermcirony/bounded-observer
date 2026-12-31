"""R481. Compare the six-return prediction with a direct encoded qubit.
Bounded complex integers, and an independent floating measurement check.
"""
from fractions import Fraction as F
from functools import reduce
from itertools import product
from math import prod
import numpy as np

def kron(*args):
    return reduce(np.kron,args)

def adj(a):
    return a.conj().T

def real(x):
    assert x.real==int(x.real) and abs(x.real)<2**48
    return int(x.real)

def lin(a,b):
    return real(np.vdot(a,b))

def motion(s):
    mats=[]
    for j in range(3):
        a=np.eye(6,dtype=np.complex128)
        for x in [j,j+3]:
            y=(x+1)%6
            a[x,x]=a[y,y]=0
            a[x,y]=a[y,x]=s if x==5 else 1
        assert np.array_equal(a@a,np.eye(6))
        mats.append(a)
    return mats

def traces(mats,k):
    def word(w):
        return int(np.trace(reduce(np.matmul,(mats[j] for j in w),np.eye(len(mats[0])))).real)
    return {w:word(w) for w in product(range(3),repeat=k)}

def predicted(mats,h):
    a,b,c=mats
    d=len(a)
    x,y,z=adj(a)@b,adj(b)@c,adj(c)@a
    assert np.array_equal(x@y@z,h**6*np.eye(d))
    w=[np.trace(t) for t in (x,y,z)]
    s=F(sum(real(t*t.conjugate()) for t in w),h**4)
    t=F(real(prod(w)),h**6)
    k=F(real(np.trace(x@z@y)),h**6)
    f=(d**3-5*d+d*s+2*t-k)/(6*(d**3-d))
    delta=1-s/d**2+2*t/d**3
    j=1-k/d
    assert 0<=j<=2 and delta>=0
    u,v=x,adj(z)
    assert j==F(lin(u@v-v@u,u@v-v@u),2*d*h**8)
    assert 6*(d*d-1)*(1-f)==2*(3*d*d-s)-d*d*delta-j
    assert 3*d*d-s<=6*(d*d-1)*(1-f)<=2*(3*d*d-s)
    return f,k,t

def direct(mats,h):
    d=len(mats[0])
    assert all(np.array_equal(adj(a)@a,np.eye(d)*h*h) for a in mats)
    V=kron(*mats)
    n=d**3
    I=np.eye(n,dtype=complex)
    # Rows of the permutation matrices are inverse index maps.
    def perm(*p):
        return I.reshape(d,d,d,n).transpose(*p,3).reshape(n,n)
    C=perm(2,0,1)
    assert np.array_equal(C@C,C.T)
    P=2*I-C-C.T                  # three times the code projector
    Z=P@perm(1,0,2)
    X=P@(perm(0,2,1)-perm(2,1,0))
    Y=-1j*perm(1,0,2)@X
    assert np.array_equal(P@P,3*P)
    assert np.array_equal(Z@Z,3*P)
    assert np.array_equal(X@X,9*P)
    assert np.array_equal(Y@Y,9*P)
    assert np.array_equal(Z@X,3j*Y)
    assert real(np.trace(P))==2*(d**3-d)
    # Fidelity uses the Pauli transfer diagonal, treating leakage as failure.
    q=[lin(m,V@m@adj(V)) for m in [P,Z,X,Y]]
    f=F(3*(q[0]+q[1])+q[2]+q[3],4*9*3*h**6)*F(3,2*(d**3-d))
    right=V@C
    left=C@V
    k=F(lin(adj(C)@V,right),h**6)
    t=F(lin(left,right),h**6)
    assert (f,k,t)==predicted(mats,h)
    # Independently project before and after one use of each forward device.
    w=np.exp(2j*np.pi/3)
    e=[(I+w**(-j)*C+w**(-2*j)*C.T)/3 for j in range(3)]
    table=np.array([[np.linalg.norm(y@V@x)**2/(n*h**6) for y in e] for x in e])
    assert abs(table.sum()-1)<2e-13
    p=sum(table[i,(-i)%3] for i in range(3))
    r=sum(table[i,i] for i in range(3))
    assert abs((3*p-1)*n/2-float(k))<1e-10
    assert abs((3*r-1)*n/2-float(t))<1e-10
    # Also compare all three pair-swap experiments.
    W=np.eye(d*d).reshape(d,d,d*d).transpose(1,0,2).reshape(d*d,d*d)
    for i,j in [(0,1),(1,2),(2,0)]:
        U=kron(mats[i],mats[j])
        z=np.trace(adj(mats[i])@mats[j])
        assert lin(W@U,U@W)==real(z*z.conjugate())
    return f,k,t,(1+2*k/n)/3,(1+2*t/n)/3

def sample(d,rng):
    # A rational two-level turn between signed permutations, Gaussian numerators.
    def shuffle():
        g=np.array([1,-1,1j,-1j],complex)
        return np.eye(d)[rng.permutation(d)]*g[rng.integers(0,4,d)]
    u=5*np.eye(d,dtype=complex)
    for j in range(0,d-1,2):
        u[j:j+2,j:j+2]=[[3,4j],[4j,3]]
    return shuffle()@u@shuffle()

def main():
    a,b=motion(1),motion(-1)
    count=0
    for j in range(6):
        w=traces(a,j)
        assert w==traces(b,j)
        count+=len(w)
    print("All words of length 0..5 identical:",count)
    x,y=traces(a,6),traces(b,6)
    unequal=[w for w in x if x[w]!=y[w]]
    assert len(unequal)==6 and all(abs(x[w]-y[w])==4 for w in unequal)
    print("Length 6 changed",len(unequal),"of",len(x),"ABCABC",x[(0,1,2)*2],y[(0,1,2)*2])
    for s,mats in [(1,a),(-1,b)]:
        f,k,t,p,r=direct(mats,1)
        assert f==F(46 if s==1 else 47,315) and k==2*s and t==0
        print("seam",s,"Bell",f,"loop",k,"cycle sum zero",p,"same outcome",r)
    rng=np.random.default_rng(481)
    cases=0
    for d in range(2,7):
        for j in range(8):
            mats=[sample(d,rng) for _ in range(3)]
            direct(mats,5)
            assert direct([mats[0]]*3,5)[0]==1
            one=direct([mats[0],mats[0],mats[2]],5)[0]
            z=np.trace(adj(mats[0])@mats[2])
            assert 1-one==F(2,3*(d*d-1))*(d*d-F(real(z*z.conjugate()),625))
            cases+=3
    print("Direct Pauli, cycle and pair comparison tests",cases,"dimensions 2..6")
    print("Exact arithmetic for amplitudes and traces, float check for projected probabilities")

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    main()
