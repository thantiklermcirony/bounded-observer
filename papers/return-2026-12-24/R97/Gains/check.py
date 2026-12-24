"""Exact synthetic identification, with independently measured detector errors."""
from pathlib import Path
import runpy
from fractions import Fraction as Q
from itertools import product

if not __debug__: raise RuntimeError('Enable assertions')
lib=runpy.run_path(str(Path(__file__).resolve().parents[1]/'Calibrate/check.py'))
point,compose,inverse,chart=[lib[x] for x in ['point','compose','inverse','chart']]
kinds={4:(Q(1),Q(1),528),3:(Q(2,9),Q(2,3),1056)}
states=[(2,0),(4,0),(2,2),(4,2)]
masks=[Q(1),Q(5,11),Q(1,11)]

def make(d,T,X):
    A,B,O=kinds[d]
    # Assemble from each bank, keeping odd paths separate and charging
    # the collective spin and phase squares to the no-change part.
    strengths=[]
    for k,l in states:
        left,right=[],[]
        for h in (k,-k):
            cy,spin,odd=(12,36,24) if d==4 else (12-Q(3,2)*h,36+Q(9,2)*h,48-3*h)
            # central squares: (8+h)/2 + 2*(4-h) = 12-3h/2
            left.append(11*odd)
            right.append(T*(12*cy-h*h/A)+X*(12*spin-l*(l+2)/B))
        assert sum(left)==O
        strengths.append(sum(left)+sum(right))
    return strengths

def branch(d,f):
    A,B,O=kinds[d]
    u,v=f[0]-f[1],f[0]-f[2]
    return f[0]-(12*A-Q(1,3))*u-54*B*v

def recover(d,f):
    A,B,O=kinds[d]
    size=O/branch(d,f)
    T,X=size*A*(f[0]-f[1])/24,size*B*(f[0]-f[2])/16
    assert size>0 and T>0 and X>0
    assert make(d,T,X)==[size*x for x in f]
    return T,X

def solve_mask(y):
    assert all(0<=v<=1 for v in y)
    H=compose(inverse(chart(*y[:3])),chart(*masks))
    ratio=[point(inverse(H),v) for v in y]
    assert ratio[:3]==masks
    tA,tB,z=ratio[3:]
    assert tA>1 and tB>1
    a,b=1-1/tA,1-1/tB
    assert a+b<1
    f=[Q(1),1-a,1-b,1-a-b]
    assert z in [Q(1,2),Q(7,16)]
    d=4 if z==Q(1,2) else 3
    T,X=recover(d,f)
    q=branch(d,f)
    F=compose(H,(1,0,0,q))
    lib['physical'](F)
    return d,T,X,F,f,q

single=twin=0
for d,T,X,F in product(kinds,[Q(1,9),Q(2,3),Q(1),Q(4)],[Q(1,2),Q(1),Q(3,2)],lib['channels']):
    x=make(d,T,X)
    O=kinds[d][2]
    # For G, count all changed paths, or a mask of 5 or 1 of the 11 partners.
    # The left bank uses k=2.
    left=264 if d==4 else 462
    y=[point(F,m*O/x[0]) for m in masks]+[point(F,O/X0) for X0 in x[1:3]]+[point(F,left/x[0])]
    device,t,s,cal,f,q=solve_mask(y)
    assert (d,T,X)==(device,t,s)
    assert [point(cal,j) for j in (0,1,Q(1,3))]==[point(F,j) for j in (0,1,Q(1,3))]
    assert point(cal,q/f[3])==point(F,O/x[3])
    single+=1
    if x[1]<x[2]:
        f,rec,_,_=lib['solve'](lib['predict'](x,F))
        match=point(inverse(rec),y[0])*f[0]
        assert [j for j in kinds if branch(j,f)==match]==[d]
        assert recover(d,f)==(T,X)
        twin+=1

xr=make(4,Q(1),Q(1))
xc=make(3,Q(44,195),Q(44,65))
f=Q(66,65)
assert all(c==r*f for c,r in zip(xc,xr))
for c,r in zip(xc,xr):
    assert Q(33,65)*1056/c==528/r
    assert Q(65,66)*c==r
assert 264/xr[0]!=Q(33,65)*462/xc[0]
print('Exact single-device reconstructions and unused AB predictions:',single)
print('Exact Twin plus tag reconstructions for a>b:',twin)
print('Matched strengths scale:',f,'  Hidden tag gain:',Q(33,65))
print('First five settings matched. Left G readings:',264/xr[0],Q(33,65)*462/xc[0])
print('Normalized full G tags with common detector:',528/xr[0],1056/xc[0])
print('At G, AB and every listed preparation, squared splittings coincide when g^2 rescales by 65/66.')
