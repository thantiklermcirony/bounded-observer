"""Local implicit-midpoint gates for the original periodic matter chain.

Run with Python 3 and NumPy. Each gate is symplectic and reversible in exact
arithmetic. The tests allow floating-point error. Legal orders preserve
same-site and nearest-neighbour order. This is a fixed dependency graph,
not a conclusion about spacetime or invariance under arbitrary clock orders.
"""
from math import sqrt
from random import Random
import numpy as np


def gate(z, i, tau, h):
    """Apply one implicit midpoint step of H_i = h f(q_i, X_i) in place."""
    phi, p = z
    a, b = (i-1) % len(p), (i+1) % len(p)
    q, d = float(p[i]/h), tau/(2*h)
    l, r = float((phi[i]-phi[a])/h), float((phi[b]-phi[i])/h)
    if q <= 0 or abs(d) >= 1:
        raise ValueError("Require positive input density and |tau| < 2h")

    # At the midpoint L=l+dv, R=r-dv and q_mid=q+d A(R-L).
    # Eliminate n using q_mid=n v/(1+2n), A=n/(2+4n). This yields
    # n=q/den. On den>0 the RHS (1+2n)^2 decreases with v. The LHS
    # v^2-X is an upward quadratic increasing wherever v>0 and v^2-X>0.
    def above(v):
        den = (1+d*d)*v - d*(r-l)/2 - 2*q
        X = ((l+d*v)**2 + (r-d*v)**2)/2
        return den > 0 and v*v-X > (1+2*q/den)**2

    low, high = 0., 1.
    while not above(high):
        high *= 2
    for _ in range(56):
        v = (low+high)/2
        if above(v):
            high = v
        else:
            low = v
    L, R = l+d*v, r-d*v
    n = q/((1+d*d)*v - d*(r-l)/2 - 2*q)
    A = n/(2*(1+2*n))
    qmid = q + d*A*(R-L)
    if max(abs(qmid - n*v/(1+2*n)), abs(v-sqrt((1+2*n)**2+(L*L+R*R)/2))) > 3e-13:
        raise ArithmeticError("Midpoint residual")
    phi[i] += tau*v
    p[a] += tau*A*L
    p[i] += tau*A*(R-L)
    p[b] -= tau*A*R


def circuit(n, steps, T):
    if n < 6 or n % 2:
        raise ValueError("Use an even periodic chain of at least six sites")
    events, parents, last = [], [], {}
    even, odd = range(0,n,2), range(n-1,0,-2)
    # Symmetric even half-step, odd full-step, even half-step. Adjacent
    # midpoint half-steps are not collapsed into a different numerical map.
    for _ in range(steps):
        for layer, length in ((even,.5),(odd,1.),(even,.5)):
            for i in layer:
                nearby = ((i-1)%n,i,(i+1)%n)
                parents.append({last[k] for k in nearby if k in last})
                last[i] = len(events)
                events.append((i,length*T/steps))
    return events, parents


def schedule(parents, rng):
    children = [[] for _ in parents]
    remaining = list(map(len,parents))
    for k, deps in enumerate(parents):
        for dep in deps:
            children[dep].append(k)
    ready = [k for k,d in enumerate(remaining) if not d]
    order = []
    while ready:
        k = ready.pop(rng.randrange(len(ready)))
        order.append(k)
        for j in children[k]:
            remaining[j] -= 1
            if remaining[j] == 0:
                ready.append(j)
    return tuple(order)


def inversions(order, parents):
    rank = {k:j for j,k in enumerate(order)}
    if set(rank) != set(range(len(parents))) or len(order) != len(parents):
        raise AssertionError("Missing or repeated event")
    return sum(rank[k] < rank[u] for k,deps in enumerate(parents) for u in deps)


def run(initial, h, events, order):
    z = initial.copy()
    for k in order:
        gate(z,*events[k],h)
        if z[1].min() <= 0:
            raise ArithmeticError("Left the positive-density regime")
    return z


def reference(initial, h, T, steps):
    # Independent global RK4 integration of the simultaneous unsplit equations.
    # Newton in rest density here, versus bisection in midpoint velocity above.
    def rhs(z):
        phi, p = z
        q = p/h
        w = (np.roll(phi,-1)-phi)/h
        X = (w*w+np.roll(w,1)**2)/2
        n = q.copy()
        for _ in range(7):
            u = 1+2*n
            t = np.sqrt(1+X/u**2)
            n -= (n*t-q)*t/(1+X/u**3)
        v = np.sqrt((1+2*n)**2+X)
        if np.max(abs(q-n*v/(1+2*n))) > 1e-13:
            raise ArithmeticError("Reference residual")
        A = q/(2*v)
        flux = (A+np.roll(A,-1))*w
        return np.array([v,flux-np.roll(flux,1)])
    z = initial.copy()
    dt = T/steps
    for _ in range(steps):
        a = rhs(z)
        b = rhs(z+dt*a/2)
        c = rhs(z+dt*b/2)
        e = rhs(z+dt*c)
        z += dt*(a+2*b+2*c+e)/6
    return z


def err(u, v):
    return np.max(np.abs(u-v))


def main():
    h, T = .4, .3
    z = h*np.array([[0.,.2,.1,-.3,.2,.5,.2,.1],[.4,.2,.6,.3,.5,.7,.3,.4]])
    n = z.shape[1]
    events, parents = circuit(n, 4, T)
    base = list(range(len(events)))
    final = run(z,h,events,base)
    rng = Random(2407)
    orders = {schedule(parents,rng) for _ in range(100)}
    peak = 0.
    for order in orders:
        if inversions(order,parents):
            raise AssertionError("Illegal topological order")
        peak = max(peak,err(final,run(z,h,events,order)))
    mixed = sum(np.any(np.diff(np.array(o)//(n//2)) < 0) for o in orders)
    bad = base.copy()
    k = n//2
    bad[k-1], bad[k] = bad[k], bad[k-1]
    if inversions(bad,parents) != 1 or not mixed:
        raise AssertionError("Order controls failed")
    illegal = err(final,run(z,h,events,bad))
    undo = final.copy()
    for i,tau in reversed(events):
        gate(undo,i,-tau,h)
    print(f"{len(events)} events. {len(orders)} legal orders, {mixed} cross layer boundaries.")
    print(f"Max order error {peak:.4g}, reverse error {err(undo,z):.4g}, one neighbour inversion {illegal:.9g}")
    if peak > 1e-12 or err(undo,z) > 1e-12 or illegal < 1e-6:
        raise AssertionError("Order or reversal check failed")
    exact = reference(z,h,T,512)
    gap = err(exact,reference(z,h,T,256))
    print(f"Global RK4 reference 256 to 512 steps: {gap:.4g}. Fixed spacing h={h}, T={T}.")
    errors = []
    print("Strang steps    max state error    refinement ratio")
    for count in (4,8,16,32,64):
        seq, _ = circuit(n,count,T)
        end = run(z,h,seq,range(len(seq)))
        errors.append(err(end,exact))
        ratio = f"{errors[-2]/errors[-1]:.7f}" if count > 4 else "-"
        print(f"{count:12} {errors[-1]:18.9g}    {ratio}")
        np.testing.assert_allclose(end[1].sum(),z[1].sum(),rtol=0,atol=1e-13)
    if gap > errors[-1]*1e-4 or not 3.9 < errors[-2]/errors[-1] < 4.1:
        raise AssertionError("Time-refinement check failed")
    print("PASS  Fixed spatial lattice, second-order time convergence. Neighbour order remains prescribed.")


if __name__ == "__main__":
    main()
