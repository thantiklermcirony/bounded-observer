"""Compare physical branches, their exact threshold model, and the time cost."""
from math import pi, sin, cos, log, fsum
from fractions import Fraction as F
from itertools import product


def weights(N):
    for i in range(N):
        n = 2*i+1
        yield (n*pi/2, 1/(2*N*N*sin(n*pi/(4*N))**2))


def response(x, law):
    return fsum(w*cos(t*(1-x)) for t,w in law)


def branch(x, y, short, law):
    v = cos if short else sin
    return fsum(w*v(t*(1-x)/2)*v(t*(1-y)/2) for t,w in law)


def threshold(j, k, M, plus):
    return F(sum((r<j)==plus and (r<k)==plus for r in range(M)),M)


def test(N):
    law = list(weights(N))
    assert abs(fsum(w for _,w in law)-1)<1e-12
    assert min(w for _,w in law)>0
    assert max(abs(response(j/N, law)-j/N) for j in range(-N,N+1))<1e-12
    # Discrete cosine interpolation on 4N points, with alias folding.
    for r in range(1,10*N,2):
        s = min(r%(4*N),4*N-r%(4*N))
        for j in {0,1,N//2,N,2*N,3*N-1}:
            assert abs(cos(pi*r*j/(2*N))-cos(pi*s*j/(2*N)))<1.e-10
    J = range(N+1)
    for j,k in product(J,J):
        x,y = 2*j/N-1,2*k/N-1
        p = threshold(j,k,N,True)
        m = threshold(j,k,N,False)
        assert p==F(min(j,k),N) and m==1-F(max(j,k),N)
        assert p+m==1-F(abs(j-k),N)
        assert abs(branch(x,y,True,law)-p)<1.e-12
        assert abs(branch(x,y,False,law)-m)<1.e-12
    return 2*(N+1)**2


if __name__=='__main__':
    print('Both conditional output matrices, exact threshold entries against amplitudes.')
    print(sum(test(N) for N in range(1,33)), 'entries passed, N = 1 to 32')
    print(' N     mean delay    longest delay    max error on 2001 points    N x error')
    for N in (1,2,4,8,16,32,64,128,256,512):
        law=list(weights(N))
        mean=fsum(w*t for t,w in law)
        err=max(abs(response(j/1000,law)-j/1000) for j in range(-1000,1001))
        assert err<=1/N
        assert (2/pi)*log(N+1)<=mean
        print(f'{N:4}   {mean:12.7f}   {law[-1][0]:13.7f}   {err:16.9f}             {N*err:8.6f}')
    # A paired finite packet with means ±31/32. Dimensionless distances
    # D_G = 8+6m-4a at halfway, a=0 or m/2, m=32.
    for s in (1,-1):
        x=F(s*31,32)
        q=(1+x)/2
        mean=q*136+(1-q)*200
        expected=q*F(2,3)+(1-q)*F(1,2)
        assert mean==168-32*x
        print(f'packet {x}: short={q} E[D_G]={mean} limiting E[area share]={expected}')
    # Opposite coherences from two calibrated instruments with the same marginal bits.
    x,y=-.5,.5
    L=branch(x,y,True,list(weights(4)))+branch(x,y,False,list(weights(4)))
    assert abs(L-.5)<1e-12
    print('coherence at -1/2, +1/2:', f'threshold={L:.8f} square-root={(3**.5/2):.8f}')
