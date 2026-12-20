"""Independent continuum radial-mode benchmark. Standard library only.

Units G=c=g=K=1. Barotropic e=n+n^2, p=n^2, adiabatic index 2.
Source: Kokkotas & Ruoff, https://arxiv.org/pdf/gr-qc/0011093#page=2
eqs. (13)-(17). The background is an independent continuum TOV solve.
No nonlinear moving-shell states, mode matrices or input data are used.
"""
from math import pi, sqrt


def tov(r, n, m):
    """Areal radius. Integrate density n directly, regular at p=0."""
    a = (m + 4*pi*r**3*n*n) / (r*(r-2*m))
    return -(0.5+n)*a, 4*pi*r*r*n*(1+n)


def advance(r, n, m, d):
    """One RK4 step. Near the origin start with the even central expansion."""
    if r == 0:
        m3 = 4*pi*n*(1+n)/3
        n2 = -(0.5+n)*(m3+4*pi*n*n)/2
        m5 = 4*pi*(1+2*n)*n2/5
        n4 = -((0.5+n)*(m5+8*pi*n*n2+2*m3*(m3+4*pi*n*n))
               + n2*(m3+4*pi*n*n))/4
        return n+d*d*(n2+d*d*n4), d**3*(m3+d*d*m5)
    k1, u1 = tov(r,n,m)
    k2, u2 = tov(r+d/2,n+k1*d/2,m+u1*d/2)
    k3, u3 = tov(r+d/2,n+k2*d/2,m+u2*d/2)
    k4, u4 = tov(r+d,n+k3*d,m+u3*d)
    return n+d*(k1+2*k2+2*k3+k4)/6, m+d*(u1+2*u2+2*u3+u4)/6


def surface(nc, subdivisions):
    """Bracket the zero of n, then bisect the final short step."""
    n,m = nc,0.
    d = 1/subdivisions
    for i in range(4*subdivisions):
        r = i*d
        n1,m1 = advance(r,n,m,d)
        if n1 <= 0:
            lo,hi = 0.,d
            for _ in range(50):
                mid = (lo+hi)/2
                if advance(r,n,m,mid)[0] > 0:
                    lo = mid
                else:
                    hi = mid
            return r+mid,advance(r,n,m,mid)[1]
        n,m = n1,m1
    raise ArithmeticError("No free surface in the shooting interval.")


def weights(r,n,m,Ns):
    # Background lapse normalized at infinity. exp(nu)=Ns/(1+2*n)
    L = 1/sqrt(1-2*m/r)
    N = Ns/(1+2*n)
    p = n*n
    enthalpy = n*(1+2*n)
    nu_r = (m + 4*pi*r**3*p)/(r*(r-2*m))
    P = 2*p*L*N**3/r**2
    Q = L*N**3*enthalpy*(nu_r**2+4*nu_r/r-8*pi*L**2*p)/r**2
    W = enthalpy*L**3*N/r**2
    return P,Q,W


def assemble(nc,R,Ns,J):
    """Weak form of (P zeta')' + (Q + omega^2 W) zeta = 0.

    Use continuous elements linear in r^3, enforcing zeta(0)=0 and the
    natural free surface condition. Three-point Gauss quadrature is interior.
    Both the stiffness-minus-Q matrix and W matrix are tridiagonal.
    """
    quad = ((0.5-sqrt(.15),5/18),(.5,4/9),(.5+sqrt(.15),5/18))
    A,B,C,D = ([0.]*(J+1) for _ in range(4))
    n,m = nc,0.
    d = R/J
    for i in range(J):
        r0 = i*d
        vol = (r0+d)**3-r0**3
        for s,wt in quad:
            r = r0+d*s
            nq,mq = advance(r0,n,m,d*s)
            if nq <= 0:
                raise ArithmeticError("Invalid interior TOV point")
            P,Q,W = weights(r,nq,mq,Ns)
            v = (r**3-r0**3)/vol
            u = 1-v
            dp = 3*r*r/vol
            stiff = dp*dp*P
            w = d*wt
            A[i] += w*(stiff-Q*u*u)
            A[i+1] += w*(stiff-Q*v*v)
            B[i] += w*(-stiff-Q*u*v)
            C[i] += w*W*u*u
            C[i+1] += w*W*v*v
            D[i] += w*W*u*v
        n,m = advance(r0,n,m,d)
    return A[1:],B[1:J],C[1:],D[1:J]


def smallest(A,B,C,D):
    """The first generalized eigenvalue is where A-lambda C loses positivity.
    B and D here name the two off-diagonals. Use LDL elimination.
    """
    def positive(x):
        diag = A[0]-x*C[0]
        for i in range(len(B)):
            if diag <= 0:
                return False
            diag = A[i+1]-x*C[i+1]-(B[i]-x*D[i])**2/diag
        return diag > 0
    lo,hi = -1.,1.
    while not positive(lo):
        lo *= 2
    while positive(hi):
        hi *= 2
    for _ in range(55):
        mid = (lo+hi)/2
        if positive(mid):
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


def solve(nc,J):
    R,M = surface(nc,4*J)
    Ns = sqrt(1-2*M/R)
    omega2 = smallest(*assemble(nc,R,Ns,J))
    return R,M,Ns,omega2,omega2/Ns**2


def crossing(fn):
    """Find a sign change in a prespecified central-density interval."""
    a,b = .26,.38
    if not fn(a) > 0 > fn(b):
        raise ArithmeticError("No bracket for this model.")
    for _ in range(28):
        c = (a+b)/2
        if fn(c)>0:
            a = c
        else:
            b = c
    return (a+b)/2


def turning_points(J):
    """Separate searches. The mode solver does not use the mass slope."""
    def mass(x):
        return surface(x,4*J)[1]
    def slope(x):
        # Centered five-point derivative, evaluated independently of the modes.
        h = .0002
        return (8*(mass(x+h)-mass(x-h))-(mass(x+2*h)-mass(x-2*h)))/(12*h)
    a = crossing(lambda x: solve(x,J)[-1])
    b = crossing(slope)
    return a,b,mass(b)


if __name__ == "__main__":
    print("Independent continuum TOV and weak radial Sturm-Liouville benchmark.")
    print("n_c     J      R           M            N_surface      omega_inf^2      omega_surf^2     surf change")
    for nc in (.08,.2,.4):
        seq = []
        for J in (32,64,128,256,512,1024):
            R,M,Ns,v,x = solve(nc,J)
            change = f"{x-seq[-1]: .5e}" if seq else "   --"
            print(f"{nc:.2f} {J:5d}  {R:.10f} {M:.10f} {Ns:.10f}  {v: .11f}  {x: .11f}   {change}")
            seq.append(x)
        limit = seq[-1]+(seq[-1]-seq[-2])/3
        previous = seq[-2]+(seq[-2]-seq[-3])/3
        if abs(limit-previous)>1.e-6 or (nc == .4) != (seq[-1]<0):
            raise ArithmeticError("Refinement or stability cross-check failed.")
        print(f"  second-order extrapolation omega_surf^2 = {limit:.11f}, change = {limit-previous:.3g}")
        print(f"  extrapolated omega_inf^2 = {limit*Ns**2:.11f}")
    print("Negative squared frequency signals an unstable fundamental mode.")
    print("Separate searches in nc=[.26,.38]. Mass derivative uses five points, spacing .0002.")
    print(" J   nc(omega^2=0)  nc(dM/dnc=0)   difference   M at turning point")
    for J in (64,128,256,512):
        a,b,m = turning_points(J)
        print(f"{J:3}    {a:.9f}     {b:.9f}   {a-b: .3e}   {m:.10f}")
