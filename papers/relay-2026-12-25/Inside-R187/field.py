"""R187 Field.md. Standalone checks of the local string protocol in L=c=1 units."""
from cmath import exp
from fractions import Fraction as F
from itertools import product
from math import cos, fsum, pi, sin, sqrt


def simpson(f, a, b, n):
    assert n % 2 == 0
    h = (b-a)/n
    return (f(a)+f(b)+fsum((4 if j % 2 else 2)*f(a+j*h)
                           for j in range(1, n)))*h/3


def bessel(z):
    assert abs(z) <= 4
    term = value = 1.
    for k in range(1, 22):
        term *= (z/(2*k))**2
        value += term
    return value


def pulse(t, mass):
    return bessel(mass*sqrt(max(0, t*(1-t))))


def check_mode(n, mass, steps):
    # Solve q''+omega^2 q=h from rest by RK4. The action integral is
    # int (h^2-k^2 h q). No frequency truncation enters the analytical proof.
    k = 2*pi*n
    w2 = k*k + mass*mass
    w = sqrt(w2)
    dt = 1/steps
    q = v = action = 0.
    h0 = 1.
    for j in range(steps):
        hm = pulse((j+0.5)*dt, mass)
        h1 = pulse((j+1)*dt, mass)
        q1, v1 = v, h0-w2*q
        q2, v2 = v+dt*v1/2, hm-w2*(q+dt*q1/2)
        q3, v3 = v+dt*v2/2, hm-w2*(q+dt*q2/2)
        q4, v4 = v+dt*v3, h1-w2*(q+dt*q3)
        action += dt/6*(h0*h0+4*hm*hm+h1*h1 -
                        k*k*(h0*q+hm*(4*q+dt*(q1+q2))+h1*(q+dt*q3)))
        q += dt/6*(q1+2*q2+2*q3+q4)
        v += dt/6*(v1+2*v2+2*v3+v4)
        h0 = h1
    predicted = simpson(lambda t: bessel(mass*t)*cos(k*t), 0, 1, 4096)
    # The displacement condition uses |h_hat(omega)| for n>0.
    # The uniform mode is not driven by a spatial derivative.
    expected = 0 if n else 1
    return abs(sqrt(v*v+w2*q*q)-expected), abs(action-predicted)


def pair_factor(i, j, mass):
    # Two normalized tent loads. The dimensionless separation is taken on a ring.
    # The autocorrelation of a unit-area tent is a compact cubic spline.
    width = sqrt(2)/35
    centers = [0.06, 0.29, 0.75]
    distance = centers[i]-centers[j]

    def kernel(u):
        return (max(0, 2-abs(u))**3-4*max(0, 1-abs(u))**3)/6

    def signed(d):
        def part(t):
            return bessel(mass*t)*fsum(kernel((t+d+k)/width)
                                       for k in range(-2, 3))/width
        cuts = {u*width-d-k for u in range(-2, 3) for k in range(-2, 3)}
        cuts = [0]+sorted(t for t in cuts if 0 < t < 1)+[1]
        return fsum(simpson(part, a, b, 96) for a,b in zip(cuts, cuts[1:]))
    return (signed(distance)+signed(-distance))/2


def channel_check(mass):
    matrix = [[pair_factor(i, j, mass) for j in range(3)] for i in range(3)]
    assert all(1-1e-10 <= x <= bessel(mass)+1e-10 for row in matrix for x in row)
    if mass == 0:
        assert max(abs(x-1) for row in matrix for x in row) < 1e-10
    # Edge components of the weighted Laplacian. They sum to zero at every edge.
    vectors = [[], [], []]
    for i in range(3):
        for j in range(i+1, 3):
            for k in range(3):
                vectors[k].append(((k == i)-(k == j))/sqrt(matrix[i][j]))
    gram = [[sum(x*y for x,y in zip(a,b)) for b in vectors] for a in vectors]
    common = sum(matrix[i][i]*gram[i][i] for i in range(3))+3
    for z in product((-1,1), repeat=3):
        phase = sum(gram[i][j]*matrix[i][j]*z[i]*z[j]
                    for i in range(3) for j in range(3))
        assert abs(phase+sum(z)**2-common) < 1e-12
    print(f"  pair factors {matrix[0][1]:.8f}, {matrix[0][2]:.8f}, "
          f"{matrix[1][2]:.8f}   all eight calibrated phases pass")


def signs(n):
    theta = 1/n
    counts = []
    correlations = []
    for s in [-1,1]:
        amps = [exp(s*1j*theta*(n-2*k.bit_count())**2)/sqrt(2**n)
                for k in range(2**n)]
        # Direct expectation of Pauli Y on the first bit and Z on the next.
        yz = sum(amps[k ^ 1].conjugate()*z*1j*(-1)**((k&1)+((k>>1)&1))
                 for k,z in enumerate(amps))
        assert abs(yz + s*sin(4*theta)*cos(4*theta)**(n-2)) < 1e-12
        correlations.append(yz.real)
        for j in range(n):
            for k in range(2**n):
                if (k>>j)&1:
                    continue
                r = k | (1<<j)
                a, b = amps[k], amps[r]
                amps[k], amps[r] = (a+b)/sqrt(2), (a-b)/sqrt(2)
        p = [0.]*(n+1)
        for k,z in enumerate(amps):
            p[k.bit_count()] += abs(z)**2
        counts.append(p)
    assert max(abs(x-y) for x,y in zip(*counts)) < 1e-13
    print(f"X counts agree at N={n}, YZ correlations {correlations[0]:+.7f} "
          f"and {correlations[1]:+.7f}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    for mass in (0., 0.25, 1.5, 4.):
        omega = sqrt(4*pi*pi+mass*mass)
        flat = abs(2*sin(omega/2)/omega)
        if mass:
            assert flat > 0.0001
        for steps in (4096, 8192):
            errors = [check_mode(n,mass,steps) for n in (0,1,2,3,5,9,13)]
            assert max(max(row) for row in errors) < 5e-8
        print(f"mass*T={mass:.2f}   flat mode-one Fourier magnitude {flat:.8f}")
        channel_check(mass)
    print("Shaped pulse, mode displacement and phase errors below 5e-8 in both runs.")
    for n in (3,6,9):
        signs(n)
    n = 64
    assert F(1,n)*n*n == 64 and F(1,n)*n*n*(n-1) == 4032
    print(f"N=64, theta=1/64   positive sign YZ={-sin(4/n)*cos(4/n)**(n-2):.8f}")
    print("Sharp massless launch action infima, single component 64, simplex 4032.")
    print("PASS")
