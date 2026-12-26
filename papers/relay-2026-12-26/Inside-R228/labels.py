"""R228. One-line inference on R227. Standard library only, assertions on.
Integer intervals round outwards. The forward solver supplies ratio jets only.
Order nine allows a fifth-order consistency check of the inferred potential.
"""
from itertools import combinations_with_replacement
from math import isqrt

ONE = 10**40

class Box:
    """[lo,hi] / ONE, with integer endpoints."""
    def __init__(self, a, b=None):
        if b is None:
            assert isinstance(a, int)
            a = b = a * ONE
        assert isinstance(a, int) and isinstance(b, int) and a <= b
        self.lo, self.hi = a, b

    def __add__(self, other):
        if isinstance(other, Jet): return NotImplemented
        b = box(other)
        return Box(self.lo + b.lo, self.hi + b.hi)
    __radd__ = __add__
    def __neg__(self): return Box(-self.hi, -self.lo)
    def __sub__(self, b): return self + (-b)
    def __rsub__(self, b): return -self + b
    def __mul__(self, other):
        if isinstance(other, Jet): return NotImplemented
        b = box(other)
        z = [x*y for x in (self.lo,self.hi) for y in (b.lo,b.hi)]
        return Box(min(z)//ONE, -((-max(z))//ONE))
    __rmul__ = __mul__
    def __truediv__(self, other):
        if isinstance(other, Jet): return NotImplemented
        b = box(other)
        assert b.lo*b.hi > 0, "unresolved divisor"
        return self * Box(ONE**2//b.hi, -((-ONE**2)//b.lo))

    def sqrt(self):
        assert self.lo > 0
        return Box(isqrt(self.lo*ONE), isqrt(self.hi*ONE)+1)
    def near(self, a):
        # Enclosure check only. Exact equalities are established in the note.
        assert self.lo <= a*ONE <= self.hi and self.hi-self.lo < ONE//10**12
    def show(self):
        # Both outward endpoints must round to the same displayed value.
        d = ONE // 10**6
        a, b = ((x+d//2)//d for x in (self.lo,self.hi))
        assert a == b
        return ("-" if a < 0 else "") + f"{abs(a)//10**6}.{abs(a)%10**6:06d}"

def box(a): return a if isinstance(a, Box) else Box(a)

class Jet:
    """Coefficients in powers of counter t."""
    def __init__(self, x):
        self.x = [box(y) for y in x]
        assert self.x
    def __getitem__(self, i): return self.x[i]
    def promote(self, y):
        return y if isinstance(y, Jet) else Jet([y]+[0]*(len(self.x)-1))
    def __add__(self, y):
        return Jet([a+b for a,b in zip(self.x,self.promote(y).x)])
    __radd__ = __add__
    def __neg__(self): return Jet([-a for a in self.x])
    def __sub__(self, y): return self + (-y)
    def __rsub__(self, y): return -self + y
    def __mul__(self, y):
        if not isinstance(y, Jet): return Jet([a*y for a in self.x])
        return Jet([sum(self[k]*y[i-k] for k in range(i+1))
                    for i in range(min(len(self.x),len(y.x)))])
    __rmul__ = __mul__
    def __truediv__(self, y):
        if not isinstance(y, Jet): return Jet([a/y for a in self.x])
        a = []
        for i in range(min(len(self.x),len(y.x))):
            a.append((self[i]-sum(a[k]*y[i-k] for k in range(i)))/y[0])
        return Jet(a)
    def d(self): return Jet([i*a for i,a in enumerate(self.x) if i])

def forward():
    """Taylor solution of the symmetric subspace of R227's coupled model."""
    # z = 2^(-1/3), bracketed without any floating-point operations.
    lo, hi = 0, ONE
    while hi-lo > 1:
        m = (lo+hi)//2
        if 2*m**3 < ONE**3: lo=m
        else: hi=m
    z = Box(lo, hi)
    H = (Box(61349)/60000+z/20).sqrt()
    # Amplitudes, their proper-time speeds, n, b n^(4/3), diagonal
    # and off-diagonal entries of h^(-1), then those of K.
    X = [[v] for v in (1, Box(3)/5, Box(2)/5, Box(2)/5,
                       Box(1)/4, Box(-9)/50, 0, Box(1)/5,
                       Box(1)/2, 3*z/20, 1, 0, H, 0)]
    for i in range(9):
        a,b,c,d,e,f,g,j,n,B,x,y,r,s = map(Jet,X)
        W = a*a+b*b+3*c*c+3*d*d
        D, O = c*c+2*d*d, d*d
        fluid = n+B+n*W/2
        if i == 0:
            energy = fluid+(e*e+f*f+3*g*g+3*j*j+W+3*D)/2
            (energy-3*r*r)[0].near(0)
        rhs = [e, f, g, j, -3*r*e-(1+n)*a, -3*r*f-(1+n)*b,
               -3*r*g-(1+n+x)*c, -3*r*j-(1+n+2*x+2*y)*d,
               -3*r*n, -4*r*B, -2*(r*x+2*s*y), -2*(r*y+s*x+s*y),
               x*D+2*y*O-3*r*r+(fluid-B/3+W)/2, x*O+y*D+y*O-3*r*s]
        for series, value in zip(X,rhs):
            series.append((value/(a*a))[i]/(i+1))
    a,b,c,d = map(Jet,X[:4])
    return b/a, c/a, d/a

def invert(f, g, h):
    """Two classes of directional records, one homogeneous comparison.
    No metric, wave numbers, proper times, amplitudes or constants passed.
    """
    F = f.d().promote(f.d()[0])/f.d()
    def rate(y): return -(y.d().d()-f.d().d()*y.d()/f.d())/y
    u = rate(g)
    two = rate(h)
    u0 = u[0]
    v = (two/u - two[0]/u0)/2
    u = u/u0
    v[0].near(0)
    v[1].near(0)  # Exactly zero from isotropic initial expansion.
    assert v[2].hi < 0
    R = F*F*F*u*u*u
    z = F.d()/F/2+3*u.d()/u/4
    S = (F*z).d()+F*z*z
    J = ((F*v.d()).d()+2*F*z*v.d())/4
    K = F*v.d()*v.d()/4

    def trial(a):
        mass = (S[1]+J[1]*a)/R[1]
        density = S[0]+J[0]*a-mass*R[0]
        def E(b,c):
            P = 1+v*(a+v*(b+v*c))
            U = a+v*(2*b+3*v*c)
            W = 2*b+6*v*c
            return ((S-mass*R*P-density)*P*P
                    + J*P*U + K*(P*W-3*U*U/4))
        Z = E(0,0)
        b = -Z[2]/(E(1,0)[2]-Z[2])
        Y = E(b,0)
        c = -Y[4]/(E(b,1)[4]-Y[4])
        D = E(b,c)
        for i in (0,1,2,4): D[i].near(0)
        return D[3], [a,b,c,mass,density,D[5]]

    q0,q1,q2 = (trial(i)[0] for i in range(3))
    quad = (q2-2*q1+q0)/2
    lin = q1-q0-quad
    root = (lin*lin-4*quad*q0).sqrt()
    answers = []
    for sign in (1,-1):
        a = (-lin+sign*root)/(2*quad)
        e, ans = trial(a)
        e.near(0)
        answers.append(ans)
    # At the true polynomial, the anisotropy source uses both classes.
    # Half of the trace across the two-dimensional eigenspace is used.
    W = Box(0)
    for amp, alpha, beta in ((g[0],u0,Box(0)),(h[0],two[0],2*u0)):
        W += 3*amp*amp*((alpha+beta)/3-(2*alpha-beta)/6)
    gravity = -3*v[2]/W
    return answers, gravity

def further_modes():
    """Independent cubic construction. A finite-field minor certifies rank."""
    axes = [(1,0,0),(0,1,0),(0,0,1)]
    pairs = [(1,1,0),(1,0,1),(0,1,1)]
    extra = [(1,-1,-1),(1,-1,0),(1,-1,1),(1,1,-1)]
    cubics = list(combinations_with_replacement(range(6),3))
    rows = []
    for a,b,c in axes+pairs+extra:
        x = (a*a,b*b,c*c,a*b,a*c,b*c)
        for i in range(6):
            rows.append([sum(x[t[(s+1)%3]]*x[t[(s+2)%3]]
                             for s in range(3) if t[s]==i) for t in cubics])
    # Invertible pivots modulo 1009 give the same lower bound over the rationals.
    p, r = 1009, 0
    for col in range(56):
        for i in range(r,len(rows)):
            if rows[i][col] % p: break
        else: continue
        rows[i], rows[r] = rows[r], rows[i]
        a = pow(rows[r][col],-1,p)
        row = [(z*a)%p for z in rows[r]]
        for i in range(r+1,len(rows)):
            b = rows[i][col]
            rows[i] = [(z-b*w)%p for z,w in zip(rows[i],row)]
        r += 1
    assert r == 55
    print("Ten directions, cubic-gradient rank 55 of 56.")

if __name__ == "__main__":
    print("One-line inversion from nine orders of ratio coefficients")
    print("a b c M B [t^5]E")
    (good,bad), gravity = invert(*forward())
    for row in (good,bad): print(" ".join(v.show() for v in row))
    for i,target in ((0,0),(1,-3),(2,2),(3,1),(5,0)): good[i].near(target)
    (good[4]*2).near(1)
    assert bad[3].hi < 0 and bad[4].hi < 0 and bad[5].lo > 0
    gravity.near(1)
    print("C",gravity.show(),"C*B",(gravity*good[4]).show())
    further_modes()
