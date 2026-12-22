"""Finite scalar perturbations. Standard library and exact rational arithmetic."""
from fractions import Fraction as F
from itertools import combinations, product

A = F('0.00080594')
C = F('0.00034124')
w = F('1e-7')
m = 10**11
Y = 10600
jc = 3*C*Y**3
hc2 = A + jc/3
omega_tol = F('1e-6')
energy_tol = F('1.6e-6')
mass_tol = F('3e-6')
det_tol = F('1.3e-6')
scale2 = hc2*Y**4/(m*m*jc*jc)      # square of d_star / k0^2


def k02(n):
    return w*n*(n+2)


def jets(n,v):
    # Local background consistent with Hdot = -v^2. Suppress the common
    # volume and coupling in the symplectic form. Use arbitrary potential jets.
    h,grad,curve = F(3),F(2,5),F(-7,9)
    hd = -v*v
    vd = -3*h*v-grad
    vdd = -3*hd*v-3*h*vd-curve*v
    ell = n*(n+2)
    k2 = F(ell,19**2)
    b = vd+v**3/h
    omega2 = k2+curve-6*v*v-4*v*vd/h-2*v**4/h**2

    def mode(q,p,r,dr):
        P = (vd*q-v*p)/k2
        Pd = -h*P+v*q
        qd = p+v*P
        pd = -3*h*p-(k2+curve-3*v*v)*q+vd*P
        assert qd == (1-v*v/k2)*p+v*vd*q/k2
        assert -pd-3*h*p == (k2+curve-3*v*v-vd*vd/k2)*q+v*vd*p/k2
        Q = q+v*P/h
        U = qd+(vd/h-v*hd/h**2)*P+v*Pd/h
        assert U == p+v*v*Q/h+vd*P/h
        assert k2*P == b*Q-v*U
        Ud = (pd+(2*v*vd/h-v*v*hd/h**2)*Q+v*v*U/h
              +(vdd/h-vd*hd/h**2)*P+vd*Pd/h)
        assert Ud == -3*h*U-omega2*Q
        tau = 3*dr/k2
        return (q+v*tau,p+vd*tau,P+r-h*tau,r,dr,q,p,Q,U)

    cols = [mode(*(F(i==j) for i in range(4))) for j in range(4)]
    for x,y in combinations(cols,2):
        def wedge(i,j):
            return x[i]*y[j]-x[j]*y[i]
        gravity = 3*(v*wedge(0,2)+wedge(4,2))
        phase = wedge(0,1)-3*v*wedge(0,2)
        rods = ell*wedge(3,4)
        assert gravity+phase+rods == wedge(5,6)+(ell-3)*wedge(3,4)
        assert wedge(5,6)==wedge(7,8)


def angle_check():
    # Quadratures projected parallel and perpendicular to P, including turns.
    for v,s in ((F(3),F(4)),(F(-3),F(4)),(F(0),F(5)),(F(5),F(0))):
        h,omega,k2,Om = F(4),F(15),F(13),F(17)
        j = v*v+s*s
        vd = -3*h*v-s*omega
        b = vd+v**3/h
        g = v*s/j
        d0 = v*v*Om+b*b/Om
        # Row components scale like Q and U, with common hbar/(2I) removed.
        P = (b/k2,-v/k2)
        D = 1+3*g*h/omega
        T = (h/j*(v+s*v*v/(omega*h))/D,-h*s/(j*omega)/D)
        for Q,U in ((F(1),F(0)),(F(0),F(1))):
            pr = P[0]*Q+P[1]*U
            q,p = Q-v*pr/h,U-v*v*Q/h-vd*pr/h
            W = h*(v*q-s*p/omega)/j
            assert T[0]*Q+T[1]*U==pr+W/D
        def dot(x,y):
            return x[0]*y[0]/Om+x[1]*y[1]*Om
        det = P[0]*T[1]-P[1]*T[0]
        assert dot(P,P)==d0/k2**2
        assert det==h/k2
        c,d = dot(P,T)/dot(P,P),det/dot(P,P)
        assert d==h*k2/d0
        assert c*c+d*d==dot(T,T)/dot(P,P)


