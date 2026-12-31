"""Exact integer enclosures for two displayed signs. All output branches.
Use Python 3.11+, NumPy and the adjacent R475 source directory.
"""
from fractions import Fraction as F
from itertools import product
from math import isqrt, floor, ceil
from pathlib import Path
import sys
import numpy as np
from gate import trace, U

root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root / ('Draft-R475' if (root/'Draft-R475').is_dir() else 'R475-return')))
from finite import action, weight, P, Q, SCALE
from prepare import packet

D = 1 << 96
n = 256
d, N = 5*n, 10*n+37
m, ticks = 2*N, 64*n
labels = list(product((1,-1), repeat=4))
H = np.array([[(-1)**((i & j).bit_count()) for j in range(16)]
              for i in range(16)], dtype=object)
assert np.array_equal(H@H, 16*np.eye(16,dtype=object))


def gram(real, imag):
    return (real@real.T + imag@imag.T, imag@real.T - real@imag.T)


def entrywise(x,y):
    a,b = x
    c,e = y
    return a*c-b*e, a*e+b*c


def grid(j,t):
    # Cosine and Chebyshev sine coefficient, both with error below 2/D.
    x = F(4+j,8)
    a,b = (F(v,U) for v in trace(j,t))
    c,e = (F(v,U) for v in trace(j,t-1))
    lo,hi = (c-x*b)/(1-x*x), (e-x*a)/(1-x*x)
    C,B = floor(a*D), floor(lo*D)
    assert C <= a*D <= b*D < C+2 and B <= lo*D <= hi*D < B+2
    return C,B


def probe(t,index):
    # Matrix of amplitudes in position-flip and route coordinates.
    # Every row has common denominator 32 D.
    coefs = [grid(j,t) for j in range(4)]
    re,im = [],[]
    for signs in labels:
        u,v = [],[]
        for x in (1,-1):
            A,B,C = (x*signs[k] for k in (0,1,index))
            j = (3-A-B-C)//2
            a,b = coefs[j]
            for w,s in zip((2,1,1,1,1),(1,-A,-B,-C,-1)):
                u.append(w*(8*a+b*(j-4*s)))
                v.append(w*4*b*(s-1))
        re.append(u)
        im.append(v)
    return gram(np.array(re,dtype=object),np.array(im,dtype=object))


def loops(rho, g):
    # Walsh conjugation into the common X basis and back.
    tmp = entrywise(tuple(H@a@H for a in rho),g)
    return tuple(H@a@H for a in tmp)


def writer_wave(source,a,b):
    # Integer R475 update with the initial two signs now arbitrary.
    field=np.zeros(m,dtype=np.int64)
    field[d:d+37]=[a,b,0,source,0]+[1]*32
    field[N:]=-field[:N]
    c0=P*field
    c1=Q*(3+abs(field))
    g,j=packet(n,m,3*n,SCALE,True)
    assert not g[:,:,4*n:].any() and not j[:,:,4*n:].any()
    assert not g[:,:,:2*n].any() and not j[:,:,:2*n].any()
    assert abs(g).max()<=SCALE and abs(j).max()<=SCALE
    lo,hi=weight(g,j,c0,c1,0,m)
    # Only the free lead is occupied at launch, so the midpoint is exact.
    norm2=(lo+hi)/2
    cap=1<<45
    assert 10*Q*cap+24*Q < 2**63-1 and 5*cap < 2**63-1
    assert isqrt(m)**2<m
    drift=F(3,2)*(1+isqrt(m)+F(cap,96*Q**2))
    assert 2*(1+isqrt(ceil(hi))+ticks*drift)**2<cap**2
    for _ in range(ticks):
        y=action(j,c0,c1)
        y+=12*Q
        y//=24*Q
        y+=j
        y-=g
        g,j=j,y
    # Physical amplitudes, scaled by 3 Q sqrt(8) times the launch norm.
    g,j=g.astype(object),j.astype(object)
    c0=c0.astype(object)
    c=3*Q
    b0=2*c-c1.astype(object)
    f=c*np.array([-g[1]-j[0]+j[1],g[0]-j[0]-j[1]])
    u,v=g[:,0],g[:,1]
    x=c*g[:,::-1]
    h=-c*np.stack([np.roll(v,-1,axis=-1),np.roll(u,1,axis=-1)],axis=1)
    l=np.stack([c0*u-b0*v,-b0*u-c0*v],axis=1)
    full=np.stack([2*(f+x),f-x,f-x,f+h,f+l],axis=1)
    den=8*c*c*norm2
    assert den.denominator==1 and norm2>1
    err=(ticks*drift+F(cap,12*Q**2))/isqrt(floor(norm2))
    return full,den.numerator,err


def writer(source):
    data=[writer_wave(source,a,b) for a,b in product((1,-1),repeat=2)]
    den,err=data[0][1:]
    assert all(dj==den and ej==err for _,dj,ej in data)
    w=np.stack([row[0] for row in data])
    terms=[]
    total=np.zeros(4,dtype=object)
    for sheet in (0,1):
        for start,end,mask in ((0,d+1,0),(d+1,d+2,8),(d+2,N,12)):
            block=w[...,sheet*N+start:sheet*N+end].reshape(4,2,-1)
            r,i=gram(block[:,0],block[:,1])
            total+=np.diag(r)
            perm=np.arange(16)^(mask^(12*sheet))
            terms.append((np.ix_(perm,perm),tuple(np.kron(M,np.ones((4,4),dtype=object))
                                                 for M in (r,i))))
    assert all(abs(F(x,den)-1) <= 2*err+err**2 for x in total)
    return terms,den,err


def display(t,source,terms,den,err):
    G=entrywise(probe(t,2),probe(t,3))
    init=np.zeros((16,16),dtype=object)
    init[4,4]=1  # a,b,c,d in +,-,+,+
    rho=loops((init,np.zeros_like(init)),G)
    res=[np.zeros_like(init),np.zeros_like(init)]
    for perm,g in terms:
        for dest,M in zip(res,entrywise(rho,g)):
            dest+=M[perm]
    real,imag=loops(res,G)
    assert np.array_equal(real,real.T) and np.array_equal(imag,-imag.T)
    total=den*(256*(32*D)**4)**2
    norm_error=(1+err)*(1+F(4,D))**4-1
    margin=norm_error*(2+norm_error)
    assert abs(F(np.trace(real),total)-1) <= margin
    j=0 if source==1 else 3
    prob=F(sum(np.diag(real)[j::4]),total)
    low,high=prob-margin,prob+margin
    assert 0<low<=high<1 and high-low < F(1,30000)
    if t==36261:
        assert low>F(991,1000)
    if t in (36260,36262):
        assert high<F(78,100)
    print("%+d   %d   %09d   %09d"%(source,t,floor(low*10**9),ceil(high*10**9)))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert P*P-5*Q*Q==1 and SCALE==1<<37
    print("Source, loop ticks, lower and upper bounds / 10^9")
    for s in (1,-1):
        args=writer(s)
        for t in (36260,36261,36262):
            display(t,s,*args)
    print("Both pointers only. All carrier positions and both sheets retained.")
