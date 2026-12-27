"""Design costs at n*chi=pi/2. No observations. Binomial zero-error rule."""
from fractions import Fraction
from math import sin,cos,pi,log,log1p,ceil,asin,sqrt
from boundary import target

def size(rate):
    # Each labelled calibration gets 2.5% type-I error. Independence
    # between labels is unnecessary for the union bound.
    return ceil(log(.025)/log1p(-rate))

def cost(n,goal):
    x=pi/(2*n)
    rate=sin(asin(sqrt(1-goal))/n)**2
    r=size(rate)
    assert (r-1)*log1p(-rate)>log(.025)>=r*log1p(-rate)
    assert abs(target(x,asin(sqrt(rate)),n)-goal)<1.e-12
    return rate,r,(n+1)*r

if __name__=='__main__':
    print('No hardware runs. Per label K independent preparations, each ending at uniform t in 1..n.')
    print('n    goal       allowed mismatch     K per label    expected contacts both labels')
    for n in [4,8,16,64,315]:
        for goal in (.90,.99):
            p,r,c=cost(n,goal)
            print('%3d  %.2f       %16.10g   %12d       %16d'%(n,goal,p,r,c))
    # Simple conservative four-use test, all inequalities rational.
    p=Fraction(1,160);r=600
    assert (1-p)**r<Fraction(1,40)
    # sin(4 asin sqrt(p))^2=16*p*(1-p)*(1-2*p)^2
    score=1-16*p*(1-p)*(1-2*p)**2
    assert score>Fraction(9,10) and p<Fraction(1,100)
    print('4-use conservative plan, 600 per label, 3000 expected contacts, 4800 maximum.')
    print('False certificate <= %.10f, success lower bound %.10f'%(float(2*(1-p)**r),float(score)))
    from math import comb
    tail=sum(comb(100,k)*Fraction(9,10)**k*Fraction(1,10)**(100-k) for k in range(81))
    assert tail<Fraction(3,1000)
    print('If success >=0.90, probability <=80 correct in 100 iid blind runs <= %.10f'%float(tail))
    assert 2*(1-p)**r+tail<Fraction(1,20)
