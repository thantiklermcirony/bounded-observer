"""Finite clock, moving centres and width checks of Recoil.md.
Exact inequalities use rational arithmetic. Small free rings use floats.
"""
from fractions import Fraction as Q
from math import isqrt, pi, sqrt, sin
from cmath import exp
from BalanceSheet import combine, shift, moments, bernstein, x

if not __debug__:
    raise SystemExit("Enable assertions.")


def fft(a, sign):
    if len(a) == 1:
        return a
    v, w = fft(a[::2],sign), fft(a[1::2],sign)
    u = [exp(sign*1j*pi*j/len(w))*b for j,b in enumerate(w)]
    return [a+b for a,b in zip(v,u)] + [a-b for a,b in zip(v,u)]


def ring(n):
    size = 16*n*n
    f = [max(0,n-min(j,size-j))/sqrt(n*(2*n*n+1)/3) for j in range(size)]
    assert abs(sum(a*a for a in f)-1)<1e-12
    assert abs(sum((a-f[j-1])**2 for j,a in enumerate(f))-6/(2*n*n+1))<1e-12
    spectrum = fft(f,-1)
    for direction in (1,-1):
        # t=3 is the peak of the intended pulse. Ignore the common phase.
        t = 3
        packet = fft([v*exp(-1j*t*n*n*direction*sin(2*pi*k/size))/size
                      for k,v in enumerate(spectrum)],1)
        assert abs(sum(abs(a)**2 for a in packet)-1)<1e-11
        def pulse(q):
            y = abs(q-3)
            if y >= 2:
                return 0.
            return ((2-y)**3-4*max(0,1-y)**3)/6
        s = [pulse(j/n**2) for j in range(size)]
        err = sqrt(sum(abs(v*(a-2/3))**2 for a,v in zip(s,packet)))
        deriv = sqrt(sum(abs(n*n*((s[(j+1)%size]-a)*packet[(j+1)%size]
                                   +(a-s[j-1])*packet[j-1])/2)**2
                         for j,a in enumerate(s)))
        if direction == 1:
            assert err < 60/n and deriv < 130/n and err<0.15
        else:
            assert err > 0.60
        print("n %2d  direction %+d  switch RMS %.6f  rate RMS %.6f"
              %(n,direction,err,deriv))


def bound():
    n = 10**54
    h = Q(1,n)
    eps, L = h*h, 6
    # Unit radial baseline of density at most 1e8, e.g. Mass.md with
    # uniform ballast. Estimate below uses the smaller signed amplitude q0.
    qlo, qhi = Q(883,10000), Q(884,10000)
    assert qlo**2 < Q(1,128) < qhi**2
    assert 21*qhi*400 < 800
    assert (32*qhi*20**5+800*20**3)/800 < 10**8
    A, mean, C = 802, 801, 10**12
    assert 100*10**8 < C
    for j in range(5):
        assert Q(2,3)*120**(j+1)*(Q(1,j+1)+Q(1,5-j)) < C
    a = Q(22,7)/8
    b = Q(11,7)*(h+L*(2*h+a*eps/2))
    assert b<30*h and 4*(b+eps)+4*h < 130*h
    J = {}
    for k in range(-1,5):
        z = Q(120**(6+k),2880)*(Q(1,6+k)+Q(1,6-k))
        J[k] = isqrt(z.numerator//z.denominator)+1
    B = max(J[k]+4*L*J[1]*J[k-1] for k in (0,2,4))
    U = A*A*C
    H = 10000*(1+U+B)
    e = L*H*h
    w = L*H*(2*e+h)
    rad = 4*L*B*e
    c = Q(986,1000)*Q(998,1000)-2*e
    assert c > Q("0.98") and 2*Q("1.414")*c > Q("2.78")
    assert e < Q(4,10**32) and 39*10**60 * e**2 < Q(1,16)
    assert 2*Q("1.414")*(c*(1-Q("0.04")**2/2)-2*e) > Q("2.78")
    p,d = 25*n, Q(1733,1000)*L*H
    assert p*p >= Q(3*mean,4)*n*n and d*d >= 3*(L*H)**2
    kinetic = eps*(2*p*d+d*d)/1600 + eps**2*p*p*L*H/(2*800**2)
    print("Kinetic energy change bound %.6g"%float(kinetic))
    assert kinetic < Q(21,10**34)
    assert w < Q(1,10**5) and rad < Q(1,10**5)
    assert Q(923,30720)-2*w > Q("0.03")
    assert Q("0.00683")-w > Q("0.00682")
    print("J for 2p=-1 through 4",list(J.values()))
    print("B",B,"U",U,"H*",H)
    print("n",n,"clock levels per lab",16*n*n)
    print("vector %.6g  each rate integral %.6g  field energy %.6g"
          %tuple(map(float,(e,w,rad))))
    print("compactness ceiling %.6g   response floor %.8f"%(float(40*A*eps),float(c)))

    # Coefficient of ab in the force integrated over time, in hbar/(c T).
    Hpoly = combine([15,-15*x,6*x*x,-x**3])
    coefs = bernstein(Hpoly)
    m,_ = moments()
    kick = sum(j*k for j,k in zip(shift(Hpoly,x),m))
    assert min(coefs) > Q("7.4085") and max(coefs) < Q("7.4734")
    assert min(coefs) <= kick <= max(coefs)
    g = 3*qlo*mean/x**4
    assert g > 3394
    print("Parity impulse in hbar/(c T) %.10f   one-sign coefficient > 3394"
          %float(2*kick))
    for d, width in [(2*kick-2*w,36),(2*(g-kick-w),16000)]:
        r = Q(98,100)
        assert (r*d)**2 > 4*(1-r*r)*width**2
    print("RMS width > 36 for parity. With spectator fixed, > 16000 within signs.")


if __name__ == "__main__":
    bound()
    for n in (8,16,32):
        ring(n)
