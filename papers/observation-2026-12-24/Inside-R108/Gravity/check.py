"""R108. Two stress-carrying Maxwell pulses in a stiff expanding geometry.
Python 3 + NumPy. Coordinates in the numerical evolution use T0=1.
"""
from fractions import Fraction
from math import comb, sqrt, exp, expm1, log1p, cosh, tanh
import numpy as np

KAPPA = 4/3                       # 6 pi G = 1
eye = np.eye(2)
J = np.array([[0., -1.], [1., 0.]])
# (1-z^2)^4(1-11z^2), coefficients in z^2
coef = [(-1)**i * (comb(4, i) + (11*comb(4, i-1) if i else 0))
        for i in range(6)]
area = sum(Fraction(2*a, 2*i+1) for i,a in enumerate(coef))
c2 = sum(Fraction(2*a*b, 2*i+2*j+1)
         for i,a in enumerate(coef) for j,b in enumerate(coef))
assert area == 0
anti = [sum(a*b for i,a in enumerate(coef) for j,b in enumerate(coef)
            if i+j == k) / (2*k+1) for k in range(11)]


def F(z):
    if abs(z.real) >= 1:
        return 0.
    return (1-z*z)**4*(1-11*z*z)


def CDF(z):
    if z.real <= -1:
        return 0.
    if z.real >= 1:
        return 1.
    s = 0.
    for coeff in reversed(anti):
        s = s*z*z + coeff
    return .5+z*s/float(c2)


def packet(T,x,L,w,eps):
    u, v = (T-1-x)/w, (T-1+x-2*L)/w
    f = sqrt(eps/(KAPPA*w*float(c2)))*F(u)
    g = sqrt(eps/(KAPPA*w*float(c2)))*F(v)
    lam = eps*(CDF(u)+CDF(v))
    return f,g,lam,KAPPA*(f*f+g*g),KAPPA*(g*g-f*f)


def wave_matrices(b,p):
    # Columns give the two species, rows the two transverse components.
    left, right = p*eye, eye
    U = np.linalg.solve(eye-b*J,left+right)
    return left, U-left, U-right, right


def interface():
    for b in (-1,1,.4,-3.,0.):
        for p in (-1,1):
            P,Q,C,D = wave_matrices(b,p)
            assert np.allclose(P+Q,C+D)
            assert np.allclose((-C+D),-p*(-P+Q))
            assert np.allclose((-C+D)-(-P+Q)+2*b*J@(P+Q),0)
            for mat in (Q,C):
                assert np.allclose(mat.T@mat,eye)
                assert abs(np.linalg.det(mat)-1)<1e-12
            if abs(b)==1:
                assert np.allclose(Q,b*J if p==1 else eye)
            if p==-1:
                assert np.allclose(C,-eye)
    # One-sided coefficients of the *linear interface* only.
    refl = np.linalg.solve(eye-J,J)
    trans = np.linalg.solve(eye-J,eye)
    assert np.allclose(refl.T@refl,.5*eye)
    assert np.allclose(trans.T@trans,.5*eye)
    rng=np.random.default_rng(108)
    for sign in (-1,1):
        b=sign*(sqrt(2)-1)
        refl=np.linalg.solve(eye-b*J,b*J)
        assert np.allclose(refl.T@refl,eye*(1-1/sqrt(2))/2)
        for p in (-1,1):
            P,Q,C,D=wave_matrices(b,p)
            assert np.allclose(P+Q,C+D)
            assert np.allclose((-C+D)-(-P+Q)+2*b*J@(P+Q),0.)
            true=sign if p==1 else 0.
            assert np.allclose(-C+D,-p*(-P+Q))
            assert np.allclose(2*Q[0]*Q[1], [true,-true])
            for amp in (-2.,1.3):
                v=amp*Q[:,0]
                angles=rng.uniform(0.,2*np.pi,256)
                E=v[:,None]+.1*abs(amp)*np.array([np.cos(angles),np.sin(angles)])
                reading=2*E[0]*E[1]/np.sum(E**2,axis=0)
                assert np.max(abs(reading-true))<.4
    print("2048 normalized polarization tests at 10% vector error passed")
    print("Both normal derivatives, both species, tangential matching, Hall jump and flux passed")


def metric_and_connection(T,x,L,w,eps):
    f,g,lam,lt,lx = packet(T,x,L,w,eps)
    A = np.exp(2*lam)
    metric = np.diag([-T*A,T*A,T,T])
    dg = np.zeros((4,4,4),dtype=metric.dtype)
    dg[0] = np.diag([-A*(1+2*T*lt),A*(1+2*T*lt),1.,1.])
    dg[1] = np.diag([-2*T*A*lx,2*T*A*lx,0.,0.])
    gam = .5*np.einsum("am,bcm->abc", np.linalg.inv(metric),
                        dg+dg.swapaxes(0,1)-dg.transpose(1,2,0))
    return metric,gam


