"""Large-ring level derivative, phase ambiguity and homogeneous clock check.
The ring energy is an effective input. This does not solve a curved quantum field.
"""
import mpmath as mp
if not __debug__:raise RuntimeError('Enable assertions')
mp.mp.dps=48
pi=mp.pi
theta=+pi
b=mp.sinh(theta)
def phase(x,channel,extra):
    t=1j*x/(2*pi)
    d=pi+4*mp.im(mp.loggamma(1+t)-mp.loggamma(mp.mpf('.5')+t))
    d+=channel*2*mp.atan(pi/x)
    if extra:
        d+=2*pi-8*mp.atan(b/mp.sinh(x))
    return d
def pressure(x,n,channel,extra):
    # Choose L for specified gap. Re-solve the two momenta for every nearby L.
    p=mp.sinh(x/2)
    e=mp.cosh(x/2)
    v=p/e
    ph=lambda t:phase(t,channel,extra)
    L=(2*pi*n-ph(x))/p
    def energy(length):
        pp=mp.findroot(lambda z:length*z+ph(2*mp.asinh(z))-2*pi*n,p)
        return 2*mp.sqrt(1+pp*pp)
    assert abs(energy(L)-2*e)<mp.mpf("1e-43")
    h=mp.mpf("1e-11")*L
    D=2*e+L*(energy(L+h)-energy(L-h))/(2*h)
    B=D-2/e
    recovered=L*B/(4*v*v-2*B/e)
    assert abs(recovered-mp.diff(ph,x))<mp.mpf("1e-15")
    return L,D,recovered,L*B
def fmt(*args):
    print(*(format(float(z),'.10f') for z in args))
def test():
    for x in [pi/2,pi,pi*mp.sqrt(3)]:
        assert abs(phase(x,0,False)-pi-4*mp.quad(
            lambda q:mp.sin(x*q)/(q*(mp.exp(pi*q)+1)),[0,1,mp.inf]))<mp.mpf("1e-37")
        for extra in [False,True]:
            t=1/(1+(x/pi)**2)
            for n in (20,200,2000):
                a,z=[pressure(x,n,c,extra) for c in (0,1)]
                R=-pi*(z[2]-a[2])/2
                assert abs(R-t)<mp.mpf("1e-15")
                if x==theta:
                    naive=-pi*(z[3]-a[3])/(8*mp.tanh(x/2)**2)
                    print("phase",int(extra),"n",n,"large L estimate and finite inversion",end=" ")
                    fmt(naive,R)
    a,z=[pressure(theta,20,0,beta) for beta in (False,True)]
    assert abs(a[0]-z[0])<mp.mpf('1e-40')
    assert abs(z[2]-a[2]-4*mp.coth(pi))<mp.mpf('1e-15')
    print("L, E, phase slope, integrated negative trace, initial acceleration")
    for row in (a,z):
        fmt(row[0],2*mp.cosh(theta/2),row[2],row[1],row[1]/(2*row[0]))
    return [(float(row[0]),float(row[1])) for row in (a,z)]

def evolve(rows):
    from scipy.integrate import solve_ivp
    from scipy.special import loggamma,digamma
    from scipy.optimize import brentq
    from math import pi,exp,atan,sinh,cosh,asinh,sqrt,log
    from numpy import linspace
    scale=sinh(pi)
    for extra,(L0,D0) in enumerate(rows):
        def matter(L,A):
            m=A**.2
            def eq(p):
                x=2*asinh(p/m)
                t=1j*x/(2*pi)
                d=pi+4*(loggamma(1+t)-loggamma(.5+t)).imag
                d+=extra*(2*pi-8*atan(scale/sinh(x)))
                return p*L+d-40*pi
            p=brentq(eq,.001,8,xtol=1e-14)
            e=sqrt(m*m+p*p)
            x=2*asinh(p/m)
            t=1j*x/(2*pi)
            f=2/pi*(digamma(1+t)-digamma(.5+t)).real
            f+=extra*8*scale*cosh(x)/(sinh(x)**2+scale**2)
            E=2*e
            dL=-2*p*p/e/(L+2*f/e)
            D=E+L*dL
            # E=m f(mL) implies m E_m = D. Vary A at fixed L.
            dA=.2*D/A
            return E/(L*A),-dL/A,-dA/L,D
        def rhs(t,y):
            l,a,H,h,chi,w,integral=y
            rho,P,Q,D=matter(exp(l),exp(a))
            dh=-(3*h*h+(P+2*w*w)/2)/2
            dH=-(Q+2*w*w)/2-dh-H*H-h*h-H*h
            return [H,2*h,dH,dh,w,-(H+2*h)*w,D/2]
        h0=.02
        w0=h0
        H0=((matter(L0,1)[0]+2*w0*w0)/2-h0*h0)/(2*h0)
        initial=[log(L0),0,H0,h0,0,w0,0]
        f=rhs(0,initial)
        assert abs(2*(f[3]-f[5])-D0/(2*L0))<2e-14
        sol=solve_ivp(rhs,(0,.5),initial,t_eval=linspace(0,.5,51),
                      rtol=1e-12,atol=1e-14,method='DOP853')
        assert sol.success
        for l,a,H,h,chi,w,J in sol.y.T:
            L,A=exp(l),exp(a)
            rho,P,Q,D=matter(L,A)
            assert abs(h*h+2*H*h-(rho+2*w*w)/2)<1e-11
            assert abs(L*A*w-L0*w0)<1e-10
            assert abs(L*A*(2*h-2*w)-J)<1e-10
        print("phase",extra,"H0, proper time, area, phase clock, discrepancy, integral",end=" ")
        fmt(H0,sol.t[-1],A,chi,a-2*chi,J)
if __name__=="__main__":
    evolve(test())
    print("All pressure and clock checks passed.")
