"""TensorBody.md, regular spherical fixed point and constraint checks. Standard library."""
from math import exp, expm1, sqrt
from fractions import Fraction as F

if not __debug__:
    raise SystemExit("Enable assertions for these checks.")


def integral(values):
    # Antiderivative on a uniform unit interval. Quadratic interpolation
    # on pairs of panels also supplies odd grid points.
    n = len(values)-1
    assert n>0 and n%2==0
    result = [0.]*(n+1)
    for i in range(0,n,2):
        a,b,c = values[i:i+3]
        result[i+1] = result[i]+(5*a+8*b-c)/(12*n)
        result[i+2] = result[i]+(a+4*b+c)/(3*n)
    return result


def inward(values, start):
    v = integral(values[::-1])
    return [start+q for q in reversed(v)]


def solve(n, k, sigma, fixed_b=False):
    # x = r/R inside. Outside the same grid labels y = R/r, infinity at 0.
    a = 1-sigma
    grid = [i/n for i in range(n+1)]
    A = Ai = Z = N = Ni = H = [0.]*(n+1)
    iterations = 0
    for step in range(16):
        iterations += 1
        inputs = A,Ai,Z,N,Ni,H
        D = exp(-4*k*sigma*H[-1]) if fixed_b else 1.
        ai, zi, ps, grav, pressure, particle = [], [], [], [], [], []
        for i,x in enumerate(grid):
            f = 1-2*a*k*A[i]/x if i else 1.
            w = D*exp(-4*k*sigma*(H[i]-H[-1]))
            depth = k*(a*(N[i]-N[-1])+sigma*(H[i]-H[-1]))
            p = .25*w*expm1(4*depth)
            e = w+3*p
            red = exp(-a*k*N[i])/sqrt(f)
            kinetic = sigma*k/2*(Z[i]/x)**2*exp(2*a*k*N[i]) if i else 0.
            ai.append(x*x*e+kinetic)
            zi.append(x*x*w*red)
            ps.append(p)
            grav.append(x*x*(e+3*p)*red)
            pressure.append(x*x*p*red)
            particle.append(x*x*exp(3*depth-3*sigma*k*H[i])/sqrt(f))
        Ap = integral(ai)
        Zp = integral(zi)
        q = Zp[-1]
        Aip = inward([sigma*k/2*q*q*exp(2*a*k*t) for t in Ni], Ap[-1])

        n_out, h_out, n_in, h_in = [], [], [0.], [0.]
        for i,x in enumerate(grid):
            f = 1-2*k*a*Ai[i]*x
            red = exp(a*k*Ni[i])
            n_out.append((Aip[i]+sigma*k/2*red**2*q*q*x)/f)
            h_out.append(red*q/sqrt(f))
            if i:
                f = 1-2*k*a*A[i]/x
                red = exp(a*k*N[i])
                n_in.append((Ap[i]/x**2+x*ps[i]+sigma*k/2*red**2*Z[i]**2/x**3)/f)
                h_in.append(red*Zp[i]/(x*x*sqrt(f)))
        Nip, Hip = integral(n_out), integral(h_out)
        Np = inward(n_in,Nip[-1])
        Hp = inward(h_in,Hip[-1])
        outputs = Ap,Aip,Zp,Np,Nip,Hp
        error = max(abs(u-v) for lhs,rhs in zip(inputs,outputs)
                    for u,v in zip(lhs,rhs))
        A,Ai,Z,N,Ni,H = outputs
        if error < 3e-15 and step>=2:
            break
    else:
        raise AssertionError("fixed point convergence")
    # Independent lapse flux, pressure identity and particle charge.
    mass, charge = Ai[0],Z[-1]
    flux = integral(grav)[-1]
    gap = 6*integral(pressure)[-1]
    surface_log = -k*(a*N[-1]+sigma*H[-1])
    enthalpy = D*exp(4*sigma*k*H[-1]+surface_log)*integral(particle)[-1]
    err = max(abs(mass-flux),abs(mass-charge-gap),
              abs(2*mass+charge-3*enthalpy))
    # In vacuum the two fluxes have the same radial integrating factor.
    err = max(err,max(abs(q*nv-mass*hv) for nv,hv in zip(Ni,Hip)))
    assert err < 1e-8
    assert abs(gap/k-2/15) <= 25*k*(2/15)+1e-10
    assert abs(mass-1/3) <= 5*k+1e-12 and abs(charge-1/3)<=5*k+1e-12
    assert abs(ps[0]/k-1/6) < 25*k+1e-10
    assert ps[-1] == 0 and min(ps)>=0
    if sigma == 0:
        # Schwarzschild exterior lapse at the free boundary.
        assert abs(exp(-2*k*N[-1])-(1-2*k*mass)) < 1e-10
    # R = 4*pi*G = 1 here only, so beta=sqrt(sigma).
    f = 1-2*a*k*A[-1]
    beta = sqrt(sigma)
    phip = beta*k*q*exp(a*k*N[-1])/sqrt(f)
    nup = a*k*n_in[-1]
    fluid = D*k
    xi, perturb = .31, .72
    jumps = []
    for inside in (True,False):
        density = fluid if inside else 0.
        mup = a*(density+f*phip**2/2)
        lp = (mup-a*k*A[-1])/f
        phipp = beta*density/f-(2+nup-lp)*phip
        dl = a*(-density*xi/f+phip*perturb)
        assert abs(lp+nup-a*(density/f+phip**2)) < 1e-11
        assert abs(dl+xi*lp+nup*xi-a*phip*(perturb+xi*phip)) < 1e-11
        jumps.append((dl+xi*lp,phipp))
    assert abs(jumps[0][0]-jumps[1][0]) < 1e-11
    assert abs(jumps[1][1]-jumps[0][1]+(beta+a*phip)*fluid/f)<1e-11
    return mass,charge,gap/k,ps[0]/k,err,iterations


