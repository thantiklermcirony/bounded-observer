"""Local PDE audit for a material trigger. Synthetic examples, no external data."""
from fractions import Fraction as Q
from math import comb, exp, expm1, factorial, sqrt
import numpy as np


def ramp(t, width=1.):
    if t <= 0:
        return 1., 0., 0.
    if t >= 1:
        return 0., 0., 0.
    return (1-t**3*(10+t*(-15+6*t)), -30*t*t*(1-t)**2/width,
            -60*t*(1-t)*(1-2*t)/width**2)


def metric(t, width, depth=2.):
    # Full angular matrix. First harmonic, lambda=1. Only theta block varies.
    f, df, ddf = ramp(t, width)
    W, dW, ddW = -depth*np.array([f, df, ddf])
    c = sqrt(3*(3+W)/4-.5)
    dc = 3*dW/(8*c)
    ddc = (3*ddW/8-dc**2)/c
    j = np.array([[1., -1.], [-1., 1.]])/4
    d = np.diag([1., -1.])
    K = np.eye(4)/2
    K[:2,:2] = np.eye(2)*1.5 + d*c + j*W
    return K, np.pad(d*dc+j*dW, (0,2)), np.pad(d*ddc+j*ddW, (0,2))


charges = [np.array([1.,1.,-1.,-1.]),np.array([1.,-1.,-1.,1.])]


def symbol(t, width, depth, P, s, fixed):
    K, k1, k2 = metric(t, width, depth)
    G = np.linalg.inv(K)
    v = K@P
    B = -G@k1@P
    x, y, a = P@k1@P/2, P@k2@P/2, B@K@B
    A = G/2 if fixed else 0*G
    chi = s/2 if fixed else 0.
    T = s-x+v@A@v
    U = s-chi
    D = s+x+y-a-4*chi/3
    return T, U, D, G, A, B+A@v, x, y, a


def local_L(h, pi, eta, c, n, t, width, depth, P, s, fixed):
    # Direct evaluation on a plane-wave jet with time gradient -c.
    DZ = np.eye(3) + h*np.outer(n, pi)
    Zt = -c*h*pi
    B = DZ.T@DZ - np.outer(Zt, Zt)
    du = -.5*np.log(np.linalg.det(B))
    G = np.linalg.inv(metric(t+du/width, width, depth)[0])
    DX = h*np.outer(n, eta)
    Xt = metric(t, width, depth)[0]@P-c*h*eta
    L = -s*np.trace(B)/2 - np.trace(G@(DX.T@DX-np.outer(Xt, Xt)))/2
    if fixed:
        mixed = DZ.T@DX - np.outer(Zt, Xt)
        L += np.trace(G@mixed.T@np.linalg.solve(B, mixed))/4
        mean = np.trace(B)/3
        L += s*np.sum((B-mean*np.eye(3))**2)/(8*mean)
    return L


def jet_checks():
    rng = np.random.default_rng(121104)
    for i in range(250):
        pi, eta = rng.normal(size=3), rng.normal(size=4)
        n = rng.normal(size=3)
        n /= np.linalg.norm(n)
        c = rng.uniform(-2, 2)
        args = (rng.uniform(.12,.88), rng.uniform(.4,2), rng.uniform(.1,2),
                rng.normal(size=4), rng.uniform(1,10), bool(i%2))
        T, U, D, G, A, B = symbol(*args)[:6]
        l = pi@n
        result = (T*c*c-U)*(pi@pi)+(U-D)*l*l
        result += eta@((c*c-1)*G+A)@eta + 2*c*l*(B@eta)
        def L(h):
            return local_L(h, pi, eta, c, n, *args)
        h = .00025
        test = (-L(2*h)+16*L(h)-30*L(0)+16*L(-h)-L(-2*h))/(12*h*h)
        assert abs(test-result) < 4e-6*(1+abs(result))
    print('250 plane-wave Hessians checked directly, half with the elastic completion.')


