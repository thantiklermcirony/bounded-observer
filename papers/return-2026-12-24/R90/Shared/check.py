"""Optimize the reference correlation for two energies, using rational flows."""
from pathlib import Path
import runpy
from fractions import Fraction as F
R=runpy.run_path(str(Path(__file__).resolve().parents[1]/'Reference/check.py'))
b,h,Z,goal,eta,channel,rates,up,down=[R[k] for k in
    ['b','h','Z','goal','eta','channel','rates','up','down']]

def matching(d):
    rows=[[F(0) for _ in b] for _ in range(h+d+1)]
    low=high=F(0)
    for j in range(d):
        weights=b[j::d]
        A=sum(weights[::2])
        B=sum(weights[1::2])
        val=A*A+B*B+2*A*B*Z[d][0]
        low+=down(val);high+=up(val)
        if B==0:
            rows[j][j]=rows[j+d][j]=A/2
            continue
        left=F(0)
        for i,w in enumerate(weights):
            k=j+i*d
            z=B if i%2 else A
            right=w/z-left
            assert min(right,left)>=0
            rows[k][k]=z*left
            rows[k+d][k]=z*right
            left=right
        assert left==0
    assert sum(rows[k][k] for k in range(h+1))==F(1,2)
    x,y,fmin=channel(rows)
    assert max(low,x)<=min(high,y) and y-x<F(1,10**22)
    return rows,low,high,fmin

def check():
    print('gap, joint overlap, TV upper, exact upper, attained by sector test')
    for d in range(1,17):
        rows,low,high,m=matching(d)
        a,c=rates(low,high,eta)
        x,y=rates(low,high,F(0))
        possible=m>goal(eta)[1]
        if d==5:
            assert a>F(3092,10000) and x>F(2887,10000) and possible
        else:
            assert c<F(282,1000) and y<F(263,1000)
        if d==3: assert x>R['classical'](eta) and possible
        print('%2d %.10f %.10f %.10f %s'%(d,float(low),float(c),float(y),'yes' if possible else 'upper only'))
    # Fourier arc lower bound for every reference with span <3.
    assert (1-F(63,65))/(1-goal(eta)[1]) < F(86,1000)
    rows,*_=matching(5)
    print('gap 5, Pr(high reference | clock energy k), k=0..16')
    print(' '.join(str(rows[k+5][k]/w) for k,w in enumerate(b)))
    print('Both local energy marginals unchanged, reference balanced for all 16 spacings.')

if __name__=='__main__': check()
