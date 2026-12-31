"""A coherent detector on the homogeneous three-state ring. Integer propagation, no float evolution.

The input pattern is defined by integers. Floating point is used only for
summary printing. All bounds are compared before rounding.
"""
from prepare import packet
from fractions import Fraction as F
import numpy as np


P,Q = 51841,23184
assert P*P-5*Q*Q==1
SCALE=1<<37


def action(g,c0,c1):
    # 24 Q times H, actual onsite sqrt(5) replaced by P/Q.
    u,v=g[:,0],g[:,1]
    r=np.empty_like(g)
    r[:,0]=c0*u+c1*v
    r[:,0,:-1]-=3*Q*v[:,1:]
    r[:,0,-1]-=3*Q*v[:,0]
    r[:,1]=c1*u-c0*v
    r[:,1,1:]-=3*Q*u[:,:-1]
    r[:,1,0]-=3*Q*u[:,-1]
    return r


def weight(g,nextg,c0,c1,start,stop):
    # F_t = i G_t - (1+i) G_{t+1}. Exact integer sums.
    f=np.array([-g[1]-nextg[0]+nextg[1],g[0]-nextg[0]-nextg[1]])
    t=action(g,c0,c1)
    selected=slice(start,stop)
    def dot(a,b):
        return sum(int(u)*int(v) for u,v in zip(a[...,selected].flat,b[...,selected].flat))
    a=dot(f,f)
    b=7*dot(g,g)
    for j,k in [(0,1),(1,-1)]:
        y=np.roll(g[:,j],k,axis=-1)
        b+=dot(y,y)
    p=F(a)+F(b,8)+F(dot(f,t),12*Q)
    # For every region, error in this squared norm is <=
    # norm(delta H) times (||F||^2+||G||^2).
    error=F(a+dot(g,g),96*Q**2)
    return p-error,p+error


def ceil_sqrt(a):
    from math import isqrt
    return 1+isqrt(a-1)


A,B,D=29468,8085,30557
assert A*A+B*B==D*D


def coherent(v,w,sign,pair):
    # Denominator 2D included in the norm calculation below.
    v=v.astype(object)
    w=w.astype(object)
    if pair:
        # Singlet to singlet (+) or triplet (-) overlap. Both minus signs
        # cancel on the singlet projection. Use the same denominator 2D.
        return D*(v+sign*w)
    return D*v+sign*np.array([A*w[0]+B*w[1],A*w[1]-B*w[0]])


def run(n,sign,pair=False,depth=16,guard=None):
    ticks=(64 if pair else 90)*n
    guard=n//2 if guard is None else guard
    det=5*n
    N=10*n+5+2*depth
    m=2*N
    g0,j0=packet(n,m,3*n,SCALE,pair)
    assert not g0[:,:,4*n:].any() and not j0[:,:,4*n:].any()
    assert not g0[:,:,:2*n].any() and not j0[:,:,:2*n].any()
    assert abs(g0).max()<=SCALE and abs(j0).max()<=SCALE
    cap=1<<45
    assert 10*Q*cap+24*Q < 2**63-1 and 5*cap < 2**63-1
    drift=F(3,2)*(ceil_sqrt(m)+F(cap,96*Q**2))
    leakage=F(0)
    branches=[]
    # Two different initial signs at the detector, same launch.
    for q in [1,-1]:
        tape=[q,0,0,sign,0]+[-1,0]*depth
        if pair:
            tape=[q,-q,0,sign,0]+[1]*(2*depth)
        field=np.zeros(m,dtype=np.int64)
        field[det:det+len(tape)]=tape
        field[det+N:det+N+len(tape)]=-np.array(tape)
        c0=P*field
        c1=Q*(3+abs(field))
        g,j=g0.copy(),j0.copy()
        lo,hi=weight(g,j,c0,c1,0,m)
        if q==1:
            common=(lo,hi)
        assert common==(lo,hi) and hi>=lo>0
        assert 2*(ceil_sqrt(hi.numerator//hi.denominator+1)+ticks*drift)**2<cap**2
        for _ in range(ticks):
            y=action(j,c0,c1)
            y+=12*Q
            y//=24*Q
            y+=j
            y-=g
            g,j=j,y
        # Bound the probability outside the guarded interval via its small
        # complement norm. This estimate does not require a detector phase.
        outside=weight(g,j,c0,c1,0,guard+1)[1]
        outside+=weight(g,j,c0,c1,det-guard-1,m)[1]
        upper=ceil_sqrt(outside.numerator//outside.denominator+1)
        assert upper**2>=outside>=0
        leakage+=(upper+ticks*drift)**2/(2*lo)
        branches.append((g,j))
    g,j=(coherent(u,v,sign,pair) for u,v in zip(*branches))
    # Only project in the common left lead, with an extra site at each end.
    low,high=weight(g,j,c0,c1,guard+1,det-guard-1)
    assert low>0
    low/=4*D**2
    k=ceil_sqrt(low.numerator//low.denominator)-1
    assert k*k<=low and k>ticks*drift
    cert=(k-ticks*drift)**2/hi
    print("swap" if pair else "one",end="  ")
    print("sign %+d  n=%d  mirror sites=%d  ring=%d  tick=%d +/- %d"%(sign,n,2*depth,N,ticks,guard))
    print("guarded mass %.9f   drift allowance ~ %.3g   certified > %.8f"%(
        float(low/hi),float(ticks*drift/(ceil_sqrt(lo.numerator//lo.denominator)-1)),int(cert*10**8)/10**8))
    top=leakage*10**10
    print("restoration failure at most %d / 10^10"%(-(-top.numerator//top.denominator)))
    return cert


if __name__=="__main__":
    for pair in (False,True):
        for n in (64,128,256):
            for s in (1,-1):
                result=run(n,s,pair)
                assert result>({64:F(4,5),128:F(97,100),256:F(998,1000)}[n])
                if n==256:
                    lower=({1:99877666,-1:99801183} if pair else {1:99837926,-1:99980067})[s]
                    assert result>F(lower,10**8)
