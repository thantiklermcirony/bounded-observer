"""R56. Synthetic pooling checks on exact rational rates."""
from fractions import Fraction as F
from itertools import combinations
if not __debug__:raise RuntimeError('Assertions required')
def readings(w,h):
    assert min(w+h)>0 and sum(w)==1
    A=sum(x*y for x,y in zip(w,h))
    B=sum(x/y for x,y in zip(w,h))
    var=sum(x*(y-A)**2 for x,y in zip(w,h))
    assert A*B-1==sum(w[i]*w[j]*(h[i]-h[j])**2/(h[i]*h[j])
                       for i,j in combinations(range(len(w)),2))
    # h^2=1+E and F=2(h-1).
    mean_E=sum(x*(y*y-1) for x,y in zip(w,h))
    assert A*A-1==mean_E-var
    assert sum(2*x*(y-1) for x,y in zip(w,h))==2*(A-1)
    # Exponential h=exp(E/2), F=2(1-1/h), indexed by the same rates.
    assert sum(2*x*(1-1/y) for x,y in zip(w,h))==2*(1-B)
    assert (A==1/B)==(len(set(h))==1)
    return A,B,var
a,b,v=readings([F(1,2),F(1,2)],[F(1),F(2)])
print('Rates 1,2: A, B, 1/B, variance',a,b,1/b,v)
assert a*b==F(9,8)
l,u=F('0.0571909584'),F('0.0571909585')
assert (1-u)**2<1/(a*b)<(1-l)**2
print('Minimum worst relative error is in',float(l),float(u))
n=0
for h in [[F(1),F(2),F(3)],[F(1,2),F(1,2),F(1,2)],[F(1,4),F(7,3),F(9,8)]]:
    for i in range(1,33):
        for j in range(1,33-i):
            readings([F(i,33),F(j,33),F(33-i-j,33)],h)
            n+=1
print(n,'three-region distributions passed exact rate, time, variance and phase checks.')
print('These checks use assigned rates and two distinct energy laws.')
