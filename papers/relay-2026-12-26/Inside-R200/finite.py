"""R199 example. All bounds in this file are computed with rational arithmetic."""
from fractions import Fraction as F
J=F("1e-8")
def H(x,n=28):
    # Argument is the squared speed. Enclose atanh(sqrt(x))/sqrt(x).
    assert 0<x<1
    l=sum(x**i/(2*i+1) for i in range(n))
    return l,l+x**n/((2*n+1)*(1-x))

def check(p1,p2,b,output=True):
    p1,p2,b=map(F,(p1,p2,b))
    l,h=H(b*b)
    target=lambda z:b+((1+b*b)*z-1)/(2*b)
    dist=max(abs(p2-target(l)),abs(p1-target(h)))
    assert dist**2+J*h<F(".00011")**2
    support=lambda p,z:p*b-(b*b+1-(1-b*b)*z)/2
    low=support(p1,l)
    high=support(p2,h)+(dist**2+J*h)/2
    if output:
        print('p in [%.9f, %.9f], E in [%.11f, %.11f], velocity %.8f +/- 0.00011.'%(
            p1,p2,low,high,b))
    return low,high

L=check('.829999999','.830000001','.47749926')
R=check('.989999999','.990000001','.55875500')
q1,q2=F('.9131284'),F('.9131286')
lo=check(q1,q1,'.52039593')
hi=check(q2,q2,'.52039593')
check(q1,q2,'.52039593',False)
A,B=(L[0]+R[0])/2,(L[1]+R[1])/2
assert lo[1]<A and B<hi[0]
print('Matched energy per particle in [%.11f, %.11f].'%(A,B))
# Uniform positive lower slope for all relevant radii by a covering
# with adjacent supporting parabolas, avoiding a smoothness assumption.
for i in range(30):
    p=F(8,10)+F(i,150)
    t=F(8,10)+F(i+1,150)
    b=F(45,100)+F(i,250)
    l,h=H(b*b)
    p0=lambda z:b+((1+b*b)*z-1)/(2*b)
    dist=max(abs(t-p0(l)),abs(p-p0(h)))
    assert dist**2+J*h<(b-F('0.38'))**2
print('Positive velocity above 0.38 at all differentiability radii from 0.8 to 1.')
# Lower axial, upper transverse comparison. No transcendental round-off.
bl=F('.47749926')+F('.00011')
bh=F('.55875500')-F('.00011')
bt=F('.52039593')+F('.00011')
c=F('.909999999')
x=((bh-bl)/(1-bh*bl))**2
y=1-1/(1+2*bt*bt/(1-bt*bt)*(1-(c/q2)**2))**2
axial=H(x)[0]-1
transverse=H(y)[1]-1
print('Axial lower %.10f. Transverse upper %.10f. Ratio lower %.8f.'%(
    axial,transverse,axial/transverse))
assert axial>F('.00410206') and transverse<F('.00338424')
assert axial>F('1.212')*transverse
# Smooth alternative. Exponent > 1.189 by powering positive rationals.
a,b=F('.43011'),F('.54989')
ratio2=b*b*(1-a*a)/(a*a*(1-b*b))
assert ratio2**500>(F('.972219')/F('.740793'))**1189
print('If smooth, logarithmic radial response ratio exceeds 1.189 somewhere.')
print('Decimal reports rounded. Inequalities use the exact rational enclosures.')

# For log bandwidth 0.000005 the exponent multiplier is 250.
# Alternating exponential bounds enclose both ideal swap probabilities.
from math import factorial
def partial(x,N):return sum((-x)**j/factorial(j) for j in range(N+1))
assert 250*axial<2 and 250*transverse<2
pa=partial(250*axial,14)
pt=partial(250*transverse,15)
assert pa<F('.35862') and pt>F('.42910')
assert 1-pa>F('.80086')**2 and 1-pt<F('.75559')**2
assert F('.80086')-F('.75559')>F('.045')
print('Ideal swap overlap below 0.35862 axially, above 0.42910 transversely.')
print('Some trace distance error exceeds 0.0225 in a blind transfer from transverse to axial.')
