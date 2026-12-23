"""R56. A finite radial test on a ball in curvature -1.
Y,Z,S,B below are integrals divided by 4*pi. The perturbation multiplier is 1.
"""
from fractions import Fraction as Q
from math import comb
if not __debug__:raise RuntimeError('Enable assertions')
def diff(p):
    return [i*p[i] for i in range(1,len(p))]
def norm(p,R):
    return sum(a*b*R**(i+j+1)/Q(i+j+1)
               for i,a in enumerate(p) for j,b in enumerate(p))
def verify(R):
    w=[Q(0)]*18
    for j in range(9):
        w[1+2*j]=Q((-1)**j*comb(8,j),R**(2*j))
    d=diff(w)
    dd=diff(d)+[Q(0)]*2
    Y=norm([x-y for x,y in zip(dd,w)],R)
    Z=norm(d,R)+norm(w,R)
    assert Y==norm(dd,R)+2*norm(d,R)+norm(w,R)
    assert Y>Z>0
    S=2*(Y+3*Z)/3
    B=(Y+3*Z)/3
    assert 2*B==S
    assert 4*B*B==S*(2*Y/3+2*Z)
    score=6*B*B/(S*Y)
    assert score==1+3*Z/Y
    assert (1-score)*Y/(3*Z)==-1
    # eps is a uniform fraction of the reported positive aggregates.
    eps=next(Q(i,10000) for i in range(1,5001)
             if score*(1-Q(i,10000))**2<=(1+Q(i,10000))**2)
    print(R,'score',float(score),'guaranteed fraction',float(eps-Q(1,10000)),
          'first inconclusive grid point',float(eps))
    if R==8:
        print('R8 Y',Y,'Z',Z,'B',B,'S',S,'score',score)
        for i in (1,5,10,15,20,25,26,27):
            # independent relative intervals about the displayed synthetic values,
            # plus a 1% uncertainty in the momentum residual measured in units of 2B
            r=Q(i,100)
            lhs=3*(2*B*(1-r)-2*B/100)**2
            rhs=2*S*Y*(1+r)**2
            print('R8 error',i,'percent plus 1 percent momentum term. Certified?',lhs>rhs)
            if i<=25:assert lhs>rhs
            if i==27:assert lhs<=rhs
for R in (1,2,4,8,16):
    verify(R)
print('Rational integrations and error checks passed.')