def analytic_margins():
    # Constants from the uniform estimates. F means a rational number here.
    k = F(1,1000)
    e = F(101,100)
    assert 1/(1-6*k) < e and 1/(1-2*k) < e
    scalar = k*e/2
    assert e/3+scalar*F(6,5) < F(34,100)
    assert e*(F(34,100)+F(5,1000)+scalar) < F(35,100)
    assert F(34,100)*e*e < F(35,100)
    # Lipschitz multipliers in units of k.
    field = 2*e+F(31,10)*k
    assert F(11,3)+field*F(3,5) < 5
    assert (11*e+F(16,10)*e+F(11,10))/3 < 5
    assert (5+F(11,2)+field/2)*e+F(21,10)*F(35,100) < 14
    assert 5*e*e+F(34,100)*e*F(27,10) < 14
    assert F(14)*F(35,100)<5
    assert (1+15*k)/(1-6*k)/(1-2*k)<1+25*k
    assert (1-15*k)*(1-8*k)>1-25*k
    assert 1/(1-7*k)<F(101,100)
    print("Rational box, contraction and pressure margins checked.")


if __name__ == "__main__":
    analytic_margins()
    print("k=0.001. A(infinity), C(infinity), (A-C)/k via pressure,")
    print("central pressure/k, max flux or integral residual, iterations")
    for fixed in (False, True):
        print("fixed B" if fixed else "fixed rho_c")
        for sig in (0.,1/80000,.5,1.):
            m,c,g,p,err,steps = solve(512,1e-3,sig,fixed)
            print(f"  {sig:10g} {m:.10f} {c:.10f} {g:.10f} {p:.10f} {err:.3g} {steps}")
    print("Fixed rho_c, sigma=1/2, k=0.001. Grid convergence:")
    for grid in (32,64,128,256,512):
        m,c,g,p,err,steps = solve(grid,.001,.5)
        print(f"  n={grid:3d} A={m:.13f} C={c:.13f} residual={err:.3g}")
    print("Weak limit sigma=1/80000: stable pressure integral versus subtraction")
    for k in (1e-3,1e-6,1e-10,1e-16,1e-32):
        m,c,g,p,err,steps = solve(256,k,1/80000)
        print(f"  k={k:.1e} pressure gap/k={g:.10g} subtraction gap/k={(m-c)/k:.10g}")
