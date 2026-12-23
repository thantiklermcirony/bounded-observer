"""R61: exact local tests via the target Christoffel symbols. No trajectory simulation."""
from fractions import Fraction as Q
from random import Random

if not __debug__:
    raise RuntimeError("Enable assertions.")
I = range(4)
sign = (-1, 1, 1, 1)
unit = (0, 0, 0, 0)


class Jet:
    """Value and four first partials in target OR normal spacetime coordinates."""
    __slots__ = ("v", "d")

    def __init__(self, value, derivatives=unit):
        self.v, self.d = value, derivatives

    def __add__(self, b):
        if not isinstance(b, Jet):
            return Jet(self.v+b, self.d)
        return Jet(self.v+b.v, tuple(x+y for x, y in zip(self.d, b.d)))

    __radd__ = __add__

    def __neg__(self):
        return Jet(-self.v, tuple(-x for x in self.d))

    def __sub__(self, b):
        return self + (-b)

    def __mul__(self, b):
        if not isinstance(b, Jet):
            return Jet(self.v*b, tuple(x*b for x in self.d))
        return Jet(self.v*b.v, tuple(self.v*y+x*b.v for x,y in zip(self.d,b.d)))

    __rmul__ = __mul__


def target(X):
    """Compute the Levi-Civita symbols directly from the coordinate metric."""
    C,K,M,B = [Jet(X[i],tuple(int(i==r) for r in I)) for i in I]
    a,d = K*B, -K*M
    g = ((1+a*a+d*d,0,a,d), (0,1,0,0), (a,0,1,0), (d,0,0,1))
    inv = ((1,0,-a,-d),(0,1,0,0),(-a,0,1+a*a,a*d),(-d,0,a*d,1+d*d))
    for i in I:
        for j in I:
            u = sum((inv[i][k]*g[k][j] for k in I), Jet(0))
            assert u.v == int(i==j) and u.d == unit

    def dg(i,j,k):
        # d_i g_jk, including first derivatives of that expression
        da = B*K.d[i]+K*B.d[i]
        dd = -M*K.d[i]-K*M.d[i]
        if j==k==0:
            return 2*(a*da+d*dd)
        if {j,k}=={0,2}:
            return da
        if {j,k}=={0,3}:
            return dd
        return Jet(0)

    def gamma(l,i,j):
        return Q(1,2)*sum(inv[l][k]*(dg(i,k,j)+dg(j,k,i)-dg(k,i,j)) for k in I)

    G = [[[gamma(l,i,j) for j in I] for i in I] for l in I]
    # X_h=(1,0,-KB,KM), Y_h=(0,1,0,0). g(X_h,.) extracts component zero.
    H = (1,0,-a.v,-d.v)
    section = sum(H[i]*(G[0][1][1].d[i]-G[0][i][1].d[1]+sum(
        G[0][i][m].v*G[m][1][1].v-G[0][1][m].v*G[m][i][1].v for m in I)) for i in I)
    assert section == -Q(3,4)*(X[2]**2+X[3]**2)
    return G


def shell(X,U,V):
    """Supply the second normal-time derivative using the target wave map."""
    G = target(X)
    for a in I:
        V[0][0][a] = (sum(V[r][r][a] for r in range(1,4))+
                       sum(sign[r]*G[a][i][j].v*U[r][i]*U[r][j]
                           for i in I for j in I for r in I))

    C,K,M,B = [Jet(X[i], tuple(U[r][i] for r in I)) for i in I]
    c,k,m,b = [[Jet(U[l][i],tuple(V[r][l][i] for r in I)) for l in I] for i in I]
    A = [K*u for u in c]
    x = [m[i]+A[i]*B for i in I]
    y = [b[i]-A[i]*M for i in I]
    j = [M*y[i]-B*x[i] for i in I]

    def div(v):
        return sum(sign[i]*v[i].d[i] for i in I)

    def dot(v,w):
        return sum(sign[i]*v[i].v*w[i].v for i in I)

    assert div(j) == div(c)-dot(j,k) == div(k)+dot(j,c) == 0
    assert div([c[i]-K*j[i] for i in I]) == div([k[i]+C*j[i] for i in I]) == 0
    assert div(x)+dot(A,y) == div(y)-dot(A,x) == 0

    def stress(u,v):
        trace = sum(sign[i]*(u[i]*u[i]+v[i]*v[i]) for i in I)
        return [[u[i]*u[l]+v[i]*v[l]-(Q(sign[i],2)*trace if i==l else 0)
                 for l in I] for i in I]

    S,T = stress(c,k),stress(x,y)
    assert S[0][0].v >= 0 and T[0][0].v >= 0
    R = M*M+B*B
    power = []
    for l in I:
        result = 0
        for i in I:
            omega = A[l].d[i]-A[i].d[l]
            assert omega == k[i].v*c[l].v-k[l].v*c[i].v
            assert (R.v*(j[l].d[i]-j[i].d[l])-R.d[i]*j[l].v+R.d[l]*j[i].v
                    == -omega*R.v**2)
            result += sign[i]*j[i].v*omega
        assert result == div([S[i][l] for i in I]) == -div([T[i][l] for i in I])
        power.append(result)
    return div(c),div(k),power[0]


def zeros():
    return [[[Q(0)]*4 for _ in I] for _ in I]


def main():
    # Explicit jet: dC=dt, dK=dx, dM=0, dB=dx at M=1 and K=B=0.
    example = shell([Q(0),Q(0),Q(1),Q(0)],
                    [(1,0,0,0),(0,1,0,1),unit,unit],zeros())
    assert example == (1,0,1)
    print("Local example: box C, box K, power into F =", *example)
    rng = Random(6107)
    def draw():
        return Q(rng.randrange(-7,8),rng.randrange(1,8))
    for dimension in (2,4):
        for _ in range(32):
            X = [draw() for a in I]
            U = [[draw() if i<dimension else Q(0) for a in I] for i in I]
            V = zeros()
            for i in range(dimension):
                for l in range(i,dimension):
                    V[i][l] = V[l][i] = [draw() for a in I]
            got = shell(X,U,V)
            # Flip the whole F doublet, with its derivatives, and recompute.
            flip = (1,1,-1,-1)
            def rev(z):
                return [a*b for a,b in zip(z,flip)]
            again = shell(rev(X),[rev(u) for u in U],[[rev(v) for v in row] for row in V])
            assert got == again
        print(f"{dimension} varying coordinates: 32 rational jets and their sign reversals passed.")
    print("Target curvature, three currents, equations, curl and both stress divergences passed.")
    print("Local algebra only. No evolution, acquisition or gravitational constraints tested.")


if __name__ == "__main__":
    main()
