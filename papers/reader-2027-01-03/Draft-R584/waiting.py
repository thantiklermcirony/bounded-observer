"""Exact waiting laws and numerical memory tests for Waiting.md."""
from fractions import Fraction as F
from math import comb, pi
import numpy as np
from itertools import product
rng=np.random.default_rng(58401)
dag=lambda x:x.conj().T

def mix(f,r):
    n=len(f)
    assert sum(f)==1 and min(f)>=0 and r>0
    g=[r**j*a for j,a in enumerate(f)]+[0]
    w=[g[i]-g[i+1] for i in range(n)]
    A=[sum(r**(-i) for i in range(d)) for d in range(1,n+1)]
    v=[x*y for x,y in zip(w,A)]
    assert sum(v)==1
    for j in range(n):
        assert f[j]==sum(v[i]/A[i] for i in range(j,n))/r**j
    return v

def tail(n,k,p):
    a,b=p.numerator,p.denominator
    return F(sum(comb(n,j)*a**j*(b-a)**(n-j) for j in range(k,n+1)),b**n)
def law(h):
    assert h[0]+h[-1]+2*sum(h[1:-1])==1
    return [a+b for a,b in zip(h,h[1:])][::-1]
def unitary(d):
    x=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    return np.linalg.qr(x)[0]
def close(a,b,tol=4e-11):
    assert np.max(np.abs(np.array(a)-np.array(b)))<tol
def model(D):
    # Fixed m=2. Columns are fully specified in the known ladder basis.
    H=np.zeros((2*D,2*D))
    for j in range(1,D):
        H[D+j-1,D+j-1]=H[j,j]=2*j-.5
        H[D+j-1,j]=H[j,D+j-1]=.5
    H[-1,-1]=2*D-1
    return H
def prop(H,t):
    w,v=np.linalg.eigh(H)
    return (v*np.exp(-1j*pi*t*w))@dag(v)
def probabilities(B,s,N):
    g=[]
    for _ in range(N):
        t=B@s@dag(B)
        g.append(np.trace(s-t).real)
        s=t
    return np.array(g)
def cone():
    n=0
    for r in [F(1,2),F(1,5),F(2,3),F(9,10)]:
        for d in range(1,17):
            A=[sum(r**(-i) for i in range(j+1)) for j in range(d)]
            for _ in range(6):
                v=list(map(int,rng.integers(1,100,d)))
                v=[F(x,sum(v)) for x in v]
                f=[sum(v[i]/A[i] for i in range(j,d))/r**j for j in range(d)]
                assert mix(f,r)==v
                n+=1
    print('Rational mixture inversions',n)
    for _ in range(150):
        d=int(rng.integers(3,15))
        r=rng.uniform(.3,.9)
        j=rng.integers(0,7,d)
        s=np.diag(r**j/sum(r**j))
        labels=np.r_[j,j+1]
        U=np.zeros((2*d,2*d),complex)
        for z in set(labels):
            ii=np.flatnonzero(labels==z)
            U[np.ix_(ii,ii)]=unitary(len(ii))
        B=U[:d,d:]
        f=probabilities(B,s,7)
        g=r**np.arange(7)*f
        a=np.cumsum(r**(-np.arange(7)))
        v=(g-np.r_[g[1:],0])*a
        close(sum(v),1)
        assert min(v)>-1e-10
        close(f,[sum((v/a)[k:])/r**k for k in range(7)])
    print('Stationary transfer matrices with degenerate labels',150)

