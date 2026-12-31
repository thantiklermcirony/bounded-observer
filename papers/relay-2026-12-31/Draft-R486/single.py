"""R486. Counts hidden between two reads. All data are synthetic."""
from fractions import Fraction as Q
from math import comb, cos, log, log2, pi, sin, sqrt, tan
from cmath import exp
from random import Random


def cumulative(n, p):
    """Binomial upper tails as integers with a common denominator."""
    a, b = p.numerator, p.denominator
    out = [0]*(n+2)
    for j in range(n, -1, -1):
        out[j] = out[j+1] + comb(n, j)*a**j*(b-a)**(n-j)
    assert out[0] == b**n
    return out


def first(p0, p1):
    """First fixed n admitting a nonrandomized integer threshold."""
    for n in range(1, 1001):
        a, b = cumulative(n, p0), cumulative(n, p1)
        for j in range(n+1):
            if 100*a[j] <= a[0] and 100*b[j] >= 99*b[0]:
                print(f'null {p0}, alternative {p1}, trials {n}, cutoff {j}, '
                      f'false alarm <= {a[j]/a[0]:.8f}, power >= {b[j]/b[0]:.8f} (rounded)')
                return n, j
    raise AssertionError('increase search range')


def counting():
    for m in range(2, 18):
        for h in range(1, 17):
            for start in range(h):
                reads = [((start+1+k)%h-start-1)%h for k in range(m)]
                assert sum(k == guess for k, guess in enumerate(reads)) == min(m, h)
            # A supplied fresh bit implements a shift by an involution.
            def flip(j, b):
                return (j+1-2*b)%h, 1-b
            for j in range(h):
                assert flip(j, 0) == ((j+1)%h, 1)
                for b in (0, 1):
                    assert flip(*flip(j, b)) == (j, b)
    print('256 count/dimension pairs attain min(1,h/M) for every start. Auxiliary involutions pass.')


def clocks():
    rng = Random(4861)
    for m in range(2, 21):
        c = pi/m
        v = [(-1)**j*sqrt(2/m)*sin((j+1)*c) for j in range(m-1)]
        w, z = v+[0], [0]+v
        u = [(a-b)/(2*cos(c/2)) for a, b in zip(w,z)]
        t = [(a+b)/(2*sin(c/2)) for a, b in zip(w,z)]
        assert abs(sum(x*y for x,y in zip(u,t))) < 1e-12
        assert all(abs(x*x+y*y-2/m) < 1e-12 for x,y in zip(u,t))
        assert all(abs(sum(x*x for x in row)-1) < 1e-12 for row in (u,t))
        for r in range(11):
            theta = 2*(pi-c)*(r/10)
            phases = [theta*(j/(m-1)-0.5) for j in range(m)]
            weights = [1.0 if r==10 else 0.9+0.2*rng.random() for _ in range(m)]
            amps = [sqrt(a/sum(weights)) for a in weights]
            # States in the energy basis, then in the Fourier read basis.
            states = [[a*exp(1j*k*f) for a, f in zip(amps, phases)] for k in range(m)]
            def norm(coeff):
                return sqrt(sum(abs(sum(a*b for a,b in zip(coeff, row)))**2
                                for row in zip(*states)))
            p = sum(abs(sum(a*exp(-2j*pi*k*j/m) for j,a in enumerate(row)))**2
                    for k,row in enumerate(states))/(m*m)
            a = tan(theta/4)*tan(c/2)
            assert norm(u) <= a*norm(t)+1e-10
            assert sqrt(max(2*p-1,0)) <= a+sqrt(m*max(1-p,0)*(1+a*a))+1e-10
            assert p <= (1+(m-1)*sin(min(pi,theta)/2))/m + 1e-10
            if r==10:
                assert abs(p-1)<1e-12 and abs(a-1)<1e-12
    print('209 coherent clock examples passed. Fourier equality at all 19 sizes.')
    # Exact exclusion of ideal p >= 471/500 when M=4 and theta <= pi.
    p, a, lower = Q(471,500), Q(83,200), Q(94,100)
    assert (1+a)**2 > 2 and 2*p-1 >= lower**2 and lower > a
    assert (lower-a)**2 > 4*(1-p)*(1+a*a)
    assert p + Q(1,125) == Q(19,20)
    print('M=4, closed width <= pi implies ideal success < 471/500 (rational test).')


def trajectory(n, cutoff):
    # No independent resets. Noise depends on the previous reported success.
    rng = Random(486)
    state, m, hit = 3, 4, True
    total = visits = 0
    lr, cross = Q(1), None
    for j in range(1,n+1):
        before = state
        k = rng.randrange(m)
        visits += k
        state = (state+k)%m
        error = rng.randrange(100 if hit else 200) == 0
        observed = (state+int(error))%m
        hit = (observed-before)%m == k
        total += int(hit)
        lr *= Q(99,95) if hit else Q(1,5)
        if cross is None and lr >= 100:
            cross = j
    assert total >= cutoff
    q = max(1/m, total/n-sqrt(log(100)/(2*n)))
    bits = q*log2(q*m)+(1-q)*log2((1-q)*m/(m-1))
    print(f'Synthetic ongoing record: {total}/{n} correct, {visits} hidden visits, '
          f'{2*n} reads, first likelihood ratio >= 100 at {cross}.')
    print(f'Separate fixed-time 99% lower bounds: mean success {q:.6f}, '
          f'conditional information {bits:.6f} bits per trial (rounded).')
    # A decoder that hears the gap duration wins even with no register.
    assert sum(int((k+2)-2==k) for k in range(m)) == m
    print('A leaked duration alone gives 4/4 correct counts with a one-level device.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    counting()
    clocks()
    first(Q(17,32), Q(15,16))
    first(Q(25,32), Q(15,16))
    trajectory(*first(Q(19,20), Q(99,100)))
