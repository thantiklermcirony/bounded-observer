"""R359. Simultaneous readers, exact rational optimizers. Standard library."""
from fractions import Fraction as F
from math import comb, log2
from itertools import product


def binomial(n, g):
    return [comb(n,j)*g**j*(1-g)**(n-j) for j in range(n+1)]


def ratio(n,g,w):
    assert n>=1 and 0<g<=F(1,2) and 0<=w<=1
    if w<=g:
        return F(1)
    if w==1:
        return None
    p = binomial(n,g)
    return 1+n*(w-g)/sum(max(F(0),j-n*w)*pj for j,pj in enumerate(p))


def distribution(n,g,w):
    base = binomial(n,g)
    K = ratio(n,g,w)
    mass = [p*(K if j>n*w else 1) for j,p in enumerate(base)] if K else [F(0)]*n+[F(1)]
    t = sum(mass)
    mass = [p/t for p in mass]
    assert sum(j*p for j,p in enumerate(mass))==n*max(w,g)
    return mass


def brute(n,g,w):
    # Every vertex of the box of class multipliers from 1 to K.
    p = binomial(n,g)
    K = ratio(n,g,w)
    if K is None:
        return
    best = F(0)
    for m in product((1,K),repeat=n+1):
        u = [x*y for x,y in zip(p,m)]
        best = max(best,sum(j*x for j,x in enumerate(u))/sum(u))
    assert best==n*max(w,g)


def verify_labels(n,g,w):
    # The designated fraction is contained in the good copies.
    d = g.denominator
    a = g.numerator
    K = ratio(n,g,w)
    m = distribution(n,g,w)
    rank = [comb(n,j)*a**j*(d-a)**(n-j) for j in range(n+1)]
    per = [x/y for x,y in zip(m,rank)]
    if K is not None:
        assert max(per)==K*min(per)
    else:
        assert min(per)==0
    words = list(product(range(d), repeat=n))
    weights = [per[sum(x<a for x in u)] for u in words]
    assert sum(weights)==1
    for r in range(n):
        small = sum(p for p,u in zip(weights,words) if u[r]<a)
        large = sum(p for p,u in zip(weights,words) if u[r]<d-a)
        assert small==max(w,g) and large>=small
        for x in (small,large):
            t = (1+2*w)/(1+2*x)
            assert 0<=t<=1 and t*(x+(1-x)/3)==(1+2*w)/3
    return sum(p for p,u in zip(weights,words) if all(x<a for x in u))


def pair(K):
    # 1 double success slot, 3 slots per single success, 9 double failures.
    assert 33<=K<=81
    h = K/(2*(K-9))
    a = F(3,4)-h
    b = h-F(1,2)
    spectrum = [h]+[a/3]*6+[b/9]*9
    assert sum(spectrum)==1 and max(spectrum)==K*min(spectrum)
    assert h+a==F(3,4)
    assert h-F(9,16)==(81-K)/(16*(K-9))
    return h-F(9,16)


if __name__=='__main__':
    for x in range(330,811):
        pair(F(x,10))
    print('481 exact two-reader constructions. Sector covariance at ratios 33,45,81:',
          ' '.join(str(pair(F(k))) for k in (33,45,81)))
    count = 0
    for n in range(1,7):
        for g in (F(1,2),F(1,3),F(1,4),F(2,5)):
            for t in range(9):
                w = F(t,8)
                brute(n,g,w)
                if n<=4:
                    verify_labels(n,g,w)
                count += 1
    print(count,'exact class checks including endpoints and',4*4*9,'label enumerations')
    g,w = F(1,4),F(3,4)
    assert ratio(1,g,w)==9
    print('n   log2 K     log2 K/n   separate/n   minimum deficit/n')
    for n in (1,2,3,4,8,16,32,64,128,256,512):
        x = ratio(n,g,w)
        b = log2(x.numerator)-log2(x.denominator)
        print('%3d %10.5f %10.5f %12.5f %18.5f'%(n,b,b/n,log2(9),log2(3)/2))
    for n in (2,4):
        joint = verify_labels(n,g,w)
        print('n =',n,'ratio',ratio(n,g,w),'all favourable',joint,'independent',w**n)