def envelopes():
    delta = F('2.02e-7')
    assert (A+C*(1+F('3e-5'))*Y**3)<(m*delta)**2
    assert A<F('.029')**2
    assert 10*F('.029')+F(2,3)*m*delta < m*F('1.35e-7')
    drift = 8*F('1.35e-7')
    offset = F('2.36')*delta
    assert (1-drift)/(1+offset)>1-energy_tol
    assert 1/(1-drift)/(1-offset)<1+energy_tol
    z = F('6.1e-7')
    assert 3*delta+3*delta**2 < z
    Gtol = F('2e-11')
    assert F((30*Y)**2,m*m)+9*delta**2<Gtol
    assert Gtol+2*z+z*z<det_tol
    # Threshold at the preparation epoch.
    assert k02(10416)*Y**2*(1+Gtol)<jc*(1-energy_tol)*(1-det_tol)
    assert k02(10417)*Y**2*(1-Gtol)>jc*(1+energy_tol)*(1+det_tol)
    assert k02(94867)<=900<k02(94868)
    eps = F((30*Y)**2,m*m)+6*delta+6*delta**2
    assert 1-eps>(1-omega_tol)**2 and 1+eps<(1+omega_tol)**2
    assert (1-z)**2*(1-omega_tol)>1-mass_tol
    assert (1+z)**2/(1-omega_tol)<1+mass_tol
    assert (1+energy_tol)*(1+mass_tol)/(1-energy_tol)**2 < 1+F('1e-5')
    assert (1-energy_tol)*(1-mass_tol)/(1+energy_tol)**2 > 1-F('1e-5')
    # Bound both projections of the T row.
    e = F('3.1e-7')
    assert F(3,2)*delta/(1-3*delta**2)<e
    u = F('1e-5')
    assert (1+energy_tol)*(1+e)/((1-energy_tol)*(1-mass_tol))<1+u
    assert (1-energy_tol)*(1-e)/((1+energy_tol)*(1+mass_tol))>1-u
    assert 3*delta/(1-3*delta**2)+(1+omega_tol)/(1-3*delta**2)-1<F('3e-6')
    assert (1+F('3e-6'))**2 < (1+F('2e-5'))**2*(1-omega_tol)*(1-mass_tol)*(1-e)**2
    assert scale2*900**2*(1+u)**2 < F('.000017')**2
    assert (1+F('2e-5'))*F('.000017')+e<F('.000018')
    print("Instantaneous (q,pi) generator at y=10600, k0<=30")
    print("indefinite n=2..10416, positive n=10417..94867")
    print("Q generator positive throughout. Initial variance relative error < 1e-5.")


def transfer():
    err = F('.000080001')
    tiny = F('2e-10')
    assert (A+C)/(Y*Y*hc2)<tiny**2
    a,B,b = F('2.2e-9'),F('.601'),F('.299')
    # From the drift in T and the exact integrating factor on the P row.
    drift = F('1e-9')
    assert (A+C)/(Y*Y*hc2*(1-energy_tol))<F('1.61e-10')**2
    assert F('1.61e-10')/(1-10*F('.000026'))+2*drift<a
    assert (F('.6')+err)*(1+F('3.1e-7'))<B
    assert (F('.30')-F('.6')*tiny-err)*(1-F('3.1e-7'))>b
    c,d = F('.0000171'),F('.000017')
    assert (1+F('2e-5'))*d<c
    gl,gu = F('1.666666'),F('1.666667')
    assert gl < 1+F(2,3)/(1+F('3.1e-7'))
    assert gu > 1+F(2,3)/(1-F('3.1e-7'))
    assert a+B*c < F('.0000103')
    assert gl*b-a > F('.498')
    assert F('.0000103')/F('.498')<F('.000021')
    assert Y*(1+energy_tol)*F('.0000103')<F('.11')
    assert Y*(1-energy_tol)*F('.498')>5278
    # Bounds on 2 d sqrt(N_min), including either sign of a + B c.
    lower,upper = F('1.6666'),F('1.6667')
    assert (gl-a/b)**2-d*d > (lower+a/b+c)**2
    assert gu+a/b<upper
    lo = lower**2/(4*scale2*(1+F('1e-5'))**2)
    hi = upper**2/(4*scale2*(1-F('1e-5'))**2)
    assert 2*10**15<lo<hi<F('2.02e15')
    print("Ground contrast rms falls below 0.11 of initial. Growing comparison exceeds 5278 times initial.")
    print("Ground rms today / matched growing rms < 0.000021")
    print("Matching final variance at fixed initial density variance")
    print("n           k0 squared (exact)    lower N_min      upper N_min")
    for n in (2,3161,10416,10417,94867):
        k = k02(n)
        # Format outward with four significant digits using only integers.
        l,h = lo/k**2,hi/k**2
        shift = len(str(l//1))-4
        scale = 10**shift
        print(f"{n:5d}     {str(k):>20s}     {l//scale}e{shift:<2d}         {-((-h)//scale)}e{shift:<2d}".rstrip())
    # A pure sheared Gaussian at fixed density has the requisite determinant.
    for u,v,n in product((F(2),F(-2)),(F(1,9),F(2)),(F(0),F(3,8),F(7))):
        slope = n if u>0 else -n
        assert 1+n*n-slope*slope==1
        var = u*u+2*u*v*slope+v*v*(1+n*n)
        assert var==v*v+(abs(u)+n*v)**2


if __name__=="__main__":
    for n,v in product((2,3161,10416,10417,94867),(F(0),F(2,3),F(-1,5))):
        jets(n,v)
    angle_check()
    print("15 constrained symplectic and evolution checks plus 4 quadrature checks passed.")
    envelopes()
    transfer()
