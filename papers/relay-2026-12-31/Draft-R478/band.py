"""Rigorous finite delay windows. Only integer grid intervals and rational
comparisons enter the bounds. Evaluation of the endpoints is outward.
"""
from itertools import product, combinations
from pathlib import Path
from fractions import Fraction as Q
from functools import lru_cache
import sys

base=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(base/("Draft-R477" if (base/"Draft-R477").exists() else "R477-static")))
from short import U,I,Z,trace
from moments import covariance

w=[0,0,2,2,-2,-2]
lam=[s*(I(6)-I(14*j)/3+j*j).root() for j,s in zip(w,[-1,1]*3)]
x=[(8+y)/16 for y in lam]
sn=[(I(1)-v*v).root() for v in x]
phase=[Z(c,s) for c,s in zip(x,sn)]
h=[v/8 for v in lam]
alpha=[(I(1)-v)/s for v,s in zip(h,sn)]
d=[I(1)/(4 if j else 2) for j in w]
coupling=(I(5)/54).root()
c=[-w[i]*coupling*lam[i]/(4*lam[i]*lam[i]) for i in range(6)]
rho=[(I(5)/2-h[0]-q-h[0]*q)/(4*sn[0]*s) for q,s in zip(h,sn)]
zero=(0,)*6


def key(i,j,a,b):
    return tuple(a*(k==i)+b*(k==j) for k in range(6))


def spectrum(product_launch):
    terms={}
    for i,j in combinations(range(6),2):
        if w[i]==w[j]:
            continue
        if not product_launch and i!=0:
            continue
        for a,b in product([-1,1],repeat=2):
            if product_launch:
                den=lam[i]*lam[j]
                m=I(5).root()*(w[i]-w[j])*d[i]*d[j]*den/(6*den*den)
                # omit common -i in D
                v=m*(b*alpha[j]-a*alpha[i])/4
            else:
                v=c[j]*(I(1)-a*b*rho[j])/4
            terms[key(i,j,a,b)]=v
            assert v.a*v.b>0
    return terms


def square(terms,imag):
    row={}
    for k,a in terms.items():
        for l,b in terms.items():
            v=tuple(x+y for x,y in zip(k,l))
            row[v]=row.get(v,I(0))+(-a*b if imag else a*b)
    return row


@lru_cache(None)
def point(k):
    z=Z(I(1))
    for p,v in zip(phase,k):
        for _ in range(abs(v)):
            z=z*(p if v>0 else Z(p.r,-p.i))
    return z.r


def mod(x):
    return I(max(0,x.a,-x.b),max(x.b,-x.a))


@lru_cache(None)
def attenuation(k,n):
    # Absolute geometric mean over n steps. k nonzero.
    r=point(k)
    assert r.b<U
    end=I(*trace((r.a,r.b),n))
    top=I(1)-end
    return (I(max(0,top.a),top.b)/(n*n*(I(1)-r))).root()


def energy(terms,imag):
    row=square(terms,imag)
    m=row.pop(zero)
    def bounds(n):
        e=sum((mod(v)*attenuation(k,n) for k,v in row.items()),I(0))
        return m-e,m+e
    return m,bounds


def fmt(v):
    k=10**10
    n=v.a*k//U
    assert v.b*k<(n+1)*U
    return "%d"%n


def lag(terms,n):
    return sum((v*v*I(*trace((point(k).a,point(k).b),n))
                for k,v in terms.items()),I(0))


def weak(terms,cut):
    seq=sorted(terms,key=lambda k:-mod(terms[k]).a)
    assert mod(terms[seq[cut-1]]).a>mod(terms[seq[cut]]).b
    assert all(tuple(-v for v in k) in seq[:cut] for k in seq[:cut])
    return {k:terms[k] for k in seq[cut:]}


def run(prod):
    terms=spectrum(prod)
    m,b=energy(terms,prod)
    assert len(terms)==(48 if prod else 16)
    if prod:
        for n in range(20):
            r=lag(terms,n)
            assert r.a<=U*covariance(n)<=r.b
    else:
        assert all(5*v.a>4*U for v in rho[2:])
        assert all(1000*mod(y).a>k*U for y,k in zip(c[2:],[186,186,34,34]))
    cut=16 if prod else 4
    small=weak(terms,cut)
    _,tail=energy(small,prod)
    print("Product launch" if prod else "Correlated launch")
    print("Terms",len(terms),"mean square",fmt(m),"pair accuracy",fmt(I(1)/2+m/4))
    print("lag / signed correlation")
    for n in (0,1,2,3,4,5,6,7,8,9,12,16,24,32,64):
        print(n,fmt(lag(terms,n)))
    print("N   total floor   tail ceiling   projected floor   kept",cut)
    for n in (64,128,192,256,320,384,512,768,1024,2048):
        lo=b(n)[0]
        hi=tail(n)[1]
        v=lo-hi
        print(n,fmt(lo),-int(fmt(-hi)),fmt(v))
        if prod and n==768:
            assert v.a*10000>54*U
    return terms


if __name__=="__main__":
    print("Signed lower endpoints, and outward ceilings where indicated, / 10^10")
    run(True)
    run(False)
