"""Integrated weak tests on one unpaired real packet, using exact Fourier arithmetic."""
from fractions import Fraction as Q
from math import comb, pi

if not __debug__:
    raise RuntimeError("Enable assertions")

# Complex rational pair. Coordinates ordered (t,x,y) in exp(i (n t+k x+l y)).
I = (0, 1)
ONE = (1, 0)
ZERO = (0, 0)
g, eta = Q(1), Q(11)


def mul(z, w):
    a, b = z
    c, d = w
    return a*c-b*d, a*d+b*c


def plus(z, w):
    return z[0]+w[0], z[1]+w[1]


def scale(c, z):
    return c*z[0], c*z[1]


def phase(i):
    return (ONE, I, (-1, 0), (0, -1))[i % 4]


def packet():
    # cos^8(s/2) = sum_{j=-4}^4 binom(8,4+j) exp(i j s)/256.
    coefficients = {}
    for (n,k,l), amplitude, shift in [
            ((-1,0,2), Q(1), 0), ((1,0,2), Q(2,3), 1),
            ((-5,3,8), Q(1,3), 1), ((-5,3,-8), Q(1,4), 0)]:
        for j in range(-4,5):
            key = j*n, j*k, j*l
            z = scale(amplitude*comb(8,4+j)/256, phase(j*shift))
            coefficients[key] = plus(coefficients.get(key,ZERO),z)
    for (n,k,l),(a,b) in coefficients.items():
        assert coefficients[-n,-k,-l] == (a,-b)
        assert n*n == k*k + (1-(eta+g)/16)*l*l
    return coefficients


def time_average(n, derivative=False):
    # Average (chi or chi_t) exp(i n t) over one period. chi=1-cos t.
    if derivative:
        return (0,Q(n,2)) if abs(n)==1 else ZERO
    return ONE if n==0 else (Q(-1,2),0) if abs(n)==1 else ZERO


def axis(k, h, path):
    """Average exp(i k x) over [0,pi/h] as (power of 1/pi, complex coefficient).
    'face' takes the right endpoint minus left divided by interval length.
    'taper' and 'slope' insert 1-cos(2 h x) or its negative derivative.
    """
    if path=="global":
        return [(0,ONE)] if not k else []
    assert (2*k)%h==0
    if path in ("taper","slope"):
        out = []
        for i in (-1,0,1):
            coeff = (0,i*h) if path=="slope" else (Q(-1,2),0) if i else ONE
            for power,piece in axis(k+2*h*i,h,"box"):
                out.append((power,mul(coeff,piece)))
        return out
    diff = plus(phase(2*k//h),(-1,0))
    if path=="face":
        return [(1,scale(h,diff))]
    assert path=="box"
    if k==0:
        return [(0,ONE)]
    return [(1,mul((0,Q(-h,k)),diff))]


def readings(field, path):
    # Intermediate coefficient for each spatial frequency after time averaging.
    terms={}
    for (n,k,l),z in field.items():
        for (m,p,q),w in field.items():
            if abs(n+m)>1:
                continue
            f=mul(mul(z,w),time_average(n+m))
            df=mul(mul(z,w),time_average(n+m,True))
            cols=[plus(scale(n*m-k*p-l*q*(1-g/16),f),mul((0,-m),df)),
                  scale(Q(-l*q,16),f),mul((0,p),f),mul((0,q),f)]
            key=k+p,l+q
            terms[key]=[plus(a,b) for a,b in zip(terms.get(key,[ZERO]*4),cols)]
    values=[[ZERO]*3 for _ in range(4)]
    for (k,l),cells in terms.items():
        for j,cell in enumerate(cells):
            if j>=2 and path=="global":
                continue
            correction="face" if path=="box" else "slope"
            for u,x in axis(k,2,correction if j==2 else path):
                for v,y in axis(l,4,correction if j==3 else path):
                    values[j][u+v]=plus(values[j][u+v],mul(cell,mul(x,y)))
    assert all(b==0 for row in values for a,b in row)
    return [tuple(a for a,b in row) for row in values]


def combine(*args):
    return tuple(sum(c*p[j] for c,p in args) for j in range(3))


def gradient_test(field):
    # Variation psi=chi*w independent of X. The negative spatial derivative
    # built into 'slope' is reversed here. No surface or X-value measurements.
    out=[[ZERO]*3 for _ in range(2)]
    for (n,k,l),z in field.items():
        f=mul(z,time_average(n))
        df=mul(z,time_average(n,True))
        for index,xpath,ypath,cell in [
                (0,"taper","taper",mul((0,-n),df)),
                (0,"slope","taper",mul((0,-k),f)),
                (0,"taper","slope",scale(1-g/16,mul((0,-l),f))),
                (1,"taper","slope",scale(Q(1,16),mul((0,-l),f)))]:
            for u,x in axis(k,2,xpath):
                for v,y in axis(l,4,ypath):
                    out[index][u+v]=plus(out[index][u+v],mul(cell,mul(x,y)))
    assert all(b==0 for row in out for a,b in row)
    return [tuple(a for a,b in row) for row in out]


def value(p):
    return sum(float(c)/pi**j for j,c in enumerate(p))


def interval(p):
    # 333/106 < pi < 355/113. Decimals below are only for presentation.
    lo,hi=Q(113,355),Q(106,333)
    return (sum(min(v*lo**i,v*hi**i) for i,v in enumerate(p)),
            sum(max(v*lo**i,v*hi**i) for i,v in enumerate(p)))


def trial():
    field=packet()
    print("One real field with four nonparallel or opposing periodic packets.")
    print("Prescribed metric. Instrument g = 1. Coefficient eta = 11.")
    for path in ("global","box","taper"):
        A,B,X,Y=readings(field,path)
        N=combine((1,A),(-1,X),(g/16-1,Y))
        D=combine((1,B),(-Q(1,16),Y))
        assert interval(B)[0]>0
        assert interval(D)[0]>0 or interval(D)[1]<0
        assert combine((1,N),(-eta,D))==(0,0,0)
        if path!="global":
            gap=interval(combine((1,A),(-eta,B)))
            assert gap[0]>0 or gap[1]<0
            assert all(interval(col)[0]*interval(col)[1]>0 for col in (X,Y))
        print("%6s  bare %.8f  corrected %.8f  B %.8f  corrected B %.8f" %
              (path,value(A)/value(B),value(N)/value(D),value(B),value(D)))
    a,b=gradient_test(field)
    assert interval(b)[0]*interval(b)[1]>0
    assert combine((1,a),(-eta,b))==(0,0,0)
    print("Gradient-only compact test. Recovered %.8f, signed denominator %.8f."%
          (value(a)/value(b),value(b)))
    print("All four equalities checked coefficientwise in 1/pi.")
    # Unit-time subbox, X=y, spatial |y|<=1. Unit mean temporal gate.
    A,B,X,Y=1-g/16,Q(1,16),Q(0),Q(1)
    assert A/B==15 and A-X-(1-g/16)*Y==0 and B-Y/16==0
    print("Affine subbox. Bare 15, B=1/16. Corrected numerator and denominator both zero.")
    print("PASS")


if __name__=="__main__":
    trial()
