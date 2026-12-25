"""Exact inequalities for Trial.md. No experimental inputs."""
from fractions import Fraction as Q
from math import factorial

# Compression through the even oscillator level 2L. g*z*z transports the
# squared residual back from the next unrepresented level.
z, err = Q(0), Q(1)
for j in reversed(range(65)):
    g = Q((2*j+1)*(2*j+2), 4)
    z = 1/(1+Q(4*j+1, 2)-g*z)
    assert z > 0
    err *= g*z*z
assert Q(757,1000) < z < z+err < Q(758,1000)
variance = lambda f: 1-f/2-f*f
lo, hi = variance(z+err), variance(z)
assert Q(46,1000) < lo < hi < Q(49,1000)
print("Static F in (0.757, 0.758), central value %.10f, width %.3g" % (z,err))
print("t first: R(0+) > 0.046 for every k. k first: R(t) -> 0 at t > 0.")
for k in (1,10,100,1000,10000):
    print("k = %5d  R(1) <= %.8g (rounded)" % (k,hi/(k*k)))

# sin(1) >= 1-1/6 by alternating series.
assert Q(1415,1000)**2 > 2
amp = (3*z-2)*Q(5,6)/Q(1415,1000)
assert amp > Q(159,1000)
p, sigma = Q(1,2), Q(1,10**6)
delta = 2*(p+sigma)*sigma
slow, fast = Q(49,10000), Q(65,10**6)
assert delta < 2*sigma
assert (Q(159,1000)-Q(5,64))/16-2*sigma > slow
assert Q(1,16000)+2*sigma <= fast
n = 220000
# For x>0 the degree-20 Taylor polynomial is a lower bound on exp(x).
x = n*slow**2
slow_error = 1/sum(x**i/factorial(i) for i in range(21))
assert slow_error < Q(6,1000)
fast_error = n*fast**2
assert fast_error < Q(1,1000)
print("One pair, slow P > %.10f, fast P <= %.12f" % (slow**2, fast**2))
print("%d independent pairs, decision errors < 0.006 (slow), < 0.001 (fast)" % n)
print("All comparisons exact. Fresh vacuum and ideal register operations assumed.")