def stress_checks():
    # Independent variations of the lapse and of one of the three scale factors.
    width = .63
    s, depth = 2., 1.7
    for t in np.linspace(.05,.95,31):
        for P in charges:
            K, k1, _ = metric(t,width,depth)
            v = K@P
            rho = (P@v+3*s)/2
            pressure = (P@v-s-P@k1@P)/2
            def action(lapse,axis):
                G = np.linalg.inv(metric(t+np.log(axis)/width,width,depth)[0])
                B = np.diag([axis**-2,1.,1.])
                mean = np.trace(B)/3
                L = v@G@v/(2*lapse**2)-s*np.trace(B)/2
                L += s*np.sum((B-mean*np.eye(3))**2)/(8*mean)
                return lapse*axis*L
            h = 1.e-5
            assert abs((action(1+h,1)-action(1-h,1))/(2*h)+rho)<1.e-7
            assert abs((action(1,1+h)-action(1,1-h))/(2*h)-pressure)<1.e-7
    print('62 lapse and scale variations recover density and switch pressure.')


def cone_checks():
    for t in np.arange(1,100)/100:
        f, df, _ = ramp(t)
        for charge in charges:
            T, _, D, G, _, B, x, y, a = symbol(t,1.,2.,charge,1.,False)
            if charge[1] > 0:
                assert abs(a-27*df**2/(14-12*f)) < 1e-10
                assert abs(T-1)+abs(D-1+a) < 1e-12
            else:
                assert abs(T-(1+df)) < 1e-12
            assert a > 0 and abs(B@np.linalg.solve(G,B)-a)<1e-10
    print('198 direct charge tests, including the exact free-sector root split.')
    for width in [1.,.1,.01]:
        for depth in [.25,1.,2.]:
            for t in np.linspace(0,1,101):
                for charge in charges:
                    S = 925/width**2
                    T, U, D, G, A, B, x, y, a = symbol(t,width,depth,charge,S,True)
                    assert T>0 and U>0 and D>0 and T>U
                    assert np.linalg.eigvalsh(G-A)[0]>0
                    margin = T-D-B@np.linalg.solve(A,B)
                    assert margin>0 and abs(margin-(2*S/3+2*x-y-a))<1e-6
                    # Independent propagation check using the companion system.
                    m = np.eye(5)
                    m[0,0], m[1:,1:] = T, G
                    k = np.eye(5)
                    k[0,0], k[1:,1:] = D, G-A
                    b = np.zeros((5,5))
                    b[0,1:] = b[1:,0] = B
                    C = np.block([[np.zeros((5,5)),np.eye(5)],
                            [np.linalg.solve(m,k),-np.linalg.solve(m,b)]])
                    z = np.linalg.eigvals(C)
                    assert max(abs(z.imag))<1e-9 and max(abs(z))<1
    print('1818 completed symbols, real speeds strictly inside the metric cone.')


def budget():
    print('End u=2, first harmonic, lambda=1000, epsilon=1. S_b=%.6f'%exp(8/3))
    print('width    general floor S_b     free-channel floor     direct minus T/s at midpoint')
    for width in [2.,.1,.01,.001]:
        # The sharp integrated general bound uses S(u) proportional to exp(4u/3).
        Qb = 2*expm1(2*width/3)+expm1(-4*width/3)
        L = sqrt(27)/6*(sqrt(14)-sqrt(2))
        A = 2.e6/Qb
        B = 1.e6*(L/(-1.5*expm1(-2*width/3)))**2
        mid = exp((2-width/2)*4/3)
        lag = 1+1.e6*ramp(.5,width)[1]/mid
        assert lag<0 and min(A,B)>exp(8/3)
        print('%6.3f  %20.6e  %20.6e  %20.6e'%(width,A,B,lag))


def follower():
    # Conservative rational enclosure valid on kappa in [.4,.8].
    # The comparison uses lambda=1 units, hence eps/lambda^2 is dimensionless here.
    f2,eps=Q(1,10**6),Q(10**8)
    amax=Q(1,2)+3*Q(4,5)*f2
    dmin=Q(1,2)-Q(9,2)*Q(4,5)*f2
    assert dmin>Q('.499') and amax/dmin-1 < Q('.000013')
    # a-d divided by sqrt(a)+sqrt(d) is at most a-d.
    E0 = 3*Q(4,5)*f2/4*(6+Q(9)/eps)+3*(amax-dmin)**2
    g=Q(5,3)
    extra=Q(40)**2/(36*Q(2,5)*g**2*f2*eps**2)
    assert E0+extra < Q('.499')/3 * Q('.00497')**2
    assert Q(3,2)*Q('.000013')+Q('.00497') < Q('.005')
    print('Follower estimate: E0 <= %.10g, force contribution <= %.10g, |y-u| < .005.'%
          (float(E0),float(extra)))


