"""A rational certificate for the threshold and the observable-only lower bounds."""
from fractions import Fraction as F
from pathlib import Path
from math import comb,isqrt
import json

if not __debug__:
    raise RuntimeError('Enable assertions')

# Inputs are decimal *rationals*. H in this table denotes the internal lower bound h.
cases=[('0.298583372727','0','.161'),
       ('.300','.033','.177'),('.302','.075','.200'),
       ('.304','.135','.223'),('.305','.18','.235'),('.306','.24','.247')]

def add(a,b):
    return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0)
            for i in range(max(len(a),len(b)))]
def mul(a,b):
    r=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            r[i+j]+=x*y
    return r
def square(a):
    return mul(a,a)
def sub(a,b):
    return add(a,[-x for x in b])
def positive(poly):
    # Power coefficients on [0,1] to Bernstein coefficients of the same degree.
    n=len(poly)-1
    return all(sum(poly[k]*F(comb(i,k),comb(n,k)) for k in range(i+1))>0 for i in range(n+1))

def upper(a,b,k):
    # Twice the off-diagonal entry is k. Use the integer square root with upward rounding.
    d=(a-b)**2+k*k
    B=10**24
    root=F(isqrt((d.numerator*B*B)//d.denominator)+1,B)
    v=(a+b+root)/2
    assert v>=a and v>=b and 4*(v-a)*(v-b)>=k*k
    return v

def support(row,q):
    r,s,k,l=(F(int(n),10**15) for n in row)
    assert r>0 and s>0 and k>=0 and 2*r>=l>=0
    alpha=s+F(1,16)/r+l/2
    beta=r+F(1,16)/s-l/2
    nu=max(upper(alpha,r,k),upper(beta,s,k))
    root=F('1.414213562373095048801688')
    assert root*root<2
    return nu-k*q*root,l

def covers(p0,p1,params,q,h):
    B,t=support(params,q)
    p=[p0,p1-p0]
    L=sub([B],mul([t],p))
    W=sub([1],mul([2],p))
    M=sub(sub([q],p),mul([h],W))
    A=sub(square(sub([1],p)),square(M))
    # L(p) bounds C from above. Positive determinant excludes the claimed low h.
    return (positive(L) and positive(M) and positive(W) and positive(A)
        and positive(sub(mul([2*q*q],W),mul(square(L),A))))

def verify(entries,verbose=True):
    assert len(entries)==len(cases)
    for (sq,sh,sd),case in zip(cases,entries):
        q,h,d=map(F,[sq,sh,sd])
        assert 0<q and 0<=h and 0<d
        # X upper root of X(1-X) >= 2*q^2 lies below (4-d)/5.
        r=(4-d)/5
        assert F(1,2)<r<1 and r*(1-r)<2*q*q
        u,t=support(case['tail'],q)
        endpoint=F('.1') if q>=F('.306') else F('.16')
        assert 0<u-endpoint*t and (u-endpoint*t)**2<2*q*q
        p=F(0)
        for right,params in case['segments']:
            b=F(right)
            assert p<b<=endpoint and covers(p,b,params,q,h)
            p=b
        assert p==endpoint
        if verbose:
            print('q >= %s    h > %s    delta > %s    H > %s    %d pieces'%(
                sq,sh,sd,format(float(h*d),'.6f'),len(case['segments'])))
    if verbose:
        print('Every dual inequality, determinant sign and interval endpoint passed in exact rationals.')

if __name__=='__main__':
    verify(json.loads(Path(__file__).with_name('dual.json').read_text(encoding='utf8')))
