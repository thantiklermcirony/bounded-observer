"""A coherent detector on the homogeneous three-state ring. Integer propagation, no float evolution.

The input pattern is defined by integers. Floating point is used only for
summary printing. All bounds are compared before rounding.
"""
from math import isqrt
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



R=1<<100


def mul(a,b):
    x,y=a
    z,w=b
    return (x*z-y*w)//R,(x*w+y*z)//R


def initial(n,eta):
    assert n>=8 and not (n&(n-1))
    N=8*n+2
    r=lambda a:isqrt(a*R)
    t=0
    for _ in range(n.bit_length()-2):
        t=r((R+t)//2)
    shift=t,r(R-t*t//R)
    x=2637918310*R//10**10
    c=r((R+x)//2)
    s=r((R-x)//2)
    k=x,r(R-x*x//R)
    a=(R+s//4)//2
    lam=a,r(R-a*a//R)
    z=np.zeros((2,2,2,N),dtype=np.int64)
    for u in (1,-1):
        # Both incident packets are identical for the two hypotheses.
        centre=4*n-u*(2*n+1)
        factor=(R,0) if u==1 else (c,s)
        plane=taper=(R,0)
        for off in range(n):
            for sign in (-1,1):
                pos=centre+sign*off
                phase=mul(factor,(plane[0],sign*u*plane[1]))
                value=mul(phase,((R+taper[0])//2,0))
                for j,h in enumerate([value,mul(value,(s,u*c))]):
                    for a,b in enumerate((h,mul(h,lam))):
                        for i,y in enumerate(b):
                            z[a,i,j,pos]=(y*SCALE+R//2)//R
            plane,taper=mul(plane,k),mul(taper,shift)
    assert not z[...,4*n-1:4*n+3].any() and abs(z).max()<=SCALE
    # Embedding onto the first sheet differs by eta to the right of the pair.
    z[...,4*n+2:]*=eta
    return np.concatenate((z,eta*z),axis=-1)


def run(n,eta,wide=False):
    N=8*n+2
    d=4*n
    m=2*N
    b=np.zeros(m,dtype=np.int64)
    b[d:d+2]=[1,-1]
    b[N:]=-b[:N]
    c0=P*b
    c1=Q*(3+abs(b))
    g,j=initial(n,eta)
    l,h=weight(g,j,c0,c1,0,m)
    assert h>=l>0
    t=(19747*n+50)//100
    first=(t+1)//3
    cap=1<<45
    assert 10*Q*cap+24*Q < 2**63-1 and 5*cap < 2**63-1
    drift=F(3,2)*(ceil_sqrt(m)+F(cap,96*Q**2))
    assert 2*(ceil_sqrt(h.numerator//h.denominator+1)+t*drift)**2<cap**2
    for step in range(1,t+1):
        y=action(j,c0,c1)
        y+=12*Q
        y//=24*Q
        y+=j
        y-=g
        g,j=j,y
        if step==first:
            mass=F(0)
            for x in (0,N):
                a,r=(0,d) if eta==1 else (d+2,N)
                mass+=weight(g,j,c0,c1,x+a,x+r)[1]
            upper=ceil_sqrt(mass.numerator//mass.denominator+1)
            prior=(upper+step*drift)**2/l
    # Add the sheet amplitudes in the parity basis, then take the mass.
    g=g.astype(object)+eta*np.roll(g.astype(object),N,axis=-1)
    j=j.astype(object)+eta*np.roll(j.astype(object),N,axis=-1)
    guard=n if wide else n//2
    a,r=(guard+1,d-guard-1) if eta==1 else (d+guard+3,N-guard-1)
    good=weight(g,j,c0,c1,a,r)[0]/2
    lo=ceil_sqrt(good.numerator//good.denominator)-1
    assert lo**2<=good and lo>t*drift
    p=(lo-t*drift)**2/h
    print("eta %+d  N %d  first tick %d  position upper %.8f"%(eta,N,first,(int(prior*10**8)+1)/10**8))
    print("tick %d +/- %d  correct side AND same pair > %.8f"%(t,guard,int(p*10**8)/10**8))
    assert prior < F(56,100)
    return p


if __name__=='__main__':
    def residual(u):
        return 4/u**2+8/u+53-48*u-21*u**2-45*u**4
    assert residual(F("0.79491881065507"))>0>residual(F("0.79491881065508"))
    for sign in (1,-1):
        assert F(96,100)<run(32,sign,True)<F(99,100)
    for n in (32,64,128):
        for eta in (1,-1):
            assert run(n,eta)>{32:F(994,1000),64:F(9987,10000),128:F(99969,100000)}[n]