def hidden():
    base=[F(x,93) for x in (32,16,8,4,2,1)]
    alt=[F(x,93) for x in (32,16,1,11,2,1)]
    r=F(1,2)
    assert mix(law(base),r)==[0]*4+[1]
    assert min(mix(law(alt),r))<0
    H=model(5)
    fc=law(alt)
    assert fc==[F(x,93) for x in (3,13,12,17,48)]
    assert sum(max(0,(y-2*x)/3) for x,y in zip(fc,fc[1:]))==F(7,93)
    s=np.diag([float(x) for x in fc[::-1]])
    B=prop(H,1)[:5,5:]
    close(probabilities(B,s,5),list(map(float,fc)))
    # A matrix-unit basis for the inserted local superoperator, including
    # the two input diagonal port sectors correlated with the hidden system.
    n=0
    for h in [base,alt]:
        state=np.diag(list(map(float,h[:-1]+h[1:])))
        close(state@H,H@state)
        close(state.trace(),1)
        close(state[5:,5:].trace(),1/3)
    for t in np.linspace(0,4,65):
        U=prop(H,t)
        for b,i,j in product(range(2),repeat=3):
            out=[]
            for h in [base,alt]:
                m=np.diag(list(map(float,h[b:b+5])))
                u=U[:,5*i:5*(i+1)]
                v=U[:,5*j:5*(j+1)]
                out.append(np.einsum('abcb->ac',(u@m@dag(v)).reshape(2,5,2,5)))
            close(*out)
            n+=1
    print('Full one-interval comparisons across initial interventions',n)
    print('Failures after j=0,1,2,3,4 successes, numerator over 93')
    print('Independent',list(int(x*93) for x in law(base)))
    print('Correlated ',list(int(x*93) for x in fc))
    print('Violation, lower bound on trace distance',F(7,93))
    # Fixed number of independent informative observations, with a hard cap.
    for n in range(400,850,5):
        k=2*n//3
        while tail(n,k,F(2,3))>F(1,100):k+=1
        if tail(n,k,F(61,81))>=F(991,1000):break
    assert n<845
    p0=tail(n,k,F(2,3))
    power=tail(n,k,F(61,81))*tail(900,n,F(81,93))
    assert p0<F(1,100) and power>F(99,100)
    print('Max 900 trials, score threshold %d of first %d informative'%(k,n))
    print('False positive <= %.10f, power %.10f'%(float(p0),float(power)))
    # Worst comparison of the two full probability vectors with exact data.
    print('Total variation of the two stopping laws',sum(abs(x-y) for x,y in zip(law(base),fc))/2)

def delayed():
    # Variant with an arbitrary number of indistinguishable waits.
    # D=6k+1, 4k modified central charges with period 4.
    test=0
    for k in range(1,9):
        d=6*k+1
        r=F(d-1,d)
        x=[r**j for j in range(d+1)]
        c=x[0]+x[-1]+2*sum(x[1:-1])
        h=[y/c for y in x]
        b=r**d/(2*c)
        v=h[:]
        for j in range(4*k):
            v[k+1+j]+=b*(1 if j%4<2 else -1)
        assert min(v)>0
        assert sum(h[1:])==sum(v[1:])
        f,g=law(h),law(v)
        tv=sum(abs(a-z) for a,z in zip(f,g))/2
        assert tv==(2*k+1)*b and tv>F(1,48)
        sc=sum(max(0,(r*y-x)/(1+r)) for x,y in zip(g,g[1:]))
        assert sc>=2*r*k*b/(1+r) and sc>F(1,125)
        # k intermediate unitaries on port plus one laboratory qubit.
        H=model(d)
        for _ in range(6):
            op=np.eye(4*d,dtype=complex)
            for __ in range(k):
                op=np.kron(np.eye(2),prop(H,rng.uniform(0,3)))@np.kron(unitary(4),np.eye(d))@op
            diff=np.array(list(map(float,[a-z for a,z in zip(h,v)])))
            state=np.kron([1,0],np.r_[diff[:-1],diff[1:]])
            reduced=np.einsum('abcb->ac',((op*state)@dag(op)).reshape(4,d,4,d))
            close(reduced,0)
            test+=1
    print('Coherent k-wait tests with laboratory memory',test)
    print('Exact stopping-law TV for k=8: %.10f'%float(tv))
if __name__=='__main__':
    cone()
    hidden()
    delayed()
