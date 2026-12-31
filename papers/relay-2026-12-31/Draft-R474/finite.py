"""Integer packet calculation for a stationary two-state link register.
The strip is a prescribed field here. The two sheets repeat it exactly.
"""
from fractions import Fraction as F
from prepare import packet
import numpy as np
from strip import phases, UNIT
from packet import ceil_sqrt

D=2**25
SCALE=2**29
CAP=2**35


def links(turn_back,nz,offset):
    def nearest(pair):
        a,b=pair
        v=(a*D+UNIT//2)//UNIT
        assert max(abs(v*UNIT-a*D),abs(v*UNIT-b*D))*3 <= 2*UNIT
        return v
    table=phases()
    c=np.zeros(nz,dtype=np.int64)
    s=np.full(nz,-D,dtype=np.int64)
    for j in range(129):
        x,y=table[min(j,128-j) if turn_back else j]
        c[offset+j],s[offset+j]=nearest(x),nearest(y)
    assert max(abs(s))<=D and max(abs(c))<=D
    return np.tile(s,2),np.tile(2*D-c,2)


def block(g,s,b):
    u,v=g[:,0],g[:,1]
    r=np.empty_like(g)
    r[:,0]=s*u+b*v
    r[:,0,:-1]-=D*v[:,1:]
    r[:,0,-1]-=D*v[:,0]
    r[:,1]=b*u-s*v
    r[:,1,1:]-=D*u[:,:-1]
    r[:,1,0]-=D*u[:,-1]
    return r


def weight(g,j,s,b,mask):
    f=np.array([-g[1]-j[0]+j[1],g[0]-j[0]-j[1]])
    t=block(g,s,b)
    def dot(x,y):
        return sum(int(a)*int(c) for a,c in zip(x[...,mask].flat,y[...,mask].flat))
    a=dot(f,f)
    l=dot(g,g)
    q=7*l
    for i,k in [(0,1),(1,-1)]:
        y=np.roll(g[:,i],k,axis=-1)
        q+=dot(y,y)
    y=F(a)+F(q,8)+F(dot(f,t),4*D)
    err=F(a+l,8*D)
    return y-err,y+err


def verify(back,n=128):
    pad=5*n
    offset=pad+2*n
    nz=2*offset+128
    m=2*nz
    marker=offset-40
    radius=n//2
    ticks=86*n+2700
    assert marker>pad+n+1 and offset+128<nz
    s,b=links(back,nz,offset)
    g,j=packet("strip",n,m,pad,SCALE)
    lo,hi=weight(g,j,s,b,slice(None))
    cap=CAP
    assert 5*D*cap+4*D < 2**63-1
    assert 5*cap < 2**63-1
    drift=F(3,2)*(ceil_sqrt(m)+F(cap,8*D))
    base=ceil_sqrt(lo.numerator//lo.denominator)-1
    assert base>0 and base**2<=lo
    assert 2*(ceil_sqrt(hi.numerator//hi.denominator+1)+ticks*drift)**2<cap**2
    for _ in range(ticks):
        y=block(j,s,b)
        y+=4*D
        y//=8*D
        y+=j
        y-=g
        g,j=j,y
    right=(np.arange(m)-marker)%m
    mask=(right<nz-radius)&(right>=radius) if back else (
        (right>=nz+radius)&(right<m-radius))
    low,_=weight(g,j,s,b,mask)
    k=ceil_sqrt(low.numerator//low.denominator)-1
    assert k>ticks*drift and k*k<=low
    p=(k-ticks*drift)**2/hi
    print("reversal" if back else "full turn",
          "n=%d ring=%d tick=%d +/- %d"%(n,nz,ticks,radius))
    print("guarded mass %.9f   drift allowance ~ %.3g   certified > %.8f"%(
        float(low/hi),float(ticks*drift/base),int(p*10**8)/10**8))
    return p


if __name__=="__main__":
    for back in (False,True):
        assert verify(back)>F(993,1000)
