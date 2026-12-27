"""Exact decision tails and conditional state checks. No experimental data."""
from fractions import Fraction as F
from math import comb
import numpy as np
from echo import gate,profile,sector,known,wrong

def high(n,k,p):
    return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k,n+1))

def plan():
    # All separable inputs are allowed. Failure to deliver a blank counts.
    null=F(1,20)+F(19,20)*F(1,3)+F(1,20)
    target=F(19,20)
    assert null==F(5,12)
    for n in range(1,65):
        for k in range(n+1):
            fp=high(n,k,null)
            fn=1-high(n,k,target)
            if max(fp,fn)<=F(1,1000):
                return n,k,fp,fn
    raise AssertionError

def posterior(t):
    T=sector(4,4,t)
    x=T[:,2]
    p=np.linalg.norm(x)**2
    h=profile(4)
    f=abs(x@h)**2/p
    assert abs(p*f-1/3)<1e-12
    return p,f

def phase_scan(t):
    # Phase flip at the central level preserves every direct charge statistic.
    h=profile(4)
    h[2]*=-1
    return float(np.linalg.norm(sector(4,4,t)@h)**2)

def same_emitter(t):
    # Sign on incoming 11. Identical blank columns, altered return rows.
    U=gate(4)
    V=U.copy()
    V[:,:,:,3]*=-1
    assert np.array_equal(U[:,:,:,1],V[:,:,:,1])
    T=np.einsum('bxj,cix->bcji',V[:,:,:,1],V[:,1,:,:]).reshape(25,25)
    x=np.fliplr(np.diag(profile(4))).ravel()
    return float(np.linalg.norm(np.linalg.matrix_power(T,t)@x)**2)

def accidental(t):
    # Intentional competing completion with non-uniform paths.
    s=4
    U=gate(s).reshape(20,20)
    a=np.eye(20)
    i,j=4*2+1,4*1+3
    a[i,i]=a[j,j]=.8
    a[i,j]=.6
    a[j,i]=-.6
    v=a@U@a.T
    assert np.max(abs(v@v-np.eye(20)))<1e-12
    v=v.reshape(5,4,5,4)
    T=np.einsum('bxj,cix->bcji',v[:,:,:,1],v[:,1,:,:]).reshape(25,25)
    x=np.fliplr(np.diag(profile(4))).ravel()
    return float(np.linalg.norm(np.linalg.matrix_power(T,t)@x)**2)

if __name__=='__main__':
    n,k,p,q=plan()
    print("Rounds and minimum blanks-only rounds for a positive result",n,k)
    print("Under calibrated one-sided errors of at most 1/20 per round")
    print("Separable false positive",p,"%.9g"%float(p))
    print("Target false negative",q,"%.9g"%float(q))
    print("Filter followed by a separate trial. Central product input.")
    print("t     pass        filtered fidelity    phase flip pass    rival gate pass    same emitter pass")
    for t in (0,1,2,4,7,12,16,25,50):
        p,f=posterior(t)
        print("%2d  %.9f   %.9f          %.9f        %.9f        %.9f"%(t,p,f,phase_scan(t),accidental(t),same_emitter(t)))
    assert max(known(4,50),wrong(4,50))<.05
    assert phase_scan(50)<.112 and accidental(50)<.99 and same_emitter(1)<.99
