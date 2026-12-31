"""R458 fixed example. Exact rational comparisons only, standard library."""
from fractions import Fraction as F


def unit(x):
    assert 1<=x<=2
    u=(x-1)/(x+1)
    n=20
    lo=sum(2*u**(2*k+1)/(2*k+1) for k in range(n))
    tail=2*u**(2*n+1)/((2*n+1)*(1-u*u))
    return lo,lo+tail


def logs(x):
    assert x>0
    if x<1:
        a,b=logs(1/x)
        return -b,-a
    j=0
    while x>2:
        x/=2
        j+=1
    lo,hi=unit(x)
    l,h=unit(F(2))
    return lo+j*l,hi+j*h


def entropy(x):
    lo,hi=logs(x)
    a,b=logs(1-x)
    return -x*hi-(1-x)*b,-x*lo-(1-x)*a


N=10**9
n=188850000
l,h=logs(F(2))
g,G=logs(F(3))
Hmin,Hmax=entropy(F(3,4))
dl=Hmin-(1-F(n,N))*h
du=Hmax-(1-F(n,N))*l
assert F('0.0000888') < dl <= du < F('0.000089')
print("0.0000888 < extra nats per port < 0.000089")
assert G<F('1.099')
assert (750000000-749895323)*G <= 115000 < (750000000-749895322)*g
print('exact hit threshold = 749895323 high readings')

# Lower and upper decimal rationals for sqrt(3) and upper for 3^(1/100).
a,b=F('1.73205080'), F('1.73205081')
w=F('1.011047')
assert a*a<3<b*b and w**100>3
# Entropy decreases above 1/2. The tilted high probability is
# 3 sqrt(3)/(1+3 sqrt(3)), increasing in sqrt(3).
p=3*a/(1+3*a)
gap=(1-F(n,N))*l-entropy(p)[1]
assert gap>F('.1202')
x=F('.02')
assert entropy(x)[1]+x*G<F('.1201')
print("reference entropy gap > 0.1202 and G_2(0.02) < 0.1201")

C=2*F(1200,799)**2*w*(4*b/(3*b+1))**8
assert C<F('11.15')
eta=F('.000115')
lam=F(1,800)
slack=du+eta+21/(N*lam)
assert F('11.15')*8*slack < x
assert 2*N*eta**2>21*G**2
print("C < 11.15, C * 8 * slack < 0.02 if circuit hit probability >= exp(-21)")
print("ideal miss < exp(-21) by the one-sided bounded sum estimate")

# Reverse bound for the same budget. Integer counts fit in private memory.
xi=F('.000088')
assert 2*N*xi**2>12*G**2
assert N*(dl-xi)>2*h
assert N*(l-Hmax-xi)>13
assert 12>2*h
print("typical set miss <= 2 exp(-12), with room for normalization and rounding")
print("unrestricted rounding error < exp(-13)")
print("All rational comparisons passed.")
