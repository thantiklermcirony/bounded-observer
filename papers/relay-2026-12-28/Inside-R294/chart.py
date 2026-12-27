"""Static data for R294. No external services."""
from math import pi
from half import r0
from bands import heavy,floor
from error import protection

def samples():
    clocks=[]
    for n in (4,6,8,10,12):
        for i in range(101):
            clocks.append([n,i,floor(n,i/100)])
    bounds=[]
    for i in range(200,350):
        choices=['one']+(['two'] if i<300 else [])
        a,b=min([protection(4,pi*i/100,m) for m in choices],key=lambda z:z[1])
        for j in range(21):
            bounds.append([i,j,max(0.,a-b*(j*j/400000)**.5)**2])
    pairs=[]
    for i in range(680,801):
        for odd in (0,1):
            d=(2,2) if not odd else (3,3)
            k=heavy([0.,.25],[2,2],i/100-7)[0]
            pairs.append([i,odd,r0*(1-k/sum(d))])
    return dict(clocks=clocks,bounds=bounds,pairs=pairs)
