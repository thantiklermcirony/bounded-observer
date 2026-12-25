"""Exact sample checks for Limit.md. Python standard library."""
from fractions import Fraction as Q
from math import sqrt

# Test the lower trial and the upper parabola throughout a rational grid.
def check(p, M, modes):
    u = p/M
    S = sum(b*x for b,x in modes)
    St = sum(b*x/(1+b*u*u) for b,x in modes)
    lo, hi = p*p/(2*(M+S)), p*p/(2*(M+St))
    def cost(v):
        return p*v-v*v*(M+sum(b*x/(1+b*v*v) for b,x in modes))/2
    assert lo <= cost(p/(M+S))
    error = max(b for b,x in modes)*p*p/(4*M**3)
    assert 2*(hi-lo) <= p*p*error
    for j in range(-32, 65):
        assert cost(u*j/32) <= hi

for p in map(Q, ("0","1/8","1/2","3")):
    for M in map(Q, ("1/2","1","4")):
        for b in map(Q, ("0","1/9","2","27")):
            check(p,M,[(b,Q(2,7)),(b/2,Q(12)),(Q(1,3),Q(1,8))])
print("48 rational laws, lower trial, curvature bound and 97 velocities each.")

print("3D shell, M = p_max = 1, T = 100")
for N in (4,8,16,32,64):
    m = (2*N+1)**3-(N+1)**3
    eps2 = Q(400**2,N**2*(m-2)*(m-4))
    if N >= 16:
        assert eps2 < Q(81,100000)**2 < Q(1,1000)**2
    print("N = %2d  m = %7d  epsilon bound %.10g (rounded)" % (N,m,sqrt(eps2)))

# Escaping products 3, 2, plus n terms of 2/n. The sorted atoms
# tend to (3,2,0,...), leaving a unit drift.
print("Fixed total 7, two atoms, distributed extra inertia 1")
for n in (2,8,32,128,512):
    row = [Q(3),Q(2)] + [Q(2,n)]*n
    assert sum(row)/2 == Q(7,2)
    mse = sum(x*x/2 for x in row[2:])
    assert mse == Q(2,n)
    print("n = %3d  mean square drift error = %s" % (n,mse))

# For a high-only band at gap Omega with C=1/2, E=0, T=1,
# projected evolution error <= (1+C)*sqrt(C/Omega).
for gap in (1,100,10000,1000000):
    err2 = (1+Q(1,2))**2 * Q(1,2*gap)
    assert err2 == Q(9,8*gap)
print("For one high band the squared error bound at unit time is 9/(8*gap).")
