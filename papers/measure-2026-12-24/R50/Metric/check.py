"""Bianchi I transfer. Exact constants first, then numerical checks on the ODEs."""
from fractions import Fraction as F
from math import exp, log, pi, sqrt, sin, cos, fsum, factorial


def exp_upper(x):
    assert 0 <= x < 1
    return 1+x+x*x/(2*(1-x/3))


def certificate():
    c, g = F('0.7937'), F('0.794')
    assert c**3 < F(1, 2) < g**3
    a = F('.2311')
    assert sum((3*a)**j/factorial(j) for j in range(7)) > 2
    # eta = bound on the integrated shear, with c below the final e^-alpha.
    q = 4*((1-c*c)/2-F(1, 6))
    assert q < F('.074')
    eta = F('.0371')
    assert F(1, 30)+q/20 < eta
    B = F('.15')+eta
    assert F('.055')+g*g/45 < F('.07')
    e = exp_upper(B)
    assert F('1.234')**2*F('.955') > e*e
    assert F('.8')**2*F('1.07')*e*e < 1
    eps = F('.234')
    d = F('.15')+eps*F(22, 7)+a+eta/2
    assert d < F('1.1351')
    coslow = 1-d**2/2+d**4/24-d**6/720
    ratio = (1-eta)*coslow
    assert ratio > F('.4')
    assert F('1.26')**3 > 2 and F('1.26')**4/40 < F('.4')**2
    print('Rational check. Integrated shear < 0.0371, angle error < 1.1351, reversed ratio > 0.4')
    # Charge positivity while collecting messages and the future light cone.
    assert sum(F(1, factorial(j)) for j in range(6)) > F(1)/F('.37')
    assert 1/exp_upper(F('.25')) > F('.77')
    assert 2+F('1.22')/4+F('.05') < F('1.54')**2
    reach = F(1)/F('.28')*F('.77')*F('.79')*F('.63')/F('1.54')
    assert reach**2 > F(3, 4)
    # e < 2.72, by bounding the tail of the exponential.
    assert sum(F(1, factorial(j)) for j in range(7))+F(8, 7*factorial(7)) < F('2.72')
    assert (F('1.26')*F('2.72'))**4*F('.002')/2 < F('.4')**2
    print('Light reach after one further log scale unit > sqrt(3)/2')
    # Tiny-amplitude case and comparison of both geometries to the same reference.
    single = F(4*32, 9*10**12)
    matched = 3*single
    assert single < F('1.423e-11')
    assert g*g/F('2.25') < F('.281')
    def error(D, drift):
        phase = F(22, 7)*(drift+F('.141')*D)
        return F('1.26')**2*(exp_upper(drift/2)-1+exp_upper(drift)*(phase+drift/2))
    drift = F('.074')*single
    assert drift < F('1.06e-12')
    assert error(single, drift) < F('1.8e-11')
    assert error(matched, F(0)) < F('3.1e-11')
    assert error(single, drift)+error(matched, F(0)) < F('4.7e-11')
    d = F(22, 7)/4+a+drift/2
    assert (1-d*d/2+d**4/24-d**6/720)*(1-drift) > F('.52')
    print('Classical two-field vs six-field final charge discrepancy < 4.7e-11 times launch value')


def frequency():
    a = 2**(-1/3)
    n = 8192
    dx = (1-a)/n
    weights = (1 if i == 0 or i == n else 2 if i % 2 == 0 else 4 for i in range(n+1))
    return pi/(dx/3*fsum(weight/(1+(a+i*dx)**3) for i, weight in enumerate(weights)))


def run(w, steps, x, beta, shear, energies, phases):
    # Time is log mean scale. Evolve the independent trace evolution equation
    # for h, using the Hamiltonian constraint only to set the initial value.
    a = .5+2*x*x
    end = log(2)/3
    dt = end/steps
    axes = range(3)
    S0 = sum(v*v for v in shear)/6
    D0 = sum(energies)+S0
    h0 = sqrt(3+a+D0)
    A0 = [sqrt(288*e)*sin(t)/(w*exp(-b)) for e,t,b in zip(energies, phases, beta)]
    B0 = [sqrt(288*e)*cos(t) for e,t in zip(energies, phases)]
    y = (h0, *beta, *shear, *A0, *B0)
    def state(alpha, y):
        h,b,s,A,B = y[0],y[1:4],y[4:7],y[7:10],y[10:]
        z = exp(-3*alpha)
        fr = [(w*exp(-alpha-v))**2 for v in b]
        g = [fr[i]*A[i]**2/288 for i in axes]
        G, T, S = sum(g), sum(v*v for v in B)/288, sum(v*v for v in s)/6
        err = abs(h*h-(1+2*z+a*z*z+T+G+S))
        derivative = (-(3*z+3*a*z*z+3*T+G+3*S)/h,
                      *(v/h for v in s),
                      *(-3*s[i]+(6*g[i]-2*G)/h for i in axes),
                      *(v/h for v in B),
                      *(-3*B[i]-fr[i]*A[i]/h for i in axes))
        return derivative, err, T+G+S
    def inc(y, k, d):
        return tuple(v+d*m for v,m in zip(y,k))
    worst = 0.
    for j in range(steps+1):
        t = dt*j
        k, err, D = state(t,y)
        worst = max(worst, err)
        assert D0*exp(-6*t)-1e-10 <= D <= D0*exp(-2*t)+1e-10
        assert abs(sum(y[1:4]))+abs(sum(y[4:7])) < 1e-12
        if j == steps:
            break
        l = state(t+dt/2,inc(y,k,dt/2))[0]
        m = state(t+dt/2,inc(y,l,dt/2))[0]
        n = state(t+dt,inc(y,m,dt))[0]
        y = inc(y,[u+2*v+2*w0+t0 for u,v,w0,t0 in zip(k,l,m,n)],dt/6)
    return 2*y[10]/B0[0], y[1]-beta[0], worst


def diagnostics():
    zero = (0.,0.,0.)
    w = frequency()
    single = 4*w/(9*10**12)
    cases = [
        ('matched six', .5, zero, zero, (single,)*3, zero),
        ('single pair', .5, zero, zero, (single,0.,0.), zero),
        ('large shear', .4, (-.15,.075,.075), (.2,-.1,-.1), (.04,0.,0.), (.15,0.,0.)),
        ('unequal axes', .6, (.15,-.15,0.), (-.2,.1,.1), (.01,.025,.005), (-.15,1.,-1.)),
        ('long axis', .5, (log(4), -log(2), -log(2)), zero, (single,0.,0.), zero)]
    print('Classical numerical diagnostic. w=%.10f' % w)
    print('Case              ratio final/initial     beta_1 shift       max constraint residual')
    ratios = []
    for label,*args in cases:
        small, large = (run(w, n, *args) for n in (256, 512))
        ratio, beta1, residual = large
        assert residual < 1e-10 and abs(ratio-small[0]) < 1e-8
        assert ratio > .52 if label == 'long axis' else ratio < -.40
        ratios.append(ratio)
        print('%-16s %19.12f %18.9g %19.4g' % (label, ratio, beta1, residual))
    assert abs(ratios[1]-ratios[0]) < 4.7e-11


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    certificate()
    diagnostics()
