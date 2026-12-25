"""R186. Rational enclosures for the density clock. Python standard library."""
from fractions import Fraction as F
from math import comb, factorial

N=64
eta=F(1,256)
lam=768768
def moment(k):
    return F(4**(3*k)*factorial(3*k)**2,factorial(6*k+1))
B1,B2=moment(1),moment(2)
assert B1==F(16,35) and B2==F(1024,3003)
assert lam*eta**2*B2==4
# Density from x=1 to x=6 inclusive. b'= -12u(1-u^2)^2, u=2t-1.
assert 144*F(1,5)*F(4,5)**4<16
assert 4-eta*(4+4*6*4+36*24)>0
assert 8-eta*(8+6*4+36*24)>0
assert 4-eta*(4+6*4)>0
assert 1-eta*(1+6*4)>0
pi=F(22,7)  # upper
beta=pi/(2*lam*B1)
assert 2*beta<eta
chi=lam*beta**2*B2/8
assert chi<F('0.000000656')
# Uniform Taylor remainders, including both rotations and pointer
assert (1-2*beta)**3*F('1.001')**2>1
assert (1-eta)**7*F('1.02')**2>1
control=6*N*chi*F('1.001')
middle=F(5,16)*N*eta**2*F('1.02')
ideal=control+middle
assert ideal<F('0.00057')

# Exact endpoint probabilities for exp(i X_N^2/N) on all zeros.
# Fourier expansion of |sum w exp(i m^2/N)|^2, cosines by Taylor at 0.
# The degree 240 Taylor remainder is <=64^241/241!.
order=240
error=F(64**241,factorial(241))
assert error<F(1,10**35)
den=factorial(order)*N**order
coeff=[(-1)**j*(den//(factorial(2*j)*N**(2*j))) for j in range(order//2+1)]
cache={}
def cosine(t):
    assert 0<=t<=N*N
    if t not in cache:
        y=0
        for c in reversed(coeff):
            y=y*t*t+c
        cache[t]=y
    return cache[t]
sums=[0,0]
for i in range(N+1):
    for j in range(N+1):
        t=abs((N-2*i)**2-(N-2*j)**2)
        a=comb(N,i)*comb(N,j)*cosine(t)
        sums[0]+=a
        sums[1]+=a*(-1)**(i+j)
p0,pN=(F(v,den*4**N) for v in sums)
assert F('0.44551713')<p0-error<p0+error<F('0.44551714')
assert 0<pN-error<pN+error<F('0.00000000000011')
interior=1-p0-pN-2*error
assert interior>F('0.55448')
assert interior-ideal>F('0.5539')
assert ideal**2<F('0.00000033')
print("Density derivatives and five windows checked. B1=16/35 B2=1024/3003.")
print("Reference zero probability in (0.44551713,0.44551714). All changed <1.1e-13.")
print("64 records: ideal schedule error <0.00057, even interior >0.5539, odd <3.3e-7.")

# Initial, final and copy rotation errors. YY bound uses <K> <=4.
# The middle mismatch is the difference of b-weighted means.
eps=F(1,10000)
mismatch=F(1,10**6)
assert F('4.25')**2>18 and F('1.733')**2>3
rotate=pi/4*eps*(8+8*F('4.25')+4)
# Difference of window weights varies with t. See Errors.md for cubic correction.
cubic=lam*B1*N*2*eps*eta**3*F('0.064')
assert F('0.064')**2*(1-eta)**5>F(1,16)**2
err=ideal*(1+eps)+rotate+lam*eta*B1/2*mismatch*8+cubic+F('1.733')*eps
assert err<F('0.010')
assert interior-err>F('0.544')
assert err**2<F('0.0001')
print("Window errors <=1e-4, middle weighted difference <=1e-6.")
print("Vector error <0.010, even interior >0.544, odd <0.0001.")

def power(n,t,p):
    return sum(comb(n,k)*p**k*(1-p)**(n-k) for k in range(t,n+1))
assert F('1.01')**24/2**7<F('0.01')
assert power(24,7,F('0.544'))-24*F('0.0001')>F('0.994')
assert power(24,7,F('0.5539'))-24*F('0.00000033')>F('0.997')
print("24 trials: conditional null error <0.01, calibrated power >0.994.")
# Homogeneous spatial curvature enters the radicand. Separate bound.
omega=F(1,10000000)
a=1-36*omega
assert (a-2*beta)**3*F('1.001')**2>1
assert (a-eta)**7*F('1.02')**2>1
# Derivative of y^(-j/2) on y>=a.
for j,u in [(1,F('0.501')),(3,F('1.501')),(5,F('2.501'))]:
    assert F(j,2)**2<a**(j+2)*u**2
assert 36*omega*F('0.501')<F('0.000002')
assert 7*omega*F('0.501')<F('0.00000036')
assert 36*omega*F('1.501')<F('0.000006')
assert 7*omega*F('2.501')<F('0.000002')
# Re-use the preceding error budget with tighter factors.
curved=ideal+rotate/50+lam*eta*B1/2*F('0.00000036')*8+cubic/100+F('1.733')*F('0.000006')
assert curved<F('0.0027')
assert interior-curved>F('0.5517') and curved**2<F('0.0000073')
print("Homogeneous curvature |omega| <=1e-7, even interior >0.5517, odd <7.3e-6.")
print("PASS")
