"""One-tick missing-channel bounds and a randomized synthetic protocol.
All speeds in sites per tick. Independent state preparations are assumed.
"""
from math import ceil,log,sqrt
import numpy as np
import csv
from walks import model,circuit,cases
from scan import acoustic


def floor_loss(drift,reach=1):
    # Lower bound on the mean of 1-|det(A)|^2, where A is the 2x2
    # visible block. Also a lower bound on summed missing probability.
    D=4*reach
    dist=abs(drift-round(drift))
    r=dist/(D+dist)
    return (1-r)*r**D/(1-r**(2*D+1))


def constant(reach=1):
    D=4*reach
    return (1-1/(2*D+1))/(D+.5)**D


def visible(a,b,D):
    # Five phases suffice to integrate the determinant loss at range one.
    kgrid=2*np.pi*np.arange(5)/5
    mats=np.array([model(k,a,b,D)[:2,:2] for k in kgrid])
    dloss=np.mean(1-abs(np.linalg.det(mats))**2)
    local=0
    for i in range(2):
        z=np.zeros((len(a),9))
        z[i,4]=1
        out=circuit(z,a,b,D)
        local+=np.sum(out[2:]**2)
    missing=np.mean(2-np.sum(abs(mats)**2,axis=(1,2)))
    assert abs(local-missing)<1.e-12
    assert dloss<=local+1.e-12
    return dloss,local


def uncertainty(target,confidence=.95,reach=1):
    # |tau| <= .5 along the state path. "target" bounds
    # |E tau| = 2*Gamma |f|/(H U^2) with density 2t.
    p=constant(reach)*target**(4*reach)/2
    return p,ceil(-log(1-confidence)/p)


def experiment(t):
    v=-.08*t
    g=sqrt(.9**2-.08**2+v*v)
    n=.2*g/.9
    tau,d,disc,s,r=acoustic(n,v,g,8.)
    assert -.6<s<0<r<.7 and 0<=tau<=.5
    a=np.sqrt([r,0,1-r])
    b=np.sqrt([0,-s,1+s])
    dloss,loss=visible(a,b,np.diag([1.,1.,-1.]))
    assert dloss+1.e-12>=floor_loss(tau)>=constant()*abs(tau)**4-1.e-15
    return dict(t=t,n=n,U=v,Gamma=g,left=s,right=r,trace=tau,det_loss=dloss,
                sum_loss=loss,root_floor=floor_loss(tau),per_trial=loss/2)


if __name__=='__main__':
    if not __debug__: raise RuntimeError("Enable assertions")
    for name,a,b,D,expected in cases():
        print(name,"mean determinant loss and total missing",visible(a,b,D),
              "rigorous formula evaluated numerically",floor_loss(sum(expected[:2])))
    rows=[experiment(i/200) for i in range(201)]
    with open('loss.csv','w',newline='') as f:
        wr=csv.DictWriter(f,list(rows[0]))
        wr.writeheader()
        wr.writerows(rows)
    t,w=np.polynomial.legendre.leggauss(32)
    trial=[experiment((u+1)/2) for u in t]
    def mean(key): return sum(i*r['t']*r[key] for i,r in zip(w,trial))
    target=mean('trace')
    p=mean('per_trial')
    assert abs(target-2*.9*(8*.2**2*.08**3)/((.2*1.4)*.08**2))<1.e-12
    print("obstruction constant",constant(),"mean trace",target,"actual miss probability",p)
    print("example trials for 95% chance to see missing",ceil(log(.05)/log(1-p)))
    print("universal lower probability and sufficient trials at same signal",uncertainty(target))
    print("10000 trials one-sided upper |E drift| on zero losses",(2*log(20)/(10000*constant()))**.25)
    # Discrete selection from finitely many t's estimates a different average.
    # Reproduce a binomial illustration using the integrated success probability.
    rng=np.random.default_rng(1113)
    print("fixed-seed illustration of 20 batches of 100 trials",rng.binomial(100,p,20))
    print("PASS  One-sided condition on a family, no vacuum or apparatus noise.")
