"""Integer and rational checks for the record-space gap and boundary bounds."""
from fractions import Fraction as F
from math import log10,log,ceil,sqrt
from itertools import product
from records import counts,key
from bridge import power,step,eye,fringe_ok,spread

def birth(s):
    # At t the smallest proportion among unrestricted bridges having one
    # prescribed order of first visits. Extending t cannot reduce the floor.
    t=max(1,2*s*(s+2)**2)
    b=counts(s,t)
    k=F(1)
    for r in range(1,s+1):
        a=power(r,t)
        for x in product('ud',repeat=r):
            for j in range(r+1):
                k=min(k,F(b[''.join(x),j],a[x.count('d')][j]))
    assert k>0
    return t,k

def parameters(s):
    t,k=birth(s)
    tables=[power(r,t) for r in range(s+1)]
    ell=t
    while not all(fringe_ok(tables[r],tables[r-1],k/1024) for r in range(1,s+1)):
        tables=[step(A) for A in tables]
        ell+=1
    # Block B consists of two equal pieces. The displayed angle uses the
    # first for coverage and the second for mixing.
    while max(spread(A) for A in tables)>F(1,64):
        tables=[step(A) for A in tables]
        ell+=1
    # Both inequalities persist as walk lengths increase.
    assert all(fringe_ok(tables[r],tables[r-1],k/1024) for r in range(1,s+1))
    return ell,k

def selector(r):
    x='u'*r
    return (x+'hhhh','d'+x+'uhh',x+'udhh','d'+x+'uud')

def check_selector(S):
    tests=0
    for r in range(S+1):
        W=selector(r)
        assert len(set(W))==4 and {len(w) for w in W}=={r+4}
        for s in range(S+1):
            for a in range(s+1):
                def allowed(w):
                    z=a
                    for x in w:
                        z+=int(x=='u')-int(x=='d')
                        if not 0<=z<=s:return 0
                    return 1
                x,y,z,t=map(allowed,W)
                assert x-y-z+t==int(s==r and a==0)
                tests+=1
    return tests

def dark_budget(S):
    # e_m <= C*r^m with C=(S+2)^5/8 and
    # r<=1/(1+9/(2*(S+2)^3)). Use integers for the test.
    L=S+2
    m=max(1,ceil(log(4*L**5)/log(1+9/(2*L**3))))
    def ok(n):
        return 4*L**5*(2*L**3)**n <= (2*L**3+9)**n
    while not ok(m):m+=1
    while ok(m-1):m-=1
    return m

if __name__=='__main__':
    print('Selector placements',check_selector(40))
    print('S   order probability floor    ell    record overlap ceiling   target block m')
    for s in range(1,7):
        ell,k=parameters(s)
        # eta=(R-1)/(R+1)<=1/64 gives relative error <=1/32
        # coverage <=1/1024 costs at most 2/32.
        print('%2d %20.11g %9d       3/32             %7d'%(s,float(k),ell,dark_budget(s)))
    print('alpha for the coarse target gap',float(2*F(31,33)**3-1))
    assert 2*F(31,33)**3-1>F(3,5)
