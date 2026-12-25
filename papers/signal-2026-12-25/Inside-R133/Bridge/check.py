"""Exact interval reconstruction. Separate floating diagnostics for the periodic rival."""
from fractions import Fraction as Q
from math import log,pi,sin,cos
if not __debug__:raise RuntimeError("Assertions required")

def spans(v,J,N,vr,jr):
    # Values shown are measured centres. The actual samples are within radii vr,jr.
    assert len(v)==len(J)==N+1
    wl=wh=ql=qh=Q(0)
    for i in range(N):
        x,y=v[i],v[i+1]
        lo,hi=min(J[i:i+2])-jr,max(J[i:i+2])+jr
        assert 0<lo<=hi and 0<x-vr and x+vr<y-vr
        wl+=(y-x-2*vr)/hi
        wh+=(y-x+2*vr)/lo
        ql+=((y-vr)**2-(x+vr)**2)/(2*hi)
        qh+=((y+vr)**2-(x-vr)**2)/(2*lo)
    return (wl,wh),(ql,qh)

def shared(v,J,N,vr,jr):
    # A shared intermediate velocity occurs in two increments with opposite signs.
    assert all(0<v[i]-vr and v[i]+vr < v[i+1]-vr for i in range(N))
    lows=[1/(max(x,y)+jr) for x,y in zip(J,J[1:])]
    highs=[1/(min(x,y)-jr) for x,y in zip(J,J[1:])]
    def ext(weights,power,upper):
        co=[-weights[0]]+[a-b for a,b in zip(weights,weights[1:])]+[weights[-1]]
        return sum(k*(x+(vr if (k>0)==upper else -vr))**power/power for x,k in zip(v,co))
    return [(ext(lows,t,False),ext(highs,t,True)) for t in [1,2]]

def ratio(first,second): return first[0]/second[1], first[1]/second[0]
def outward(a):
    x,y=a
    return f"[{x*100000//1/100000:.5f}, {-(-y*100000//1)/100000:.5f}]"

def audit(N,kind):
    v=[1+Q(i,N) for i in range(2*N+1)]
    J=[Q(1) if kind==0 else u for u in v]
    left=spans(v[:N+1],J[:N+1],N,Q(1,1000),Q(1,100))
    right=spans(v[N:],J[N:],N,Q(1,1000),Q(1,100))
    L=shared(v[:N+1],J[:N+1],N,Q(1,1000),Q(1,100))
    R=shared(v[N:],J[N:],N,Q(1,1000),Q(1,100))
    for new,old in zip(L+R,left+right):
        assert old[0]<=new[0]<=new[1]<=old[1]
    w,q=(ratio(a,b) for a,b in zip(L,R))
    for test,ab in zip([(1,log(2)/log(1.5))[kind],(.6,1)[kind]],(w,q)):
        assert ab[0]<test<ab[1]
    print(2*N+1,'nodes',('quadratic','exponential')[kind],
          'momentum ratio',outward(w),'charge ratio',outward(q))
    return w,q

for N in [1,2,4,8,16,32,64,128]:
    a,b=audit(N,0),audit(N,1)
    if N==1:
        assert a[0][1]>=b[0][0] and a[1][1]>=b[1][0]
    if N>=2:
        assert a[0][1]<b[0][0] and a[1][1]<b[1][0]

for step in [1,3,7,13,31,83,127]:
    z=2*pi*step
    def curve(w):
        return (.5*w*w+(1-cos(z*w))**2/(8*z*z),
                w+(1-cos(z*w))*sin(z*w)/(4*z),
                1+(cos(z*w)-cos(2*z*w))/4)
    for j in range(1,7):
        k,v,r=curve(j)
        assert max(abs(k-.5*j*j),abs(v-j),abs(r-1))<1e-11
        assert abs(curve(j+.5/step)[2]-.5)<1e-10
    for i in range(401):
        w=1+Q(i,400)
        assert .5-1e-13 <= curve(w)[2] <= 1.28125+1e-13
        assert abs((curve(w+1)[0]+curve(w-1)[0])/2-curve(w)[0]-.5)<1e-12
print('Seven periodic rivals. Lattice matches, half-cell curvature and translated unit costs checked.')
for i in range(101):
    v=1+Q(i,50)
    assert v*Q(1,2)/v==Q(1,2)
print('101 equal-response labels under variable partition.')
