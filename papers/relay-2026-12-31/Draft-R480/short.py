"""Finite source-motion checks in the full 40-component right branch.
Integer amplitudes, prime-field minors and outward binomial bounds.
Only the separate matrix cross-check uses floating point.
"""
from fractions import Fraction as F
import os
import sys

sys.dont_write_bytecode = True
for var in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[var]="1"
import numpy as np

def imag(x):
    return np.stack([-x[...,1],x[...,0]],axis=-1)

def root(x):
    return np.stack([5*x[...,1,:],x[...,0,:]],axis=-2)

def walk(x):
    # Basis order: route, spin in X/Z convention, vertex, source,
    # input source column, sqrt(5) power, i power.
    y=-3*x[:,::-1].copy()
    y[0]*=-1
    y[1:3]=y[1:3,:,::-1].copy()
    for h,z,s in np.ndindex(2,2,2):
        y[4,h,z,s]=-2*x[4,1-h,z,s]+(-1)**(h+z*s)*root(x[4,h,z,s])
    y=3*x+imag(y)
    v=np.array([2,1,1,1,1],object).reshape(5,1,1,1,1,1,1)
    y=4*y-imag(v*(v*y).sum(axis=0)-4*y)
    z=y.copy()
    z[:,:,:,0]=3*y[:,:,:,0]-4*y[:,:,:,1]
    z[:,:,:,1]=4*y[:,:,:,0]+3*y[:,:,:,1]
    return z

def inner(x,y):
    # Real and imaginary integer parts after rationalizing sqrt(5).
    # Each complete spin sum has zero irrational part.
    a,b=x.reshape(-1,2,2).transpose(1,0,2)
    c,d=y.reshape(-1,2,2).transpose(1,0,2)
    def pair(u,v):
        return (u*v).sum(),(u[:,0]*v[:,1]-u[:,1]*v[:,0]).sum()
    assert all(x+y==0 for x,y in zip(pair(a,d),pair(b,c)))
    return tuple(x+5*y for x,y in zip(pair(a,c),pair(b,d)))

def propagate(choice,N):
    x=np.zeros((5,2,2,2,2,2,2),object)
    v=np.array([2,1,1,1,1],object)
    for i in range(2):
        x[:,:,0,i,i,0,0]=v[:,None]*np.array([1,1 if choice!=1 else -1],object)
        if choice==2:
            x[:,:,0,i,i,1,1]=v[:,None]*np.array([-1,1],object)
    den=96 if choice==2 else 16
    weights=np.array([1,-1],object).reshape(1,1,2,1,1,1)
    states,coeff=[],[]
    total=np.zeros(4,object)
    for n in range(1,N+1):
        a,b=x.transpose(4,0,1,2,3,5,6)
        assert inner(a,a)==(den,0) and inner(b,b)==(den,0)
        assert inner(a,b)==(0,0)
        A=inner(a,weights*a)[0]
        B=inner(b,weights*b)[0]
        c,d=inner(a,weights*b)
        total=120**2*total+np.array([A+B,2*c,-2*d,A-B],object)
        coeff.append([F(int(t),2*n*den) for t in total])
        if n<=14:
            states.append(x.reshape(40,2,2,2))
        x=walk(x)
        den*=120**2
    return states,coeff

def rank_mod(mat,p):
    x=np.array(mat%p,np.int64)
    h=0
    for j in range(x.shape[1]):
        piv=np.flatnonzero(x[h:,j])
        if len(piv):
            r=h+piv[0]
            x[[h,r]]=x[[r,h]]
            x[h]=(x[h]*pow(int(x[h,j]),-1,p))%p
            x[h+1:]=(x[h+1:]-x[h+1:,j,None]*x[h])%p
            h+=1
    return h

def lower(states):
    # Prime 101, i -> 10, sqrt(5) -> 45.
    p=101
    assert 10**2%p==p-1 and 45**2%p==5
    L=np.hstack(states)
    T=L[...,0,0]+10*L[...,0,1]+45*(L[...,1,0]+10*L[...,1,1])
    a,b=T[:,::2],T[:,1::2]
    z=np.zeros_like(a)
    D=np.block([[b,z,a],[z,a,-b]])
    return rank_mod(T,p),rank_mod(D,p)

def det(A):
    return sum(A[0,i]*(A[1,j]*A[2,k]-A[1,k]*A[2,j])
               for i,j,k in [(0,1,2),(1,2,0),(2,0,1)])

def odds(row):
    return (1+row[0]+row[2])/2,(1+row[0]-row[2])/2

def dominates(base,pair,unc=0):
    # A postprocessing using 0 and 1 output success probabilities t0,t1.
    P,Q=base
    a,b=pair
    assert P>Q
    for t,s in ((P*b-Q*a,P+Q),((1-Q)*a-(1-P)*b,2-P-Q)):
        assert s*unc<=t<=P-Q-s*unc

