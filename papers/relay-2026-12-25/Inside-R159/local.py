"""R159. Contact-only motion around a finite ring. Python 3.10+, synthetic.

Exact modular tests of a reversible sweep, a direct small-Hamiltonian replay
and floating checks of the packet construction and locality bounds.
"""

from cmath import exp
from math import ceil, cos, pi, sin, sinh, sqrt


def step(n, r, bit):
    # Next relative position, output flag, exponent of exp(2*pi*i/n).
    return ((r + 1) % n, bit ^ (r == 0), -int(r != 0 and bit == 0))


def sweep(n):
    for start in range(n):
        r, bit, exponent = start, 0, 0
        for _ in range(n):
            r, bit, change = step(n, r, bit)
            exponent += change
        assert (r, bit, exponent % n) == (start, 1, start)
    assert len({step(n, r, b)[:2] for r in range(n) for b in range(2)}) == 2*n
    for delta in (.001, pi/n, 2*pi/n):
        measured = abs(sum(exp(-1j*q*delta) for q in range(n))/n)**2
        target = (sin(n*delta/2)/(n*sin(delta/2)))**2
        assert abs(measured-target) < 1e-12


def norm(v):
    return sqrt(sum(abs(a)**2 for a in v))


def error(x, y):
    assert len(x) == len(y)
    return norm([u-v for u, v in zip(x, y)])


def propagate(edges, state, time):
    # Sparse skew-Hermitian generator -iH with norm <= 1 in these tests.
    # Step <= 1, Taylor through 22 for each step.
    sub = ceil(time)
    h = time/sub
    weights = [(i, j, h*a, -h*a.conjugate()) for i, j, a in edges]
    for _ in range(sub):
        result = state[:]
        term = state
        for degree in range(1, 23):
            nxt = [0.0]*len(state)
            for i, j, a, b in weights:
                nxt[j] += a*term[i]
                nxt[i] += b*term[j]
            term = [u/degree for u in nxt]
            for i, u in enumerate(term):
                result[i] += u
        state = result
    return state


def transfer(n):
    # Direct evolution. No change of basis removing the contact.
    root = exp(2j*pi/n)
    def at(t, r, b):
        return (t*n+r)*2+b
    edges = []
    for t in range(n):
        strength = sqrt((t+1)*(n-t))/n
        for r in range(n):
            for bit in (0, 1):
                q, out, power = step(n, r, bit)
                edges.append((at(t, r, bit), at(t+1, q, out),
                              -1j*strength*root**power))
    for r in range(n):
        state = [0j]*(2*n*(n+1))
        target = state[:]
        state[at(0, r, 0)] = 1
        target[at(n, r, 1)] = (-1j)**n*root**r
        assert error(propagate(edges, state, pi*n/2), target) < 1e-11


def packet(n, width):
    # Free chain in the proof's transported basis. g=1.
    positions = range(-2*width-2, n+3*width+3)
    edges = [(i, i+1, .5) for i in range(len(positions)-1)]
    def envelope(c):
        state = [(8/sqrt(35*width))*cos(pi*(j-c)/(2*width))**4
                 if abs(j-c) < width else 0.0 for j in positions]
        assert abs(norm(state)-1) < 1e-12
        return state
    center = -width-1
    initial = envelope(center)
    start = n+2*width+2
    final = start+width
    err_rate = (8/sqrt(35*width))*sqrt(2*width+3)*pi**3/(4*width**3)
    worst = 0.0
    for t in (start, start+width*.5+.125, final):
        desired = envelope(center+t)
        assert all(not v or j >= n for j, v in zip(positions, desired))
        gap = error(propagate(edges, initial, t), desired)
        assert gap <= t*err_rate + 1e-11
        worst = max(worst, gap)
    print('%4d  %3d  %4d  %4d    %.7f   %.7f' %
          (n, width, start, final, worst, final*err_rate))


def tail(m, scaled_time, s):
    return 2*exp(scaled_time*sinh(s)-(m+1)*s).real/(1-exp(-s).real)


def obstruct(n, m, t, s):
    # Sufficient lower bound on isometry error for the whole relative register.
    unseen = n-1-2*(m//2)
    assert unseen >= 2
    sep = min(n//2, unseen-1)
    e = tail(m, t, s)
    bound = sin(pi*sep/n)-e
    assert bound > 0
    print(n, m, t, '%.4e'%e, '%.8f'%bound)


def single(n, m, t, s):
    unseen = n-1-2*m
    assert unseen >= 2
    factor = sqrt((n-unseen)/n + (sin(pi*unseen/n)/sin(pi/n))**2/(n*unseen))
    bound = (factor+2*tail(m, t, s))**2
    assert bound < 1
    print(n, m, t, '%.8f'%bound)


def midpoint(n, m, t, s):
    unseen = n-1-2*m
    assert unseen >= 1 and m >= 1
    c = cos(pi/n)
    wave = [sqrt(2/n)*sin(pi*j/n) for j in range(1,n)]
    assert abs(sum(x*x for x in wave)-1)<1e-11
    assert abs(sum(x*y for x,y in zip(wave,wave[1:]))-c)<1e-11
    for j in [-1,0,1]:
        assert abs(sinh(j*s)-sinh(s)*sin(pi*j/2))<1e-15
    e = (1+1/c)*sqrt(3/n)*(exp(t*sinh(s)/2-s*m)-exp(-s*m)).real/sinh(s)
    overlap = sin(pi*unseen/n)/sin(pi/n)
    assert abs(abs(sum(exp(2j*pi*j/n) for j in range(unseen)))-overlap)<1e-8
    lower = max(0.,sqrt(2*(unseen-overlap)/n)-2*e)
    bound = (1-lower*lower/2)**2
    assert 0<bound<1
    print(n,m,t,'%.4e'%e,'%.8f'%bound)


def work():
    # R158 masses and first kick. The common spectator cancels from the spread.
    for a, rho in [(.1481314248178, .0219329164248),
                   (1.5325953894958, .7767179036594)]:
        shifts = [sqrt((a+j)**2+rho)-(a+j) for j in range(3)]
        assert shifts[0] > shifts[1] > shifts[2]
        print('m0 %.7f   range %.9f   w*error >= %.9f' %
              (a, shifts[0]-shifts[2], (shifts[0]-shifts[2])/4))


def main():
    for n in range(3, 129):
        sweep(n)
    print('Exact sweep on every starting residue for each size 3 through 128.')
    print('Three phase-bias probability checks at each size. Floating error < 1e-12.')
    transfer(7)
    print('N=7 static transfer. All seven input columns have error < 1e-11.')
    print('Packet check. N, L, opening, closing, max of three errors, window bound')
    for n, width in [(7, 12), (31, 20), (127, 32), (255, 48)]:
        packet(n, width)
    print('All inputs. N, degree, scaled time, tail, isometry error lower bound')
    obstruct(101, 80, 50, .9)
    obstruct(1001, 940, 850, .46)
    obstruct(10001, 9790, 9600, .2)
    print('One plane wave. N, degree, scaled time, success probability upper bound')
    single(1001, 300, 240, .7)
    single(10001, 3200, 3000, .35)
    print('Midpoint refinement. N, distance threshold, integrated cost, error per half, success upper bound')
    midpoint(1001,300,480,.7)
    midpoint(1001,465,850,.4)
    midpoint(10001,3200,6000,.35)
    midpoint(10001,4670,9000,.27)
    print('Separate energy conservation condition. Synthetic first step.')
    work()
    print('PASS. No apparatus or empirical data used.')


if __name__ == '__main__':
    main()
