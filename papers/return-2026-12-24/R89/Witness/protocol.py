"""Fixed four-arm test. Optional JSON input contains exactly four event counts.
Each count must include all 12,000 launches in the denominator. Input keys
r0, r1 = raw zero counts; z0, z1 = successful zero reports in detector arms.
This file never generates or saves empirical observations.
"""
import argparse, json
from fractions import Fraction as F
from math import exp, sqrt
from pathlib import Path

N=12000
e=F(1,50)
def gap(r0,r1,z0,z1):
    return max(0,r1-e)*max(0,z0-e+r0-e-1)-min(1,z1+e)

def compare(d):
    if type(d)!=dict or set(d)!={'r0','r1','z0','z1'}:
        raise ValueError('Supply four counts in r0,r1,z0,z1')
    if not all(type(x)==int and 0<=x<=N for x in d.values()):
        raise ValueError('Use counts from independent 12000-trial arms.')
    return gap(**{k:F(v,N) for k,v in d.items()})

def check():
    r=F(64,65)**16
    p=F(16,17)**16
    q=(1-sqrt(r))/(1-sqrt(p))
    assert compare(dict(r0=N,r1=N,z0=N,z1=N))<=0
    assert compare(dict(r0=N,r1=N,z0=N,z1=0))>0
    assert compare(dict(r0=0,r1=N,z0=N,z1=0))<=0
    for k in range(21):
        for i in range(21):
            for j in range(21):
                # Count-only extremal responses to other layers, no rounding
                a,b,c=F(k,20),F(i,20),F(j,20)
                assert gap(b,c,b*a+1-b,c*a)<=0
    margin=gap(1,r,q,q*p)
    err=4*exp(-2*N*float(e*e))
    assert margin>.065 and err<.000271
    print('DESIGN ONLY. 9261 counted extremal cases passed.')
    print(f'{4*N} planned trials, union bound {err:.9f}, ideal expected-frequency margin {margin:.9f}')

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--counts',type=Path)
    args=parser.parse_args()
    if args.counts is None:
        check()
    else:
        z=compare(json.loads(args.counts.read_text(encoding='utf8')))
        print('Conservative difference',z,float(z))
        print('Reject fixed counted channel under protocol assumptions.' if z>0 else
              'No rejection of fixed counted channel.')
