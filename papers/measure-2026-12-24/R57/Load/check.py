"""Exact local Einstein and readout checks. Run with Python 3 + SymPy."""
from fractions import Fraction as F
import sympy as sp


def field_equations():
    """Build the connection and Ricci tensor directly from the proposed metric."""
    t, x, y, z = coords = sp.symbols("t x y z", real=True)
    A = sp.Function("A")(t, x)
    g = sp.diag(-sp.exp(2*A), sp.exp(2*A), t, t)
    I = range(4)

    def gamma(a, b, c):
        return sp.simplify((g[a,b].diff(coords[c]) + g[a,c].diff(coords[b])
                            - g[b,c].diff(coords[a])) / (2*g[a,a]))

    G = {(a,b,c): gamma(a,b,c) for a in I for b in I for c in I}
    R = sp.Matrix(4, 4, lambda b,d: sp.simplify(sum(
        G[a,b,d].diff(coords[a]) - G[a,b,a].diff(coords[d])
        + sum(G[a,c,a]*G[c,b,d] - G[a,c,d]*G[c,b,a] for c in I)
        for a in I)))
    p, r = sp.symbols("p r", real=True)  # phi_t, phi_x in one field
    xx, tx = sp.symbols("xx tx", real=True)
    tt = xx - p/t

    def dt(u):
        return u.diff(t) + tt*u.diff(p) + tx*u.diff(r)

    def dx(u):
        return tx*u.diff(p) + xx*u.diff(r)

    At = t*(p**2+r**2)/2 - 1/(4*t)
    Ax = t*p*r
    assert sp.simplify(dt(Ax)-dx(At)) == 0
    assert sp.simplify(dt(At)-dx(Ax)-(r**2-p**2)/2-1/(4*t**2)) == 0
    assert sp.simplify(At/t+1/(4*t**2)-(p**2+r**2)/2) == 0
    # Evaluate R for one wave + a separate scalar C ln(t). C=0 gives one field.
    C = sp.Symbol("C", real=True)
    jet = {A.diff(t,t): dt(At+C**2/(2*t)), A.diff(x,x): dx(Ax),
           A.diff(t): At+C**2/(2*t), A.diff(x): Ax}
    d = sp.Matrix([p, r, 0, 0])
    e = sp.Matrix([C/t, 0, 0, 0])
    assert sp.simplify(R.xreplace(jet) - d*d.T - e*e.T) == sp.zeros(4)
    print("Ricci from metric, both field counts, constraints and compatibility: pass")


def bounds():
    """Only the printed decimals are rounded. The comparisons use rationals."""
    def integral(n):
        # integral_0^1 (1-u^2)^n du
        r = F(1)
        for k in range(1, n+1):
            r *= F(2*k, 2*k+1)
        return r

    mu, Q = F(4,5)*integral(4), F(4,5)*integral(8)
    print(f"plus charge {mu} = {float(mu):.9f}, squared norm {Q} = {float(Q):.9f}")
    D = F(".26")
    M = D/(1-D**2/8)
    E = D*M/4
    assert M < F(".263") and E < F(".018") and D**2*M/8 < F(".003")
    print(f"|psi| <= {float(M):.9f}, derivative correction <= {float(E):.9f} (rounded)")
    for dr, fast, slow, high, low in [
            (".010",".84",".024",".97",".16"),
            (".035",".73",".078",".86",".21")]:
        m = (1-25*F(dr)**2)**4
        assert m-E-M/2 > F(fast)
        assert (1-m)/2+E < F(slow)
        assert m-E > F(high)
        assert (1-m)/2+E+M/2 < F(low)
    assert F(1,2)-E-M/2 > F(".35") and F(1,2)-E > F(".48")
    t0, t1, t2 = F("1.22"), F("1.245"), F("1.255")
    assert F(".003") < (F("1.25")-t1)/F("1.25")
    assert F(".003") < (t2-F("1.25"))/t2
    plus = t1*(F(".024")**2-F(".84")**2)
    minus = t1*(F(".97")**2-F(".16")**2)
    assert plus < F("-.8") and minus > F("1.1")
    print(f"two fields at first read, Z plus <= {float(plus):.6f}, minus >= {float(minus):.6f}")
    At_bound = ((1+E+M/2)**2+(1+E)**2)/2 + F(1,4)
    assert At_bound < F("1.43") and (1-2*D*F("1.43"))/(1+D)**2 > F(".15")
    print("two fields at first read, Ricci scalar plus < -0.27, minus > +0.015")
    # The charge compensator is outside all these cones. Use the same
    # pointwise upper bound on A_t along the station's vertical history.
    assert F(".5")-F(".005")-F(".05") > D
    assert (1-2*D*F("1.43"))/(1+D) > F(".19")
    assert F(".19")*(F(".84")**2-F(".024")**2) > F(".13")
    assert F(".19")*(F(".97")**2-F(".16")**2) > F(".17")
    print("one field with charge balance, Ricci scalar plus < -0.13, minus > +0.17")
    assert F("1.123")**2 > 1+D
    assert 4/F("1.123") - 1-E-M/2 > F("2.4") > 1+E
    # ln(b/a) >= (b-a)/b
    assert 4*(F("1.25")-t0)/F("1.25") > mu/4+2*F(".003")
    assert 4*(t2-F("1.25"))/t2 > F(".005")+2*F(".003")
    assert F("1.10")**2 < t0
    assert (4+F("1.10")*F(".73"))**2-t2*F(".078")**2 > F("4.79")**2
    assert 4+F("1.123")*F(".21") < F("4.24")
    print("one field, clock timelike through 1.26, L plus > 4.79, minus < 4.24")
    # pi>3 and ln 100 < 5. The exponential partial sum certifies the latter.
    term = total = F(1)
    for n in range(1, 8):
        term *= F(5,n)
        total += term
    assert total > 100
    assert 1-F(1,144)-F(1,12) > F(".9") and 1+F(1,12) < F("1.1")
    assert F("1.1")*Q/400 < F(".001")
    up = (F(1,4)+mu**2/2)/20 + F(".55")*(Q-mu**2) + F(".001")
    down = F(".45")*Q*F(".99") - F(".001")
    assert up < F(".091") and down > F(".105")
    print(f"two fields for t >= 100, A/t plus < {float(up):.8f}, minus > {float(down):.8f} (rounded)")


if __name__ == "__main__":
    field_equations()
    bounds()