def probabilities(n,p,k):
    # Outward rational brackets on the three bins <k, =k, >k.
    # Work relative to a mode so the two recurrences only decrease.
    u=p.numerator
    v=p.denominator-u
    m=(n+1)*u//(u+v)
    lo,hi=[0]*3,[0]*3
    def record(j,x,y):
        i=1+(j>k)-(j<k)
        lo[i]+=x
        hi[i]+=y
    unit=1<<128
    record(m,unit,unit)
    for s in [-1,1]:
        x=y=unit
        j=m
        while 0<=j+s<=n:
            a,b=(j*v,(n-j+1)*u) if s<0 else ((n-j)*u,(j+1)*v)
            assert 0<a<=b
            x=x*a//b
            y=(y*a+b-1)//b
            j+=s
            record(j,x,y)
            if y<1<<40:
                for i in range(3):
                    hi[i]+=n*y
                break
    return [(F(x,sum(hi)),F(y,sum(lo))) for x,y in zip(lo,hi)]

def decision(N,row,n,k,theta,prior_k,det_n,det_k,det_theta):
    p,q=sorted(odds(row))
    def tails(m,h):
        L=probabilities(m,p,h)
        R=probabilities(m,q,h)
        return L[2],R[0],L[1],R[1]
    t,u,a,b=tails(n-1,prior_k)
    lower=(b[0]*t[0]+a[0]*u[0]+a[0]*b[0])/(a[1]+b[1])
    def upper(m,h,r):
        t,u,a,b=tails(m,h)
        return max(t[1]+r*a[1],u[1]+(1-r)*b[1])
    high=upper(n,k,F(theta,1000))
    deterministic=upper(det_n,det_k,det_theta)
    assert max(high,deterministic)<F(1,50000)<lower
    # Keep the entire bit sequence and break a count tie by its order.
    assert 3<=k<=n-3 and high+F(6,n*(n-1)*(n-2))<F(1,50000)
    print("width",N,"minimum trials",n,"lower at n-1 /1e12",int(lower*10**12),
          "upper at n /1e12",1+int(high*10**12),
          "deterministic trials",det_n,"upper /1e12",1+int(deterministic*10**12))

def all_widths(rows):
    # Exact near the candidate optimum. For longer windows propagate
    # normalized fixed-point vectors, then use the uniform spectral bound.
    base=odds(rows[22,0])
    for n in range(64):
        for row in rows[n]:
            dominates(base,odds(row))
    # Scaled Hadamard spin coordinates of turn.py; columns q1+,q1-,...,q3-.
    import turn
    I=turn.eye(2)
    X=I[::-1]
    H=np.diag(np.array([1,-1],object))
    y=np.array([[0,5],[1,0]],object)
    D=np.diag(np.array([1,1,1,-1],object))
    C=turn.k(H,I,I)
    J=turn.k(H,X,I)
    S=turn.zeros(40,40)
    for i,M in enumerate((3*C,-3*J,-3*J,-3*C,-2*C+turn.k(y,D))):
        S[8*i:8*i+8,8*i:8*i+8]=M
    v=np.array([2,1,1,1,1],object)
    R=turn.k(np.outer(v,v)-4*turn.eye(5),turn.eye(8))
    M=turn.k(turn.eye(20),np.array([[3,-4],[4,3]],object))
    A=M@(12*turn.eye(40)+R@S)
    B=M@(4*S-3*R)
    G=turn.k(turn.eye(5),np.diag(np.array([1,5],object)),turn.eye(4))
    assert (A.T@G@A+B.T@G@B==120**2*G).all() and (A.T@G@B==B.T@G@A).all()
    H=np.block([[A,-B],[B,A]])
    assert max(abs(H).flat)<=300
    H=H.astype(np.int64)
    L=1<<28
    state=np.zeros((80,6),np.int64)
    denominators=[]
    for j,(s,t) in enumerate(((1,0),(0,1),(1,1))):
        denominators.append(16*(s*s+5*t*t)*L**2)
        for h,r in enumerate((1,-1)):
            a=turn.k(v,np.array([s,0]),[1,0],[1,0])
            b=turn.k(v,np.array([0,t]),[1,0],[0,r])
            c=turn.k(v,np.array([s,0]),[1,0],[0,r])
            d=turn.k(v,np.array([0,t]),[1,0],[1,0])
            state[:,2*j+h]=L*np.r_[a+b,c-d]
    weights=np.tile([1,1,0,0,5,5,0,0],10).astype(np.int64)
    sums=[0]*6
    P,Q=base
    den=P.denominator*Q.denominator
    U,V=int(P*den),int(Q*den)
    for n in range(1,20001):
        totals=weights@(state*state)
        sums=[x+int(y) for x,y in zip(sums,totals)]
        if n==64:
            for j in range(3):
                for i,z in enumerate(odds(rows[n-1,j])):
                    assert abs(F(sums[2*j+i],n*denominators[j])-z)<F(1,1000)
        if n>=65:
            for j in range(3):
                x,y=sums[2*j:2*j+2]
                r=n*denominators[j]
                for h in (U*y-V*x,(den-V)*x-(den-U)*y):
                    assert den*r<=500*h<=500*(U-V)*r-den*r
        state=(H@state)//120
    assert F(4*20000,L)*3<F(1,1000)
    # Beyond 20000 use the 20 distinct phases and their 0.019 gap.
    inf=turn.classifier(3,4,window=171)
    for row in inf:
        dominates(base,odds(row),F(471,40000))
    print("width 23, first spin simulates all three parity laws at every width")

