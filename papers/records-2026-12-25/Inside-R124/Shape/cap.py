"""Deterministic numerical tests of Cap.md. No sample is used as proof."""
import numpy as np
from scipy.optimize import minimize

rng=np.random.default_rng(8124)
def close(x,y,eps=4e-11):np.testing.assert_allclose(x,y,rtol=0,atol=eps)
def scores(r,B,check=False):
    x,U=np.linalg.eigh(r)
    assert min(x)>-1e-11
    x=np.maximum(x,0);x/=sum(x)
    d=len(x)
    t=2.**(-B);Z=1+(d-1)*t
    free=np.ones(d,dtype=bool)
    q=np.full(d,t,dtype=float)
    for _ in range(d):
        a=(Z-t*(d-sum(free)))/sum(x[free])
        bad=free&(a*x<t-1e-14)
        if not bad.any():break
        free[bad]=False
    q[free]=a*x[free]
    close(sum(q),Z)
    assert min(q)>=t-1e-12 and max(q)<=1+1e-12
    L=(U*(-np.log2(q)))@U.conj().T
    v=-x@np.log2(q);close(v,np.trace(r@L))
    p=x[x>1e-14];S=-p@np.log2(p)
    assert -1e-11<=S-v<=np.log2(Z)+1e-11
    if check and B>0:
        f=lambda u:-x@np.log2(u)
        ans=minimize(f,np.full(d,Z/d),jac=lambda u:-x/u/np.log(2),bounds=[(t,1.)]*d,
                     constraints={'type':'eq','fun':lambda u:sum(u)-Z},method='SLSQP',
                     options={'ftol':1e-11,'maxiter':500})
        assert ans.success
        close(ans.fun,v,5e-9)
    return np.array([S,v]),L
def rand(d,k):
    a=rng.normal(size=(d,k))+1j*rng.normal(size=(d,k))
    r=a@a.conj().T
    return r/np.trace(r)
n=g=0
for d in (2,3,4,8,16):
    for B in (0,.25,1,4,8,15):
        t=2.**(-B);Z=1+(d-1)*t;delta=np.log2(Z)
        data=np.array([1]+[t]*(d-1))/Z
        out,L=scores(np.diag(data),B)
        close(out,[delta+B*(d-1)*t/Z,B*(d-1)*t/Z])
        if B==8:print("d %2d B 8    exact worst error %.9f bits"%(d,delta))
        for j in range(14):
            p=rng.dirichlet(np.ones(6))
            rows=[rand(d,k) for k in (1,d,2,1,d,1)]
            mean=np.einsum('i,ijk->jk',p,rows)
            common,L=scores(mean,B,j==0)
            parts=np.array([scores(r,B)[0] for r in rows])
            c=np.array([np.trace(r@L).real for r in rows])-parts[:,1]
            assert c.min()>-1e-10 and c.max()<=B+1e-10
            chi,V=common-p@parts
            close(p@c,V)
            assert -1e-10<=chi-V<=delta+1e-10 and V>=-1e-10
            n+=1
        if B==0:continue
        for v in (0,.4,.99999):
            # Mix two pure rays of overlap v, sharing one free report.
            a=min(t,(1-v)/(1+v))
            lam=(1-np.sqrt(max(0,1-4*a/(1+a)**2/(1-v*v))))/2
            x=np.eye(d)[0];y=v*x+np.sqrt(1-v*v)*np.eye(d)[1]
            sub=(1+a)/Z*((1-lam)*np.outer(x,x)+lam*np.outer(y,y))
            eig,U=np.linalg.eigh(sub)
            close(eig[-2:],[a/Z,1/Z])
            rest=np.full(d,t/Z);rest[-1]=0;rest[-2]-=a/Z
            total=sub+(U*rest)@U.T
            close(np.linalg.eigvalsh(total),data[::-1])
            close(-data@np.log2(data)-B*sum(rest),delta+B*a/Z)
            g+=1
print(n,"quantum ensembles, 25 constrained optimization cross-checks")
print(g,"shared-report constructions with a prescribed mean spectrum")
for M in [1,16,256,4096]:
    d=2;B=8;t=2**(-B);Z=1+t
    u=np.sqrt(1-1/M)
    print("qubit M %4d   lower bound %.9f"%(M,np.log2(Z)+B/Z*min(t,(1-u)/(1+u))))
