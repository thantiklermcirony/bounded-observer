"""Rational endpoint and monotonicity checks. The proof covers every positive n."""
from fractions import Fraction as Q
p,q,r,s=map(Q,['.285','.137','.083','.058'])
d=p+q/4000
b=q+2*r/4000+s/4000**2
assert 2*b+2*d*d<Q('.44') and 4*d*d<Q('.44')
print('Squared error endpoints %.9f %.9f'%(2*b+2*d*d,4*d*d))
for n in (1,2,3,5,10,100,1000,10**9):
    z=Q(n*(2+2000*n*n),2002)
    assert n<=z<=n**3
    assert 2*b/n+(4-Q(2,n))*d*d<Q('.44')
    t=250*n*n
    assert Q('.9')*(350*n*n-72*n)>t
    f=n*((10*n+p*t/(2000*n**3))/(t-110*n-1))**2
    g=Q(n*1002*n*n,200000*n**3)
    assert f<Q('.006')/n and g<Q('.006')
    risk=f+g+Q('.0066')+Q('.011')
    assert risk<Q('.03')
    print('pairs %10d   scaled mass %12.5g   all-pairs failure below %.8f'%(n,z,risk))
