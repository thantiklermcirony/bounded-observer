"""Exhaust the logical schedules. Gates/check.py supplies each physical gate.
Box/check.py supplies the resource certificate. No radial PDE simulation."""
from pathlib import Path
from math import log2
from runpy import run_path
from itertools import product
budget=run_path(str(Path(__file__).resolve().parents[1]/'Box/check.py'))['budget']

def pair(c,x,b):
    b ^= c & x
    return b^c

def act(c,x,y,b,guarded):
    if not guarded:
        return pair(c,x,b)
    s=pair(c,x,0)
    b=pair(s,y,b)
    s=pair(c,x,s)
    assert s==0
    return b

def legal(x):
    return not (x & (x>>1))

def gate(data,i,c,g):
    x=(data>>(i-1))&1
    y=(data>>(i+1))&1
    b=(data>>i)&1
    v=act(c,x,y,b,g)
    return data ^ ((v^b)<<i)

def fib(n):
    a,b=0,1
    for _ in range(n):
        a,b=b,a+b
    return a

def traces(h):
    # Every input and program. After each prefix, unused data are still zero.
    out=set()
    for program in range(1<<h):
        for start in (0,1):
            data=start
            b=start
            for i in range(1,h+1):
                c=(program>>(i-1))&1
                new=gate(data,i,c,i<h)
                assert new==gate(data,i,c,False)
                b=c*(1-b)
                assert new==data+(b<<i)
                data=new
            out.add(data)
            for i in range(h,0,-1):
                data=gate(data,i,(program>>(i-1))&1,i<h)
            assert data==start
    assert out=={j for j in range(1<<(h+1)) if legal(j)}
    assert len(out)==fib(h+3)
    print(f"h={h:2d} starts*programs={1<<(h+1):6d} distinct_data={len(out):4d} reversed=yes")

if __name__=='__main__':
    for c,x,y,b in product((0,1),repeat=4):
        for g in (True,False):
            r=act(c,x,y,b,g)
            assert r==b^(c & (1-x) & (1-y if g else 1))
            assert act(c,x,y,r,g)==b
    for h in range(1,14):
        good={j for j in range(1<<(h+1)) if legal(j)}
        for i in range(1,h+1):
            for c in (0,1):
                assert {gate(x,i,c,i<h) for x in good}==good
    assert gate(4,1,1,False)==6 and gate(4,1,1,True)==4
    print('Guard preserves legal sector h=1..13. Bare update fails on (0,0,1) -> (0,1,1).')
    for h in (1,2,3,4,5,8,12,16):
        traces(h)
    for h in (1,4,16,100):
        for g in (False,True):
            n=28*(1+(h-1)*(3 if g else 1))
            spins=4*(2*h+1+int(g and h>1))
            d=budget(n,spins,angular=310)
            assert d['probability_error']<4.2e-6
            print('guard=%d h=%3d encounters=%5d spins=%4d duration=%d radius=%d rank<10^%d error<4.2e-6'%
                (g,h,n,spins,d['duration'],d['wall_radius'],d['rank_exponent']))
