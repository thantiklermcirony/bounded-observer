"""Exact scalar moments and independent finite transfer checks for Loops.md."""
from fractions import Fraction as Q
from math import cos, sin, sqrt, pi
from itertools import product


def solve(M, b):
    """Exact dense elimination. The callers use rational entries."""
    for j in range(len(M)):
        i = next(i for i in range(j, len(M)) if M[i][j])
        M[i], M[j] = M[j], M[i]
        b[i], b[j] = b[j], b[i]
        d = M[j][j]
        M[j] = [v/d for v in M[j]]
        b[j] /= d
        for i in range(len(M)):
            if i == j or not M[i][j]:
                continue
            d = M[i][j]
            M[i] = [v-d*w for v,w in zip(M[i],M[j])]
            b[i] -= d*b[j]
    assert all(type(v) is Q for v in b)
    return b


def integrate(A, B):
    """Solve A Z + Z transpose(B) = -e_1 e_1^T."""
    ij = list(product(range(len(A)), range(len(B))))
    m = [[Q((k==i)*B[j][l] + (l==j)*A[i][k]) for k,l in ij] for i,j in ij]
    z = solve(m, [-Q(i==j==0) for i,j in ij])
    return dict(zip(ij,z))


def full(c, s, g):
    # Full no-click evolution, with the unpopulated mode omitted at c=1.
    if c == 1:
        return [[0,0,-1], [0,-g,-1], [1,1,0]]
    return [[0,0,-1,0], [0,-g,-c,-s], [1,c,0,0], [0,s,0,0]]


def reduced(c,g):
    return [[0,0,1,0], [0,0,0,1], [-1,-c,0,0], [-c,-1,0,-g]]


def overlap(c,d,g):
    if c==d:
        return 1
    S = c*c+d*d
    D = (c*c-d*d)**2
    return 4*g*g*c*d*(D+g*g*S*(2-S))/(2*g*g*S*(2*D+g*g*S*(2-S))+D*D)


def check_moments():
    angles = [(Q(1),Q(0)), (Q(3,5),Q(4,5)), (Q(4,5),Q(3,5)),
              (Q(5,13),Q(12,13)), (Q(12,13),Q(5,13)), (Q(8,17),Q(15,17))]
    means = crosses = 0
    for g in (Q(1,5), Q(1,2), Q(1), Q(3), Q(7,3)):
        for c,s in angles:
            assert c*c+s*s==1
            A = full(c,s,g)
            Z = integrate(A,A)
            assert 2*g*Z[1,1] == 1
            assert sum(Z[i,i] for i in range(len(A))) == Q(len(A),2)/g+g/(c*c)
            means += 1
            for d,r in angles:
                if c==d:
                    continue
                z = integrate(A, full(d,r,g))
                v = integrate(reduced(c,g), reduced(d,g))
                assert z[1,1] == v[1,1]
                assert 0 < 2*g*z[1,1] == overlap(c,d,g) < 1
                R = (c*c+d*d)/(2*c*d)
                L = v[0,1]/c
                Y = v[1,1]
                assert L == v[1,0]/d
                assert 2*g*v[3,1] == -(c*c-d*d)*L
                assert g*g*R*(L+Y)+(R*R-1)*c*d*L == g/2
                assert g*g*R*R*c*d*L + g*g*R*Y + (R*R-1)*c*d*Y == g/2
                crosses += 1
        gram = [[Q(overlap(c,d,g)) for d,_ in angles] for c,_ in angles]
        # Exact Schur complements of the temporal Gram matrix.
        for i in range(len(gram)):
            assert gram[i][i] > 0
            for k in range(i+1,len(gram)):
                for j in range(i+1,len(gram)):
                    gram[k][j] -= gram[k][i]*gram[i][j]/gram[i][i]
    print("Positive definite temporal Gram matrices 5, order 6")
    print("Exact mean and total probability checks",means)
    print("Exact crossed time-waveform checks",crosses)


def swap(x):
    # Relative labels 1,4,7 in H modulo 9.
    return (x[0],x[2],x[1])


def apply(x,phase):
    return tuple((a + phase*b)/sqrt(2) for a,b in zip(x,swap(x)))


def step(z, a,b,phase,g):
    """Full autonomous directed couplings, no use of the reduced equations."""
    x,y,L,R = z
    return (tuple(-1j*(a*l+b*r) for l,r in zip(L,R)),
            tuple(-1j*(b*l+a*phase*r)-g*v for l,r,v in zip(L,swap(R),y)),
            tuple(-1j*(a*i+b*j) for i,j in zip(x,y)),
            tuple(-1j*(b*i+a*phase.conjugate()*j) for i,j in zip(x,swap(y))))


def add(z,w,k):
    return tuple(tuple(a+k*b for a,b in zip(r,s)) for r,s in zip(z,w))


def evolve(x,u,a,b,phase,g):
    zero = (0j,0j,0j)
    z = (x,zero,zero,zero)
    # Compose twelve short Taylor exponentials.
    for _ in range(12):
        t = z
        for k in range(1,32):
            t = add((zero,)*4,step(t,a,b,phase,g),u/(12*k))
            z = add(z,t,1)
    return z[1]


def distance(x,y):
    return sqrt(sum(abs(a-b)**2 for a,b in zip(x,y)))


def finite():
    # The group inverse swaps 4 with 7. The antisymmetric and symmetric
    # states are both accessible. x also has coherence across those sectors.
    h = 1/sqrt(2)
    dark = (0,h,-h)
    x = (h,1j/2,-.5)
    a,b = sqrt((5+sqrt(7))/10),sqrt((5-sqrt(7))/10)
    n = 0
    for u in (0.25,1.,2.,3.,4.,5.,7.):
        assert distance(evolve(dark,u,h,h,1,1),(0,0,0)) < 1e-12
        for g in (0.,.25,1.,2.):
            out = apply(evolve(x,u,h,h,1j,g),-1j)
            f = out[0]/x[0]
            assert distance(out,[f*v for v in x])<1e-12
            if g==0:
                expected = (cos(u*sqrt(1+h))-cos(u*sqrt(1-h)))/2
                assert abs(expected-f)<1e-12
            n += 1
    u = pi*sqrt(5/2)
    for inp in [x,dark,(1,0,0),(0,1,0),(0,0,1)]:
        assert distance(apply(evolve(inp,u,a,b,1j,0.),-1j),inp) < 1e-12
    print("Balanced arm recovery samples",n)
    print("Dark input samples 7, closed scheduled transfers 5")
    # Scalar endpoint error for a static phase offset, no data collected.
    print("phi/pi    worst_mean_Jt     inverse_pair_error    g=1")
    for p in (1/6,1/3,.45,.5,.55,2/3,5/6):
        c,d = cos(pi*p/2),sin(pi*p/2)
        e = (1-overlap(c,d,1))/2
        worst = 2+1/min(c,d)**2
        assert worst >= 4-1e-12 and -1e-12 <= e < .5
        print(f"{p:.6f} {worst:14.6f} {abs(e):22.6f}")
    eps = .0001
    c,d = cos(pi/4+eps/2),sin(pi/4+eps/2)
    assert abs((1-overlap(c,d,1))/(2*eps**2)-.75)<1e-6


if __name__=="__main__":
    check_moments()
    finite()
