"""A homogeneous three-state recorder. Integer propagation, no float evolution.

The input pattern is defined by integers. Floating point is used only for
summary printing. All bounds are compared before rounding.
"""
from prepare import packet
from fractions import Fraction as F
import numpy as np
from chain import cells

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


def certificate(depth, sign, n, ticks, pad, radius, gaps=1, extra=False):
    profile=cells(depth,sign,gaps)
    length=len(profile)
    offset=pad+2*n
    N=2*offset+length
    m=2*N
    field=np.zeros(m,dtype=np.int64)
    field[offset:offset+length]=profile
    field[offset+N:offset+N+length]=-np.array(profile)
    c0=P*field
    c1=Q*(3+abs(field))
    g,j=packet("tape",n,m,offset-2*n,SCALE)
    assert max(abs(g).max(),abs(j).max())<2**45
    assert not g[:,:,pad+n:].any() and not j[:,:,pad+n:].any()
    assert pad>n+1 and abs(g).max()<=SCALE and abs(j).max()<=SCALE
    assert offset+length+radius<N and offset>radius
    lo,hi=weight(g,j,c0,c1,0,m)
    # Unscaled Hilbert norms are used throughout.
    norm_floor=ceil_sqrt(lo.numerator//lo.denominator)-1
    assert norm_floor>0 and lo>=norm_floor**2
    # Prove by induction: both ||G|| and ||G_next|| <= cap.
    # Reconstructing F_next is unnecessary. H norm <= 1/2, hence
    # ||G|| <= sqrt(2)||state||, ||G_next|| <= sqrt(2)||state||.
    cap=(1<<45)
    assert 10*Q*cap+24*Q < 2**63-1 and 5*cap < 2**63-1
    drift=F(3,2)*(ceil_sqrt(m)+F(cap,96*Q**2))
    assert 2*(ceil_sqrt(hi.numerator//hi.denominator+1)+ticks*drift)**2<cap**2
    for _ in range(ticks):
        j2=action(j,c0,c1)
        j2+=12*Q
        j2//=24*Q
        j2+=j
        j2-=g
        g,j=j,j2
    # Keep only the carriers clear of BOTH boundaries by >radius.
    # The bounds apply simultaneously to all sensor cells except the input sign.
    if sign==1:
        a,b=offset+length+radius,offset+N-radius
    else:
        a,b=0,offset-radius
    low,high=weight(g,j,c0,c1,a,b)
    if sign==-1:
        y,z=weight(g,j,c0,c1,offset+N+length+radius,m)
        low+=y
        high+=z
    assert low>0
    # ||P exact|| >= ||P rounded|| - ticks * drift.
    k=ceil_sqrt(low.numerator//low.denominator)-1
    assert k*k<=low and k>ticks*drift
    certified=(k-ticks*drift)**2/hi
    print("depth %d sign %+d  n=%d  ring=%d  tick=%d +/- %d"%(depth,sign,n,N,ticks,radius))
    print("guarded mass %.9f   drift allowance ~ %.3g   certified > %.8f"%(
        float(low/hi),float(ticks*drift/norm_floor),int(certified*10**8)/10**8))
    if extra:
        print("exact lower fraction",certified)
    return certified


if __name__=="__main__":
    for s in (1,-1):
        for n in (64,512):
            p = certificate(1,s,n,90*n,5*n,n//2)
            assert p > (F(97,100) if n==512 else F(1,2))