def numerical(states,rows):
    import motion
    W=motion.step(motion.M)
    q=np.stack([motion.k(motion.v,s,motion.e0,c) for s in motion.spins
                for c in motion.I],axis=1)
    sums=0
    history=[]
    for n in range(1,len(rows)+1):
        current=q.reshape(40,3,2)
        if n<=14:
            history.append(current)
            if n in (13,14):
                for j in range(3):
                    a,b=np.stack(history)[:,:,j,:].transpose(2,1,0)
                    z=0*a
                    matrices=[np.hstack([a,b]),np.block([[b,z,a],[z,a,-b]])]
                    for H,r in zip(matrices,(20,min(3*n,40))):
                        sv=np.linalg.svd(H,compute_uv=False)
                        assert sv[r-1]>2.e-6 and (len(sv)==r or sv[r]<1.e-11)
            for j,den in enumerate([16,16,96]):
                A=np.array(states[j][n-1],float)
                exact=(A[...,0,:]+np.sqrt(5)*A[...,1,:])@np.array([1,1j])
                exact/=np.sqrt(den)*120.**(n-1)
                assert np.max(abs(exact-current[:,j]))<1.e-11
        E=q.conj().T@motion.Zz@q
        blocks=np.stack([E[j:j+2,j:j+2] for j in [0,2,4]])
        sums=sums+np.array([np.trace(blocks@op,axis1=1,axis2=2).real for op in motion.P]).T/2
        assert np.max(abs(sums/n-rows[n-1].astype(float)))<1.e-11
        q=W@q
    print("40-component dynamics through tick 63, amplitudes through tick 13, both rank cutoffs agree")

def samples(M,n):
    # Hoeffding for each row of the inverse. Equal number per row.
    from math import factorial
    import turn
    inv=turn.inverse(M)
    assert (inv@M==turn.eye(3)).all()
    h=max(sum(x*x for x in row) for row in inv)
    z=F(n,200)/h
    assert sum(z**i/factorial(i) for i in range(42))>300000
    print("row square sum <",1+int(h),"trials per setting",n)

def main():
    states,coeff=zip(*(propagate(i,64) for i in range(3)))
    rows=np.array(coeff,object).transpose(1,0,2)
    for i,T in enumerate(states):
        assert lower(T[:13])==(20,39) and lower(T)==(20,40)
        print("spin",i+1,"mod-101 ranks at widths 13,14",lower(T[:13]),lower(T))
    numerical(states,rows)
    assert not rows[:3,:,1:].any()
    M=rows[3,:,1:]
    assert M[0,0] and all(M[i,j]*M[0,0]==M[i,0]*M[0,j] for i,j in np.ndindex(3,3))
    assert not rows[:4,:,2].any()
    assert all(det(r[:,1:]) for r in rows[4:])
    print("rank 0 at 1..3, rank 1 at 4, rank 3 at 5..64")
    print("signed determinant at 5",det(rows[4,:,1:]))
    for n in (13,14,23):
        print("width",n,"offset x y z per 1e9, floor")
        for row in rows[n-1]:
            print(*(x*10**9//1 for x in row))
    for n,params in [(11,(41955,20872,973,20871,41959,20874,1)),
                     (13,(74879,34420,833,34419,74883,34422,1)),
                     (14,(93769,42042,991,42041,93789,42050,0)),
                     (23,(3832,1996,946,1995,3845,2002,0))]:
        base=odds(rows[n-1,0])
        rev=base[0]<base[1]
        for row in rows[n-1]:
            dominates(base[::-1] if rev else base,odds(row)[::-1] if rev else odds(row))
        decision(n,rows[n-1,0],*params)
    all_widths(rows)
    samples(rows[12,:,1:],72000000)
    samples(rows[13,:,1:],47000000)
    samples(rows[[35,41,45],[0,2,0],1:],4500000)

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
