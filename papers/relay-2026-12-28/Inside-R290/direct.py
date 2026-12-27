"""Deterministic zero-error circuit from any monic integer relation on cot^2.

The return is a polynomial in u=tan(chi), times cos(chi)^T. Create one
private route per unit of the coefficient of u^(2j), with 2j transfers.
Launch all before collecting any. Use one fresh blank at every idle
live position at each slot. Inactive positions need no control or bypass.
A spent label is never paired with a live one, even on the last slot.
All pairs see the same unknown forward rotation. Identity leaves word 0.
Only the final computational readout is measured.

Arguments of compile_layers are coefficients in DESCENDING powers of y.
A tuple (1,-6,1) means y^2-6y+1. Integers are exact throughout the
symbolic replay. The prefix recorder drops spent modes only after checking
they can never rejoin a live path. Full numeric replay keeps all modes.
"""
from math import cos,sin,sqrt,pi,atan
from itertools import product
import numpy as np

def compile_layers(poly):
    assert poly[0]==1 and len(poly)>=2 and all(type(a)==int for a in poly)
    routes=[(2*j,1 if a>0 else -1) for j,a in enumerate(poly) if j for _ in range(abs(a))]
    assert routes
    # A label survives in the tracked set only if some future path needs it.
    # The data label 0 always survives. Launch, relay and collect.
    d=len(poly)-1
    slots=2*len(routes)+2*d-2
    def schedule():
        track={}
        end=1
        for t in range(slots):
            live={0,*track.values()}
            old=set(range(end))-live
            pairs=[]
            if t<len(routes):
                track[t]=end
                pairs.append((end,0))
                end+=1
            elif t<len(routes)+2*d-2:
                for h,(length,_) in enumerate(routes):
                    if t-len(routes)<length-2:
                        pairs.append((end,track[h]))
                        track[h]=end
                        end+=1
            else:
                h=t-len(routes)-2*d+2
                a=track.pop(h)
                pairs.append((0,a) if routes[h][1]>0 else (a,0))
            idle=live-{x for pair in pairs for x in pair}
            for x in sorted(idle):
                pairs.append((x,end))
                end+=1
            if len(old)%2:
                old.add(end)
                end+=1
            assert end%2==0
            yield end,pairs,sorted(old),live,{0,*track.values()}
        assert not track
    used=max(row[0] for row in schedule())
    size=1<<(used-1).bit_length()
    return schedule,slots,size,used

def pad(a,n):
    return a+[0]*(n-len(a))

def evaluate(poly,chi,full=True):
    schedule,T,size,used=compile_layers(poly)
    c,s=cos(chi),sin(chi)
    assert size<=2**19 and T<=600
    data={0:[1]}
    v=np.zeros(size)
    v[0]=1.
    for t,(end,pairs,old,live,target) in enumerate(schedule()):
        # Every wire, including future zero and retired wires, enters a pair.
        permutation=np.concatenate([np.array(pairs,dtype=int).ravel(),np.array(old,dtype=int),
                                    np.arange(end,size)])
        assert len(permutation)==size and np.all(np.bincount(permutation,minlength=size)==1)
        assert not set(old).intersection(live|target)
        if full:
            i,j=permutation[::2],permutation[1::2]
            v[i],v[j]=c*v[i]+s*v[j],c*v[j]-s*v[i]
        assert set(data)==live
        # All referenced new wires had zero amplitudes throughout earlier layers.
        output={}
        for i,j in pairs:
            a=data.get(i,[0])
            b=data.get(j,[0])
            if i in target:
                output[i]=[x+y for x,y in zip(pad(a,t+2),pad([0]+b,t+2))]
            if j in target:
                output[j]=[x-y for x,y in zip(pad(b,t+2),pad([0]+a,t+2))]
        assert set(output)==target
        data=output
    expect=pad([k for a in poly for k in (a,0)][:-1],T+1)
    assert data=={0:expect}
    ideal=sum(a*c**(T-2*j)*s**(2*j) for j,a in enumerate(poly))
    if full:
        assert abs(np.linalg.norm(v)-1)<1e-12 and abs(v[0]-ideal)<2e-12
    return T,size,used,ideal

if __name__=='__main__':
    count=0
    for degree in (1,2,3,4):
        for tail in product(range(-2,3),repeat=degree):
            if not tail[-1]:continue
            evaluate((1,)+tail,.773)
            count+=1
    print(count,"signed polynomials. Every matching, coefficient and full norm checked.")
    print("example       degree    calls   used labels   wires")
    for name,poly,chi in [
        ("pi/4",[1,-1],pi/4),
        ("pi/6",[1,-3],pi/6),
        ("golden",[1,-1,-1],atan(sqrt(2/(1+sqrt(5))))),
        ("pi/8",[1,-6,1],pi/8),
        ("pi/10",[1,-10,5],pi/10),
        ("pi/12",[1,-14,1],pi/12),
        ("pi/15",[1,-28,134,-92,1],pi/15)]:
        T,size,used,p=evaluate(poly,chi)
        assert abs(p)<1e-12
        print(f"{name:9s} {len(poly)-1:7d} {T:8d}{used:7d}{size:7d}{size.bit_length()-1:7d}")