def tensor_residual(T,x,L,w,eps,b,p):
    metric,gam = metric_and_connection(T,x,L,w,eps)
    # Complex-step differentiation of Christoffel symbols. At the sheet
    # we use the smooth metric, and separately check the Maxwell jumps.
    dh = 1.e-19
    dgam = np.zeros((4,4,4,4))
    dgam[0] = metric_and_connection(T+1j*dh,x,L,w,eps)[1].imag/dh
    dgam[1] = metric_and_connection(T,x+1j*dh,L,w,eps)[1].imag/dh
    ric = (np.einsum("aabc->bc",dgam) - np.einsum("caba->bc",dgam)
           + np.einsum("aad,dbc->bc",gam,gam)
           - np.einsum("acd,dba->bc",gam,gam))
    f,g,_,_,_ = packet(T,x,L,w,eps)
    inv = np.linalg.inv(metric)
    P,Q,C,D = wave_matrices(b,p)
    R,S = (P,Q) if x<=L else (C,D)
    stress = np.zeros((4,4))
    for col in range(2):
        form = np.zeros((4,4))
        form[0,2:] = (f*R[:,col]+g*S[:,col])/sqrt(2)
        form[1,2:] = (-f*R[:,col]+g*S[:,col])/sqrt(2)
        form -= form.T.copy()
        t = form@inv@form.T
        stress += t - .25*metric*np.trace(inv@t)
    # Maxwell is traceless. The scalar trace-reversed source is dphi dphi.
    stress[0,0] += 3/(2*KAPPA*T*T)
    return np.max(np.abs(ric-KAPPA*stress))


def field_checks(L,w,eps):
    worst = 0.
    for b in (-1,1,-(sqrt(2)-1),sqrt(2)-1):
        for p in (-1,1):
            for a in (-.8,-.21,0.,.27,.7):
                for d in (-.73,-.11,0.,.17,.63):
                    T,x = 1+L+w*a, L+w*d
                    worst = max(worst,tensor_residual(T,x,L,w,eps,b,p))
    assert worst < 1.e-9, worst
    print("200 full Ricci / trace-reversed stress comparisons, residual < 1e-9")
    nodes,weights = np.polynomial.legendre.leggauss(80)
    # Left packet at launch and after a return. Unit transverse area.
    for T,centre in [(1.,0.),(1+2*L,0.)]:
        energy = 0.
        for u,wt in zip(nodes,weights):
            f,g,lam,_,_ = packet(T,centre+w*u,L,w,eps)
            energy += wt*w*(f*f+g*g)*exp(-lam)/sqrt(T)
        predicted = -expm1(-eps)/KAPPA
        if T>1:
            predicted *= exp(-eps)/sqrt(T)
        assert abs(energy/predicted-1)<1e-11
    print("Both separated-packet energies agree with the geometric redshift law")


def track(L,w,eps,n):
    # Independent variable y=T-1+x. We stop at return centre y=2L.
    def rhs(y,state):
        x,chi,tau = state
        T=1+y-x
        f,g,lam,lt,lx = packet(T,x,L,w,eps)
        vel=tanh(chi)
        rate=-lx-(1/(2*T)+lt)*vel
        return np.array([vel, rate, sqrt(T)*exp(lam)/cosh(chi)])/(1+vel)

    state=np.zeros(3)
    for start,stop in [(0.,2*w),(2*w,2*L-w),(2*L-w,2*L)]:
        dy=(stop-start)/n
        for i in range(n):
            y=start+i*dy
            a=rhs(y,state)
            b=rhs(y+dy/2,state+dy*a/2)
            c=rhs(y+dy/2,state+dy*b/2)
            d=rhs(y+dy,state+dy*c)
            state += dy*(a+2*b+2*c+d)/6
            assert abs(state[1])<4*eps
    x,chi,tau = state
    T=1+2*L-x
    expected=2/3*expm1(1.5*log1p(2*L))
    actual=tau/expected
    delta=4*eps
    assert 1/cosh(delta)/(1+delta)**1.5 <= actual <= exp(2*eps)/(1-delta)**1.5
    amp=exp(chi-eps)/T
    return x,chi,actual,amp


def experiment(L,w,eps):
    assert 0<w<L/4 and 0<eps<1/16
    print(f"T0=1, L={L:g}, w={w:g}, epsilon={eps:g}")
    field_checks(L,w,eps)
    a,b=track(L,w,eps,300),track(L,w,eps,600)
    assert np.max(np.abs(np.subtract(a,b)))<2e-10
    print("Geodesic x, rapidity, proper duration / unloaded, received / sent modulus")
    print(" ".join(f"{v:.12g}" for v in b))


def scaled():
    # Choose a stiff background with R^3=1+2 tau/A in the absence of the beams.
    A=1.e60
    T0=.75*A
    L,w=1.e43,1.e41
    area=w*w
    nominal=1.e-30
    eps=KAPPA*T0*nominal/area
    peak=8*(T0+3*L)*eps/(3*w*float(c2))
    assert eps < 1.01e-52 and peak<1.e-31
    # Use monotone, outward-rounded guards rather than adding epsilon to 1.
    delta=4*eps
    timing=1.e-4
    assert delta<1e-10 and eps<1e-10
    left=(1-1e-10)*(1-timing)*(1-2e-10)
    right=(1+1e-10)*(1+timing)*(1+1e-10)
    assert 2*L*max(1-left,right-1)<.1*w
    assert F(.1)>.85
    print(f"Large-scale epsilon={eps:.6g}; peak radiation / scalar <= {peak:.6g} (rounded)")
    print("Return timing guard and central-lobe sign test passed")


if __name__=="__main__":
    print("Profile integral zero. Squared integral =", c2)
    interface()
    experiment(.25,.04,.001)
    experiment(.01,.0001,1e-8)
    scaled()
    print("PASS")
