"""Pointwise coefficient and bootstrap bounds for Single. No external libraries."""
from fractions import Fraction as F

# Exact rational intervals. A simultaneous tangent in [-1,1] in each state
# coordinate encloses the induced infinity-norm derivative, with dependency loss.
class I:
    def __init__(self, a, b=None):
        self.a, self.b = F(a), F(a if b is None else b)
        assert self.a <= self.b

    def __neg__(self):
        return I(-self.b, -self.a)

    def __add__(self, other):
        x = as_i(other)
        return I(self.a+x.a, self.b+x.b)

    __radd__ = __add__

    def __sub__(self, x):
        return self+(-x)

    def __rsub__(self, x):
        return -self+x

    def __mul__(self, other):
        x = as_i(other)
        p = [a*b for a in (self.a, self.b) for b in (x.a, x.b)]
        return I(min(p), max(p))

    __rmul__ = __mul__

    def __truediv__(self, other):
        x = as_i(other)
        assert x.a > 0
        return self*I(1/x.b, 1/x.a)

    def mag(self):
        return max(abs(self.a), abs(self.b))


def as_i(x):
    return x if isinstance(x, I) else I(x)


class J:
    def __init__(self, x, d=0):
        self.x, self.d = as_i(x), as_i(d)

    def __neg__(self):
        return J(-self.x, -self.d)

    def __add__(self, other):
        z = dual(other)
        return J(self.x+z.x, self.d+z.d)

    __radd__ = __add__

    def __sub__(self, y):
        return self+(-y)

    def __rsub__(self, y):
        return -self+y

    def __mul__(self, other):
        z = dual(other)
        return J(self.x*z.x, self.d*z.x+self.x*z.d)

    __rmul__ = __mul__

    def __truediv__(self, other):
        z = dual(other)
        q = self.x/z.x
        return J(q, (self.d-q*z.d)/z.x)


def dual(x):
    return x if isinstance(x, J) else J(x)


