"""Exact arithmetic for Patches.md. No experimental measurements."""
from fractions import Fraction as Q
from math import comb


def derivative_moment(j):
    # Use pi > 3.14 in L1 Fourier norms of sinc^8.
    return (Q(1, 3+j)+Q(1, 5-j))/(2*Q(314, 100)**2)


def radial(n):
    return Q(1, n+1)+Q(1, 15-n)


def full_bound(n, weights):
    return Q(80, 3)*sum(a*b*radial(n+j+k)
                       for j, a in weights.items() for k, b in weights.items())


def check():
    assert max(derivative_moment(j) for j in range(-1, 4)) < Q(1, 20)
    for j in range(4):
        assert derivative_moment(j-1)+derivative_moment(j) < Q(1, 10)
        assert 4*derivative_moment(j) < Q(1, 5)
    for j in range(3):
        assert (2*derivative_moment(j-1)+3*derivative_moment(j)
                +derivative_moment(j+1)) < Q(3, 10)
        assert 32*derivative_moment(j) < Q(8, 5)
    assert 20**2*3*Q(22, 7) < 62**2
    lap = 3*sum(comb(2,j)*2**j for j in range(3))
    assert lap == 27  # Bound separating directions. Sharpen on the undifferentiated window.
    lap -= 2  # The Fourier moment directly bounds the full Laplacian of f.
    assert 3*(3*sum(comb(3,j)*2**j for j in range(4)))**2 < 141**2
    assert 62**4*lap**3 < 700**4
    assert 62*5 == 310 and 62*lap == 1550 and 62**2*lap*141 < 3720**2
    print('patch amplitudes M and slopes L: sender 1/10 3/10, receivers 1/5 8/5 each')
    full = []
    for n, source, arm in [(4,7,12), (5,6,11), (6,6,11)]:
        assert full_bound(n, {-1:1,0:1}) < source**2
        assert full_bound(n, {0:4}) < arm**2
        full.append(source+2*arm)
    print('sum over three unsplit profiles, powers -1/2,0,1/2:',*full)
    M, L = Q(1,10)+2*Q(1,5), Q(3,10)+2*Q(8,5)
    scale = [x*M for x in (310,700,1550,3720)]
    assert scale == [155,350,775,1860] and 700*L == 2450
    print('mesh  per-profile count bound   total ordinary norm   slope   slope with free rotation')
    for m in (1,2,4,8,16,32):
        N=(100*m+5)**3
        assert 4**2*3<7**2 and 17+8<=25
        print('1/'+str(m),N,350*N,2450*N,(2450+1860*m)*N)
    # Clock commutator with unit energy spacing, G_10 nonzero.
    # Normalize the result by |G_10|^2 and geometric product summed over patches.
    def mul(x,y):
        return [[sum(x[i][a]*y[a][j] for a in range(2)) for j in range(2)] for i in range(2)]

    def bracket(x,y):
        xy,yx=mul(x,y),mul(y,x)
        return [[xy[i][j]-yx[i][j] for j in range(2)] for i in range(2)]

    g=[[3,1],[1,3]]
    H=[[0,0],[0,1]]
    double=bracket(g,bracket(H,g))
    assert double==[[2,0],[0,-2]]
    print('two-level ground-state normalized cubic coefficient',Q(double[0][0],6))
    assert sum(map(sum, double)) == 0  # symmetric two-level packet
    print('symmetric two-level packet cubic coefficient',sum(map(sum,double)))


if __name__=='__main__':
    check()
