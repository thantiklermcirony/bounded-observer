"""Integer prescription for a reproducible compact preparation.

The rounded integers define the input. No claim needs them to be close to
any particular analytic envelope. Grid operations use Python integers.
"""
from math import isqrt
import numpy as np

R=1<<100


def real(x):
    return x,0


def mul(z,w):
    a,b=z
    c,d=w
    return (a*c-b*d)//R,(a*d+b*c)//R


def packet(n,m,x0,scale,pair=False):
    assert n>=2 and not (n & (n-1)) and n<x0<m-n
    r=lambda a:isqrt(R*a)
    # Repeated half angles give a cosine taper of width n.
    c=0
    for _ in range(n.bit_length()-2):
        c=r((R+c)//2)
    step=c,r(R-c*c//R)
    # Two chosen cos(k) values, truncated to ten decimal places.
    x=(8510192684 if pair else -353295857)*R//10**10
    shift=(x,r(R-x*x//R))
    sine=r((R-x)//2)
    v=(real(R),(sine,r((R+x)//2)))
    h=sine//4
    a=(R+h)//2
    lam=a,r(R-a*a//R)
    g=np.zeros((2,2,2,m),dtype=np.int64)
    taper=plane=real(R)
    for offset in range(n):
        for sign in (1,-1):
            site=x0+sign*offset
            w=mul((plane[0],sign*plane[1]),real((R+taper[0])//2))
            for j,z in enumerate(v):
                value=mul(w,z)
                for i,p in enumerate((value,mul(value,lam))):
                    for l,t in enumerate(p):
                        g[i,l,j,site]=(scale*t+R//2)//R
        plane,taper=mul(plane,shift),mul(taper,step)
    assert abs(g).max()<=scale
    return g[0],g[1]
