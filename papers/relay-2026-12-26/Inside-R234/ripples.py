"""Resolution tests. Exact identities and rational enclosures, then numerical checks."""
from fractions import Fraction as Q
from math import cos, sin, tau, isqrt, fsum
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def bounds(lam, n, precision=10**24):
    # Average of q^2 weighted by the transverse volume factor.
    t = lam/n**2
    v = 1-t*t
    assert 0 < v <= 1
    i = isqrt(v.numerator*precision**2//v.denominator)
    sl, sh = Q(i,precision), Q(i+1,precision)
    assert 0 < sl and sl**2 <= v < sh**2
    lo, hi = lam**2/(sh*(1+sh)), lam**2/(sl*(1+sl))
    return max(lo,lam**2/2), hi


def means(lam,n):
    # Evaluate the local terms, including the divergence. Integrate in phase.
    t=lam/n**2
    for k in range(2048):
        c,s=cos(tau*k/2048),sin(tau*k/2048)
        a=1+t*c
        q=lam*c/a
        ap=-n*t*s
        qp=-n*lam*s/a**2
        qpp=-n*n*lam*(c/a**2+2*t*s*s/a**3)
        lap=(a*qpp+ap*qp)/54
        f=1+q/54
        full=a*(f*q-27*(f-1)**2)-lap
        yield a*q,a*q*q,full,lap


def mean(vals):
    return fsum(vals)/len(vals)


def report():
    lam=Q(1,2)
    print('N     ||a-1||     ||da||      linear       square lower          square upper       action mean')
    for n in [1,2,4,8,16,64,1024,10**6]:
        low,high=bounds(lam,n)
        assert high-low<Q(1,10**22) and low>=Q(1,8)
        print(f'{n:<7} {float(lam/n**2):.3g} {float(lam/n):13.4g}  0    '
              f'{low.numerator*10**14//low.denominator}/1e14 '
              f'{high.numerator*10**14//high.denominator+1}/1e14    {float(low/108):.10f}')
    print('Exact limits 0',lam**2/2,lam**2/216)
    for n in (1,2,3,5,8,13,21,34,55):
        for lam in (Q(1,8),Q(1,2),Q(4,5),-Q(3,4)):
            lo,hi=bounds(lam,n)
            lin,sq,full,lap=map(mean,zip(*means(float(lam),n)))
            assert abs(lin)<2e-15 and float(lo)-1e-13<=sq<=float(hi)+1e-13
            assert abs(lap)<1e-12 and abs(full-sq/108)<1e-12
    print('Direct phase quadrature: 36 linear, square, action and divergence checks')

    # Second-order jet interpolation on a binary cube, extrapolating beyond it.
    def f(z):
        a,b,c,d=z
        return 3-a+7*b*c+3*a*b*d+2*a*b*c*d
    vertices=list(product([0,1],repeat=4))
    for x in product([Q(-1),Q(1,3),Q(1),Q(5,2)],repeat=4):
        acc=Q(0)
        for bits in vertices:
            w=Q(1)
            for coord,bit in zip(x,bits):
                w*=coord if bit else (1-coord)
            acc+=w*f(bits)
        assert acc==f(x)
    print('Binary interpolation and extrapolation at 256 rational points')
    for m in range(2,16):
        for r in range(1,17):
            assert (Q(1-m)+Q(1,r)<0)==((m,r)!=(2,1))
    print('Scaling exponent signs: 224 cases, sole boundary (2,1)')
    # Four spatial dimensions, product of surfaces, bounded-slope detector.
    for n in (1,4,16,64,256):
        lam=Q(1,2)
        amp=lam/(n*isqrt(n))
        assert amp*amp*n**3==lam**2
        prod=amp**2*n**4
        assert prod*Q(1,2*n)*Q(1,4)==Q(1,32)
        # Direct computation including the two oscillating area factors.
        c=[cos(tau*k/96) for k in range(96)]
        a=[1+float(amp)*q for q in c]
        curv=[float(amp)*n*n*q/w for q,w in zip(c,a)]
        obs=[]
        for i,j in product(range(96),repeat=2):
            w=(1+c[i]*c[j])/(2*n)
            obs.append(w*curv[i]*curv[j]*a[i]*a[j])
        assert abs(mean(obs)-1/32)<1e-14
    print('Paired curvature product: 5 checks with fixed surviving mean 1/32')
    # Fixed mask changes the linear average in a known way, integration by parts.
    for n in [1,2,4,7,16]:
        p=[tau*j/2048 for j in range(2048)]
        for k in [1,2,4,7,16]:
            direct=mean([(1+cos(k*x))/(2*k)*.5*cos(n*x) for x in p])
            ibp=mean([.5*sin(k*x)*.5*sin(n*x)/n for x in p])
            target=float(Q(1,8*n)) if k==n else 0.
            assert max(abs(direct-target),abs(ibp-target))<1e-14
    print('25 spatial masks, direct versus integrated linear reading')
    # Finite mesh error, w Lipschitz. Approximate each change of w from samples.
    for n in [1,4,16]:
        for size in [13,29,97]:
            h=tau/size
            for k in [1,4,16,32]:
                w=lambda j: (1+cos(k*j*h))/(2*k)
                ap=lambda j: -.5*sin(n*j*h)/n
                a=fsum(ap(j)*(w(j+1)-w(j)) for j in range(size))/tau
                target=.125/n if k==n else 0.
                assert abs(a-target)<=.5*h/2+1e-14
    print('36 sampled reconstructions within the a priori bound')


if __name__=='__main__':
    report()