def upper(label, x, cap):
    n = -((-x.numerator)*10**7 // x.denominator)
    print(f"{label:26s} <= {n//10**7}.{n%10**7:07d}")
    assert x < F(cap)


def inner(a, b):
    return sum(u*v for u, v in zip(a, b))


def box():
    # Components a,b,d,phi,X,Y. Exponentials use their analytic gradients.
    unit = I(-1, 1)
    small = I("-0.000001", "0.000001")
    v = [J(x, unit) for x in (I(0, ".15"), I(0, ".6"), I(0, ".15"),
                             I(".22", ".29"), small, I(0, ".09"))]
    w = [J(small, unit) for _ in range(6)]
    e = J(I(".30", ".34"), I("-.34", ".34"))
    l = J(I(0, "1.01"), I("-4.04", "4.04"))
    p = J(I(0, ".751"), I("-3.004", "3.004"))
    g = v[1]+v[2], w[1]+w[2]
    h = -2*v[0]-v[1]+v[2], -2*w[0]-w[1]+w[2]
    A = [w[4], -w[3]]
    B = [-v[4], v[3]]
    D = v[3]*w[4]-v[4]*w[3]

    def dot(i, j):
        return v[i]*v[j]-w[i]*w[j]

    def drag(j):
        return g[0]*v[j]-g[1]*w[j]

    def inv(x):
        # Invert M + l A A^T in the coupled pair.
        m = [x[0], x[1]/e]
        u = [A[0], A[1]/e]
        k = l*inner(A, m)/(1+l*inner(A, u))
        return [r-k*s for r, s in zip(m, u)]

    W = p*(F(1, 5)+e/96)
    K = dot(4, 4)+dot(5, 5)
    N = [dot(1, 2)-F(3, 4)*(W+l*D*D+dot(3, 3)+e*K),
         -drag(1)+F(3, 2)*W, -drag(2)+F(3, 2)*l*D*D,
         -drag(3)-e*(K-p/96)/2, e*(dot(3, 4)-drag(4)), dot(3, 5)-drag(5)]
    for i in range(2):
        N[i+3] -= l*D*(h[0]*A[i]+h[1]*B[i])
    N[3:5] = inv(N[3:5])
    upper("source derivative", max([F(1)]+[a.d.mag() for a in N]), "3")
    upper("phi acceleration source", N[3].x.mag(), ".23")

    # Spatial coefficient on a free vector with all components in [-1,1].
    z, r = [J(unit), J(unit)], [J(unit), J(unit)]
    c = inner(B, z)+inner(A, r)
    d = inner(A, z)+inner(B, r)
    parts = inv([l*(c*a+d*b) for a, b in zip(A, B)])
    rows = [a-b for a, b in zip(parts, r)]
    upper("transport", max([F(1)]+[a.x.mag() for a in rows]), "1.4")
    upper("transport derivative", max(a.d.mag() for a in rows), "30")


def exp_bound(x):
    term = total = F(1)
    for j in range(1, 15):
        term *= x/j
        total += term
    assert 0 <= x < 3
    return total + 2*term*x/15


def frame():
    # On the box |S-S0| <= m, |S_y| <= n. D denotes any characteristic derivative.
    m, n = F("1e-6"), F("5e-4")
    u, z, t = F(".84"), F(".29")+m, F(".22")-m
    l, h = F("1.01"), F("1.01")/F(".30")
    assert u*u+l*(2*m)**2+h*z*z < 1
    assert 2*m/t < 10*m
    # Sum of the non-unit speeds = 2j/(1+k).
    j = l*m*m+h*m*F(".29")
    assert 2*j < 3*m
    base = 2*(1+2*m)
    change = 10*m/u
    assert base < F("2.00001") and change < 12*m
    assert (1+10*m)/u < F("1.2")
    assert base/(1-base*change) < F("2.01")
    assert (1+2*m)/(1-base*change) < F("1.01")
    # Derivatives along any characteristic, including the velocity-zero rows.
    vx = 3*m+F("2.4")*n
    vp = F(".23")+F("2.4")*n
    w = 2*n
    assert vx < F(".00121") and vp < F(".232")
    assert 2*(F(".15")+F(".6")+2*m)+z < F("1.8")
    dc = (l*(F("1.8")*(2*m)**2+4*m*(vx+w))
          +h*(F("1.8")*z*z+2*z*(vp+w)))/(2*u-2*(l*2*m*m+h*z*m))
    upper("speed derivative", dc, ".60")
    dp = (vx+w+dc*m+10*m*(vp+w+dc*m))/t
    upper("polarization derivative", dp, ".011")
    assert F(".34")*(dp+z*10*m) < F(".011")
    dj = F("1.8")*j+l*(w*m+m*vx)+h*(w*z+m*vp)
    dk = (l+h)*(F("1.8")*m*m+2*m*w)
    ds = 2*dj+2*j*dk
    upper("speed sum derivative", ds, ".003")
    db = ds/(2*u)+3*m*2*dc/(2*u)**2
    dbase = 2*db+(1+2*m)*dc
    dchange = F(".011")/u+10*m*dc/u**2
    assert dbase < F(".605") and dchange < F(".014")
    dinv = (dbase*(1+change*F("2.01"))+base*dchange*F("2.01"))/(1-base*change)
    upper("inverse frame derivative", dinv, ".67")
    growth = F("1.2")*(F(".67")+F("1.01")*(3+30*n))
    upper("characteristic growth", growth, "4.5")
    assert exp_bound(F("4.5")*F(".34")) < F("4.7")
    factor = F("1.2")*F("1.01")*F("4.7")
    pulse = F(".006")
    f = 140/(64*pulse)
    fy = 420/(16*pulse**2)
    eps = F("1e-10")
    assert 3*eps**2*f**2 < F(".01")
    assert (f/320)**2 < F(4, 3) and (fy/640000)**2 < F(4, 3)
    assert eps*f*f < 320 and 2*eps*f*fy < 640000
    upper("state / epsilon", factor*320, "1900")
    upper("gradient / epsilon", factor*640000, "3700000")
    assert 1900*eps < m and 3700000*eps < n

    # Current errors, integration by parts on the backward cone and the readout.
    assert F(4, 3)*exp_bound(3*m) < F("1.34")
    assert 4*exp_bound(4*m) < F("4.5")
    fbound = 3*F("1.34")+F("4.5")*F(".291")
    gbound = 3*F("1.34")+18*z*z+F("4.5")*3*z
    assert fbound < 6 and gbound < 12
    r = F(".36")
    correction = (6*(r+F(".52")*r*r/2)+12*r/u)/F(".9")
    upper("wave error / m_obs^2", correction, 10)
    assert 2*F(".34")*(1+F(".34")**2*m)<F(".7")
    assert F(7, 10)/F("1.7") + F(".34")**2/2 < 1
    normalized = 11*1900**2*eps
    upper("normalized error", normalized, ".004")
    assert normalized+F(".15") < F(1, 6)
    print("epsilon = 1e-10   allowed absolute noise = 1.5e-11")
    # Across bounds at the final time, used to guarantee threshold crossing.
    assert F(".30268")-F(2, 3)*(F(".58966")-F(".585")) > F(".2965")
    assert normalized+F(".005") < F(".01") and F(".589")-F(".7")*m > F(".585")
    print("finite crossing error budget at absolute noise 5e-13: PASS")
    print("PASS")


if __name__ == "__main__":
    box()
    frame()
