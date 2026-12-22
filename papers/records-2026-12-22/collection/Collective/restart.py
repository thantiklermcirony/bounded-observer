"""Exact probabilities for the prefix predictor and targeted memory experiments."""
from fractions import Fraction as F
from itertools import product
from math import comb
err=F(1,5)
a=1-err
half=F(1,2)

def emission(y,bit):
    return a if y==bit else err

def joint(ys):
    w=[half,half]
    for y in ys:
        w=[p*emission(y,b) for b,p in enumerate(w)]
    return sum(w)

def predictive(ys,split=None):
    mass=F(1)
    p=half
    for i,y in enumerate(ys):
        if i==split:
            p=half
        plus=p*emission(y,1)
        minus=(1-p)*emission(y,0)
        mass*=plus+minus
        p=plus/(plus+minus)
    return mass,p*a+(1-p)*err

def tails(n,p):
    # Entry k is P(Bin(n,p) >= k).
    s=[F(1)]
    for j in range(n+1):
        s.append(s[-1]-comb(n,j)*p**j*(1-p)**(n-j))
    assert not s[-1]
    return s

def budget(p,r):
    for n in range(1,201):
        fixed=tails(n,p)
        cut=tails(n,r)
        score,k=max(((1+u-v)/2,k) for k,(u,v) in enumerate(zip(fixed,cut)))
        if score>=F(19,20):
            return n,k,score
    raise ArithmeticError

def majority(size):
    assert size%2
    return tails(size,a)[size//2+1]

if __name__=='__main__':
    for n in range(1,11):
        stats=set()
        success=F(0)
        clamp=F(0)
        for ys in product((0,1),repeat=n):
            fixed=joint(ys)
            prob,next_one=predictive(ys)
            assert fixed==prob and next_one==joint(ys+(1,))/fixed
            stats.add(next_one)
            j=n//2
            cut=predictive(ys,j)[0]
            assert cut==joint(ys[:j])*joint(ys[j:])
            success+=max(fixed,cut)/2
            if n%2:
                c=int(2*sum(ys)<n)
                best=max(abs(next_one-emission(1,b)) for b in (0,1))
                assert abs(next_one-emission(1,c))==best
                clamp+=fixed*(1+best)/2
        assert len(stats)==n+1
        if n%4==2:
            assert success==half+(2*majority(n//2)-1)**2/4
        if n%2:
            assert clamp==half+(1-2*err)*majority(n)/2
        print(n,'readings,',2**n,'paths,',len(stats),'predictive values, equal likelihood without cut')
    print('protocol, prefix, fixed success event, feedback success event, single score, batches for >=95%, threshold, accuracy, total readings')
    def row(label,r,p,t,m):
        n,k,win=budget(p,t)
        print(label,r,*(f'{float(x):.9f}' for x in [p,t,half+(p-t)/2]),n,k,f'{float(win):.9f}',m*n)
    row('random-clamp',0,half,err,1)
    for r in [1,3,5,7,9,11]:
        v=majority(r)
        row('reset',r,v**2+(1-v)**2,half,2*r)
        row('opposite-clamp',r,err+(1-2*err)*v,err,r+1)