def discriminator():
    # Exact enclosures before the numerical Fourier comparison.
    width,lam=Q(1,10**6),10**11
    a=2-width
    t=2*a/3
    ex=sum(t**j/factorial(j) for j in range(18))
    upper=ex+2*t**18/factorial(18)
    assert upper<4
    S=925*lam**2/width**2
    assert (4+Q('.515')**2)*lam**2*upper**2/(3*S)<Q(1,10**12)
    q0,q1=Q('.485'),Q('.515')
    lz,hz=1/(1+q1*q1),1/(1+q0*q0)
    assert (11/Q(7)/Q('.015')+1)**2 < 119**2*lz
    for k,l,h in [(Q('.8'),7250,7270),(Q('.4'),10260,10280)]:
        C2=2/(3*k)
        d2=C2*(lam*width*Q(3,2))**2/2775
        assert d2*(ex-1)**2>l*l*(1+Q(1,10**12))
        assert d2*(upper-1)**2<h*h
        assert C2*(lam*width**2)**2/2775<Q('.0025')**2
        radius=(q1*h-q0*l)/2
        center=(q1*h+q0*l)/2
        eta=((120+radius)/(center-4380))**2
        if k>Q('.5'):
            assert center<4380 and hz*eta+Q('.005')<Q('.09')
        else:
            assert center>4380 and lz*(1-eta)-Q('.005')>Q('.66')
        if k>Q('.5'):
            print('kappa %.1f: wrong-side bound %.7f, P11 upper bound %.7f (rounded)'%
                  (k,eta,hz*eta+Q('.005')))
        else:
            print('kappa %.1f: wrong-side bound %.7f, P11 lower bound %.7f (rounded)'%
                  (k,eta,lz*(1-eta)-Q('.005')))
    def CDF(p):
        return sum(comb(50,j)*p**j*(1-p)**(50-j) for j in range(17))
    err1=1-CDF(Q('.09'))
    err2=CDF(Q('.66'))
    assert max(err1,err2)<Q(1,10**6)
    print('Exact binomial tails for 17 flags of 50: %.9g %.9g'%(float(err1),float(err2)))


def packet(k,n):
    # Direct synthesis in the uncut comparison. Common q-independent phase removed.
    q=8*(np.arange(n)/n-.5)
    r=(np.arange(n)-n//2)*2*np.pi/8
    mask=abs(q-.5)<.015
    p=q[mask]
    f=np.cos(np.pi*(p-.5)/.03)
    g=-1j/(p-1j)*f/np.linalg.norm(f)
    t,w=np.polynomial.legendre.leggauss(32)
    u=t+1
    base=4+2775.*1e12*np.exp((u[:,None]-1.999999)*4/3)
    phases=np.sqrt(2/(3*k))*1e11*(w@(p*p/(np.sqrt(base+p*p)+np.sqrt(base))))
    data=np.zeros(n,complex)
    data[mask]=g*np.exp(-1j*phases)
    out=np.fft.fftshift(np.fft.ifft(np.fft.ifftshift(data),norm='ortho'))
    assert abs(np.linalg.norm(out)-np.linalg.norm(g))<1e-11
    return np.sum(abs(.5*(1+np.tanh(r-4380))*out)**2)


def fourier_test():
    for k in (.8,.4):
        vals=[packet(k,n) for n in (65536,131072)]
        assert abs(vals[0]-vals[1])<1e-6
        assert vals[1]<.085 if k>.5 else vals[1]>.665
        print('Uncut comparison at kappa %.1f, P11 %.7f. Switched result covered by the bound.'%
              (k,vals[1]))


if __name__=='__main__':
    jet_checks()
    stress_checks()
    cone_checks()
    budget()
    discriminator()
    fourier_test()
    follower()
