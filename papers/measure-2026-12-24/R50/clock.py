"""Classical two-gate clock diagnostic. Python 3, standard library only.

This is a floating-point evolution on a prescribed reference clock.
Work, sign, freezing and step comparisons are diagnostics, not proofs.
The amplified stress run is deliberately outside the stated parameter family.
"""

from math import atan, log, pi, sqrt

if not __debug__:
    raise RuntimeError("Enable assertions")


def primitive(x):
    """Antiderivative of 1/(1+x^3)."""
    return (log(1+x)/3 - log(x*x-x+1)/6
            + atan((2*x-1)/sqrt(3))/sqrt(3))


w = pi/(primitive(1)-primitive(2**(-1/3)))
assert abs(w-26.177031815974) < 1e-11


def gates(u, R):
    """Return both G_j and their derivatives in reference conformal time u."""
    width = 0.6*R

    def one(x):
        if not 0 < x < 1:
            return 0., 0.
        return 16*x*x*(1-x)**2, 32*x*(1-x)*(1-2*x)/width

    g1, h1 = one(u/width)
    g2, h2 = one((u-(2.6-width))/width)
    return g1, g2, h1, h2


def rk4(rhs, u, state, dt):
    def trial(deriv, factor):
        return tuple(x+factor*k for x,k in zip(state,deriv))

    k1 = rhs(u, state)
    k2 = rhs(u+dt/2, trial(k1,dt/2))
    k3 = rhs(u+dt/2, trial(k2,dt/2))
    k4 = rhs(u+dt, trial(k3,dt))
    return tuple(x+dt/6*(a+2*(b+c)+d)
                 for x,a,b,c,d in zip(state,k1,k2,k3,k4))


def evolve(R, N, d, p, steps):
    P = 2048/R**2
    state = (1., 1., 0., 0., d*P/sqrt(3), 0., 0., 0., 0., 0.)

    def rhs(u, state):
        B,b,s,A,v,Y1,Y2,c,e,D = state
        # Exact zero on inactive segments, including their endpoints.
        # Rounding a segment endpoint must never turn on an adjacent gate.
        G1,G2,H1,H2 = (0.,0.,0.,0.) if block in (2,5) else gates(u,R)
        src = p[0]*H1+p[1]*H2
        z = b**-3
        h = sqrt((1+z)**2+(z*c/6+w*(v*v+A*A)/(4*b*b))/N)
        Bdot = B*B*(1+B**-3)/w
        bdot = B*b*h/w
        sdot = B/b
        Adot = v*sdot
        vdot = -A*sdot-2*bdot*v/b+src/(b*b)
        cdot = -3*w*v*src/b
        edot = 1.5*w*bdot*(3*v*v-A*A)
        return (Bdot,bdot,sdot,Adot,vdot,G1*Adot,G2*Adot,cdot,edot,abs(cdot))

    def energy(state):
        return 1.5*w*state[1]*(state[3]**2+state[4]**2)

    E0 = energy(state)
    worst = 0.
    width = 0.6*R
    # Include every gate edge plus each pulse maximum where G' changes sign.
    edges = (0., width/2, width, 2.6-width, 2.6-width/2, 2.6, pi)
    frozen1 = frozen2 = None
    for block,(a,b_end) in enumerate(zip(edges,edges[1:])):
        count = steps*(4 if block==2 else 1)
        dt = (b_end-a)/count
        for j in range(count):
            old_D = state[9]
            state = rk4(rhs, a+j*dt, state, dt)
            B,b,s,A,v,Y1,Y2,c,e,D = state
            assert b>0 and D>=old_D
            assert abs(c)<=D*(1+1e-12)
            if frozen1 is not None:
                assert Y1 == frozen1
            if frozen2 is not None:
                assert Y2 == frozen2 and c == frozen_c and D == frozen_D
            if block<3:
                assert Y2 == 0.
            worst = max(worst, abs((energy(state)-E0)+e+c)/E0)
        if block==1:
            frozen1 = Y1
        if block==4:
            frozen2,frozen_c,frozen_D = Y2,c,D
    if p==(0,0):
        assert c==D==0.
    assert abs(B-2**(1/3))<1e-11
    return state,worst


def compare(R, d, p, stress=False):
    N = 1e11 if stress else 1e24*(.5/R)**4
    low,low_err = evolve(R,N,d,p,96)
    high,err = evolve(R,N,d,p,192)
    # Absolute endpoint differences for subunit values, relative otherwise.
    diff = max(abs(x-y)/max(1.,abs(y)) for x,y in zip(low,high))
    B,b,s,A,v,Y1,Y2,c,e,D = high
    first,second = d*R**2*Y1/(.32*R), -d*R**2*Y2/(.32*R)
    if not stress:
        assert min(first,second)>330
    else:
        assert abs(b-B)>1e-7 and abs(s-pi)>1e-7
    print(f"{R:.2f} {d:+d} {p[0]:+d} {p[1]:+d}  {first:9.4f} {second:9.4f} "
          f"{c:+11.4e} {D:10.4e} {e:10.4e} {b-B:+10.3e} {s-pi:+10.3e} "
          f"{err:.2e} {diff:.2e}")
    return low_err,err,diff


if __name__ == "__main__":
    print(f"w = {w:.12f}. RK4 on u=0..pi, 96 and 192 steps per segment, "
          "four times as many across the long gap.")
    print("P = 2048/R^2. Main N = 1e24*(.5/R)^4. All records and final battery values freeze.")
    print("S1=d*R^2*Y1/(.32R), S2=-d*R^2*Y2/(.32R). Main threshold 330.")
    print("balance=max over fine mesh |E-E0+e+c|/E0. "
          "step=max endpoint difference divided by max(1,abs(fine)) per component.")
    print("R   d  p1 p2         S1        S2           c          D          e        b-B       s-pi balance  step")
    checks = [compare(R,d,p) for R in (.5,.25,.05) for d in (1,-1)
              for p in ((0,0),(1,-1),(-1,1),(1,1))]
    print("Outside theorem. Amplified stress at N=1e11, R=.5.")
    checks.extend(compare(.5,d,(1,-1),True) for d in (1,-1))
    coarse,fine,step = map(max,zip(*checks))
    assert coarse < 3e-11 and fine < 2e-12 and fine < coarse/10
    assert step < 1e-8
    print(f"Max balance coarse {coarse:.3e}, fine {fine:.3e}. Max step discrepancy {step:.3e}.")
    print("Main b-B and s-pi are at or below roundoff. Their printed signs are not meaningful.")
