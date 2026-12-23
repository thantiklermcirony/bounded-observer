"""Coherent scale labels, pilot dimension, conjugate price. No external data."""
from flint import arb as A, ctx
from fractions import Fraction as F
import numpy as np

ctx.prec=192
one=A(1)
pi=A.pi()
M=32768
D=168000
A0=128
k=8
levels=[800*j-50800 for j in range(A0)]
unit=one/400000000
assert D<=2**18 and M+max(levels)+k+1<D//2
assert D//2*F(1,400000000)==F(21,100000)
assert max(levels)*F(1,400000000)==F(127,1000000)
assert k*F(1,400000000)==F(2,100000000)
assert 800*F(1,400000000)==F(2,1000000)
assert len(set(levels).intersection({z+800 for z in levels}))==127
assert F(128)*(1-F(1,128))==127
assert max(levels)*unit < one/6000
print("128 shifts, 127 overlapping atoms after one spacing.")
print("No-pilot binary error at least 127/256. Metric levels",D)
print("Left standard deviation divided by s",(unit*(A(M)*(M+1)/3).sqrt()).str(12))
print("Raw differential standard deviation lower, divided by s",
      (unit*(A(sum(z*z for z in levels))/A0).sqrt()).str(12))
# Recompute the exact clock and signal margins used at the meter.
assert 8*F(1,400000000)+F(4,10**9)==F(24,10**9)
assert F(475+24+1,10**9)==F(5,10**7)
# Path eigenvector, adjacent overlap and incoming price.
theta=pi/18
vec=[((n+9)*theta).sin()/3 for n in range(-8,9)]
adj=sum(u*v for u,v in zip(vec,vec[1:]))
c=theta.cos()
assert abs(adj-c)<A("1e-48")
assert abs(sum(a*a for a in vec)-1)<A("1e-48")
for j in range(17):
    lo=vec[j-1] if j else 0
    hi=vec[j+1] if j<16 else 0
    assert abs((lo+hi)/2-c*vec[j])<A("1e-48")
print("Minimum right price over kappa",(1-c).str(12))
print("Prepared left price over kappa",(1-c*(2*M)/(2*M+1)).str(12))

# Full meter calibration forces a nonzero variance, independent of the
# particulars of the window. This bound assumes the ideal coherent read.
eps=A("4.75e-7")
def meter(name,J,N,m,P,delta,scale,ang,ea,limit):
    n=N+1-m
    assert 0<m<N<J
    beta=one/(pi*eps/P).cos()
    bad=(N+1)/(m*(n*beta.acosh()).cosh()**2)
    tail=A(J).sqrt()/((J//8)*(pi*ea/ang).sin())**8
    assert bad<delta and (2*tail+bad.sqrt())**2<limit
    assert scale**2*(P/3)**3/12<A("1e-9")
    assert scale*(P/3+9*unit)<A(".001")
    assert (1-A(".001")**2/4)>A(".999999")
    span=pi*N/P
    assert span*unit<A(".13")
    var=((1-2*delta)/(2*eps))**2
    lower=c*A(".499")*(unit*A(".999999"))**2*var
    upper=c*(unit*span)**2/2
    assert lower>A("3.4e-6") and upper<A(".0082")
    print(name,"joint failure bound",((2*tail+bad.sqrt())**2).str(10))
    print("  Right kick over kappa between",lower.str(10),"and",upper.str(10))
    # Numerical diagnostic. Recover the R74 polynomial coefficients by
    # sampling its centered form on a circle, then taking a Fourier transform.
    # N is even. Centering at N/2 uses signed frequencies.
    size=1<<N.bit_length()
    u=2*np.pi*np.fft.fftfreq(size)
    a=np.cos(u/2)/np.cos(np.pi*4.75e-7/float(P))
    main=a>1
    a[main]=np.cosh(n*np.arccosh(a[main]))
    a[~main]=np.cos(n*np.arccos(a[~main]))
    a*=m*np.sinc(m*u/(2*np.pi))/np.sinc(u/(2*np.pi))
    coeff=np.fft.rfft(a)/size
    prob=np.abs(coeff)**2
    prob[1:]*=2
    prob/=prob.sum()
    assert sum(prob[N//2+1:])<1e-9
    prob=prob[:N//2+1]
    prob/=prob.sum()
    freq=np.arange(len(prob))*(2*np.pi/float(P))
    moment=np.sum(prob*freq**2)
    assert moment>float(var)
    # At G=0, w(step*(i+1))-w(step*i) is step to relative 1e-15.
    # Use the actual increments individually.
    step=float(scale*unit)
    y=2*np.tanh(step*np.arange(-8,9)/2)
    recoil=0.
    for i,g in enumerate(np.diff(y)):
        recoil+=float(vec[i]*vec[i+1])*np.sum(prob*(1-np.cos(freq*g/float(scale))))
    assert float(lower)<recoil<float(upper)
    print("  Numerical example at zero contrast, right kick over kappa %.6g"%recoil)

meter("Record",65536,8192,168,one/2000,A("1e-18"),one,one/125,A("1e-5"),A("2e-18"))
meter("Bridge",2**23,860160,20941,one/16,A("1e-15"),one/64,one/1000,A("2e-8"),A("8e-16"))
# Independent finite-frame and leakage checks.
for d in (1,7,64,127,128):
    labels=np.arange(A0)
    U=np.exp(2j*np.pi*np.outer(np.arange(d),labels)/A0)/np.sqrt(d)
    assert np.max(np.abs((d/A0)*U@U.conj().T-np.eye(d)))<1e-12
    success=(d/A0)*np.abs(np.diag(U.conj().T@U))**2
    assert np.max(np.abs(success-d/A0))<1e-12
print("Fourier pilots achieved d/128 at d = 1, 7, 64, 127, 128.")
# Write meter labels into an accessible or inaccessible orthogonal tag.
v=np.array([1,2j,-1.,3j],complex)/np.sqrt(15)
def reduce_tag(a):
    return a@a.conj().T
tag=np.diag(v)
corrected=np.array([np.roll(row,-i) for i,row in enumerate(tag)])
assert np.max(abs(reduce_tag(tag)-np.diag(np.abs(v)**2)))<1e-13
assert np.max(abs(reduce_tag(corrected)-np.outer(v,v.conj())))<1e-13
print("Accessible tag uncomputed, inaccessible copy dephased the occupation.")

# Rank-two correlated tags. A rows, E columns. At fixed pilot j the
# accessible pair can be unscrambled without touching the shared partner.
r=np.diag(np.sqrt([.25,.75]))
for j in range(128):
    blank=np.zeros((256,2))
    blank[2*j:2*j+2,:]=r
    for ell in range(8):
        perm=np.arange(256)^(ell%2)
        state=blank[perm]
        assert np.max(abs(state.T@state-r.T@r))<1e-15
        assert np.array_equal(state[perm],blank)
print("Rank-two tag recovery used 256 local levels and identical hidden marginals.")
