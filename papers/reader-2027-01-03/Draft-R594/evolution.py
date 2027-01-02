"""Exact local Cauchy jets for Einstein gravity plus collisionless cold streams.

All quantities are ordinary Taylor polynomials in proper time t and one
spatial coordinate z. Time stepping uses the nonlinear equations throughout.
Python >= 3.11. Run with assertions enabled. No numerical packages needed.
"""
from fractions import Fraction as F
from math import factorial as fact, isqrt
from itertools import product

if not __debug__:
    raise RuntimeError("Assertions required")

I = range(3)
HALF = F(1,2)
KAP = F(1,3)
M = 8  # total metric degree. Highest certified curvature degree M-2.


class Jet:
    """Immutable sparse polynomial. No implicit conversion through float."""
    def __init__(self, x=0):
        if isinstance(x, dict):
            self.c = {ab:q for ab,q in x.items() if q and sum(ab)<=M}
        else:
            self.c = {(0,0): F(x)} if x else {}

    def __add__(self, other):
        if not isinstance(other, Jet):
            other = Jet(other)
        if not self.c:
            return other
        if not other.c:
            return self
        c = dict(self.c)
        for m,q in other.c.items():
            c[m] = c.get(m,0)+q
        return Jet(c)

    __radd__ = __add__

    def __neg__(self):
        return Jet({m:-q for m,q in self.c.items()})

    def __sub__(self, y):
        return self + (-y)

    def __rsub__(self, y):
        return y + (-self)

    def __mul__(self, other):
        if not self.c:
            return self
        if not isinstance(other, Jet):
            return Jet({m:q*other for m,q in self.c.items()}) if other else ZERO
        if not other.c:
            return other
        d = {}
        for (i,j),p in self.c.items():
            for (k,l),q in other.c.items():
                if i+j+k+l<=M:
                    ab = (i+k,j+l)
                    d[ab] = d.get(ab,0)+p*q
        return Jet(d)

    __rmul__ = __mul__

    def dt(self):
        return Jet({(i-1,j):i*q for (i,j),q in self.c.items() if i})

    def dz(self):
        return Jet({(i,j-1):j*q for (i,j),q in self.c.items() if j})

    def step(self, n, k=1):
        # Integrate only the known t^n layer k times.
        return Jet({(i+k,j):q*F(fact(n),fact(n+k))
                    for (i,j),q in self.c.items() if i==n})

    def derivative(self,i,j):
        return self.c.get((i,j),0)*fact(i)*fact(j)

    def vanishes(self, degree):
        return not any(i+j<=degree for i,j in self.c)


ZERO = Jet()


def rsqrt(x, e):
    """Known positive square root e at t=0. Initial value uniform."""
    assert e>0 and x.derivative(0,0)==e*e
    r = x*F(1,e*e)-1
    assert all(i>0 for i,j in r.c)
    ret = term = Jet(F(1,e))
    for n in range(1,M+1):
        term = term*r*F(1-2*n,2*n)
        ret += term
    return ret


def mat(f):
    return [[f(i,j) for j in I] for i in I]


def mul(x,y):
    return mat(lambda i,j: sum(x[i][a]*y[a][j] for a in I))


def tr(x):
    return sum(x[i][i] for i in I)


def volume(h):
    # Inverse via adjugate. D = reciprocal spatial volume factor.
    def minor(i,j):
        a,b = (i+1)%3,(i+2)%3
        c,d = (j+1)%3,(j+2)%3
        return h[a][c]*h[b][d]-h[a][d]*h[b][c]
    adj = mat(lambda i,j: minor(j,i))
    det = sum(h[0][i]*adj[i][0] for i in I)
    D = rsqrt(det,1)
    D2 = D*D
    L = mat(lambda i,j:D2*adj[i][j])
    prod = mul(h,L)
    assert all((prod[i][j]-int(i==j)).vanishes(M) for i,j in product(I,I))
    return L,D


def geometry(h,L):
    # Spatial connection and spatial Ricci for three directions. Only z varies.
    dh = mat(lambda i,j:h[i][j].dz())
    G = [mat(lambda i,j: HALF*(
        (sum(L[a][b]*dh[b][j] for b in I) if i==2 else ZERO)
        +(sum(L[a][b]*dh[b][i] for b in I) if j==2 else ZERO)
        -L[a][2]*dh[i][j])) for a in I]
    g = [sum(G[a][a][i] for a in I) for i in I]
    R = mat(lambda i,j: G[2][i][j].dz()-(g[i].dz() if j==2 else ZERO)
            +sum(g[a]*G[a][i][j] for a in I)
            -sum(G[a][j][b]*G[b][i][a] for a,b in product(I,I)))
    return G,g,R


def matter(L,D,streams):
    rho = ZERO
    S = mat(lambda i,j:ZERO)
    J = [ZERO]*3
    deriv = []
    for m,e,p,w in streams:
        r = [sum(L[i][j]*p[j] for j in I) for i in I]
        e2 = m*m+sum(p[i]*r[i] for i in I)
        u = rsqrt(e2,e)
        E = u*e2
        assert (E*E-e2).vanishes(M)
        rho += D*w*E
        S = mat(lambda i,j:S[i][j]+D*w*u*p[i]*p[j])
        J = [J[i]+D*w*p[i] for i in I]
        # p_x and p_y are uniform, transported unchanged. The total z
        # derivative includes advection of p_z and the gravitational force.
        deriv.append((-E.dz(), -(w*r[2]*u).dz()))
    return rho,S,J,deriv

def evolve(gas,N,s,H,A):
    """Forward Cauchy solver. No response formula enters here."""
    assert 1<=N<=M-3 and all(not A[2][i] for i in I)
    assert all(A[i][j]==A[j][i] for i,j in product(I,I)) and tr(A)==0
    assert all(sum(p[i]*w for m,e,p,w in gas)==0 for i in I)
    for m,e,p,w in gas:
        assert m>=0 and w>0 and e>0 and m*m+sum(x*x for x in p)==e*e
    t = Jet({(1,0):1})
    amp = Jet({(0,N):s*F(1,fact(N))})
    T = mat(lambda i,j:amp*A[i][j])
    h = mat(lambda i,j:int(i==j)+2*t*(T[i][j]+H*int(i==j)))
    rest = ((3*H*H-HALF*tr(mul(T,T)))*F(1,KAP)
            -sum(e*w for m,e,p,w in gas))
    assert rest.derivative(0,0)>0
    states = [(m,e,list(map(Jet,p)),Jet(w)) for m,e,p,w in gas]
    states += [(1,1,[ZERO]*3,rest)]
    for n in range(M-1):
        L,D = volume(h)
        G,g,R = geometry(h,L)
        rho,S,J,deriv = matter(L,D,states)
        K = mat(lambda i,j:HALF*h[i][j].dt())
        B = mul(L,K)
        theta = tr(B)
        Q = mul(K,B)
        f = HALF*(rho-tr(mul(L,S)))
        # Spatial components of the spacetime Ricci equations, +---.
        hdd = mat(lambda i,j:2*(-R[i][j]-theta*K[i][j]+2*Q[i][j]
                                +KAP*(S[i][j]+f*h[i][j])))
        h = mat(lambda i,j:h[i][j]+hdd[i][j].step(n,2))
        states = [(m,e,p[:2]+[p[2]+dp.step(n)],w+dw.step(n))
                  for (m,e,p,w),(dp,dw) in zip(states,deriv)]
    return h,states


def read(h,states):
    """Rebuild the Einstein tensor from the metric, test all ten components."""
    d = M-2
    L,D = volume(h)
    G,g,R = geometry(h,L)
    rho,S,J,_ = matter(L,D,states)
    K = mat(lambda i,j:HALF*h[i][j].dt())
    B = mul(L,K)
    theta = tr(B)
    Q = mul(K,B)
    assert all((h[i][j]-h[j][i]).vanishes(M) for i,j in product(I,I))
    assert (tr(mul(L,R))+theta*theta-tr(mul(B,B))-2*KAP*rho).vanishes(d)
    for j in I:
        flux = (B[2][j].dz()-(theta.dz() if j==2 else ZERO)
                +sum(g[k]*B[k][j] for k in I)
                -sum(G[k][i][j]*B[i][k] for i,k in product(I,I)))
        assert (flux+KAP*J[j]).vanishes(d)
    R00 = -theta.dt()-tr(mul(B,B))
    Rij = mat(lambda i,j:R[i][j]+K[i][j].dt()+theta*K[i][j]-2*Q[i][j])
    scalar = R00-tr(mul(L,Rij))
    assert (R00-HALF*scalar-KAP*rho).vanishes(d)
    geo = mat(lambda i,j:F(1,KAP)*(Rij[i][j]+HALF*h[i][j]*scalar))
    assert all((geo[i][j]-S[i][j]).vanishes(d) for i,j in product(I,I))
    return geo,scalar


def response(gas,s,A,a,i,j):
    """Independent moment prediction for transverse and longitudinal indices."""
    total = F(0)
    for m,e,p,w in gas:
        v = [F(x,e) for x in p]
        q = sum(A[b][c]*v[b]*v[c] for b,c in product(I,I))
        local = (-1)**a*(a+1)*v[i]*v[j]*v[2]**a
        if a:
            local += ((-1)**(a-1)*(v[j]*(i==2)+v[i]*(j==2))
                      *sum(v[2]**l for l in range(a-1,-1,-2)))
        total += s*w*e*q*local
    return total


def tetra(beta):
    return [(1,2,(i,j,k),F(1+beta*i*j*k,2))
            for i,j,k in product([-1,1],repeat=3) if 1+beta*i*j*k]


def pair(m,e,p,w):
    return [(m,e,tuple(sign*x for x in p),w) for sign in (-1,1)]


def test(label,gas,N,s,H,x,y):
    A = [[x,y,0],[y,-x,0],[0,0,0]]
    h,states = evolve(gas,N,s,H,A)
    geo,scalar = read(h,states)
    print(label,'N',N,'moving streams',len(gas))
    nums = 0
    for a in range(N):
        vals = []
        for i in I:
            for j in range(i,3):
                z = geo[i][j].derivative(a+1,N-a)
                pred = response(gas,s,A,a,i,j)
                assert z==pred,(label,i,j,a,z,pred)
                nums += z!=0
                if i<2 and j<2:
                    vals.append(str(z))
        print('a',a,'xx xy yy',*vals)
    print('All',6*N,'mixed entries agree,',nums,'nonzero')
    return N


def main():
    print('Exact nonlinear evolution, metric degree',M,'Einstein equations through',M-2)
    n = 0
    for sign in (1,-1):
        n += test('tetra'+str(sign),tetra(sign),5,F(3,5),1,0,1)
    multi = tetra(F(1,2))+pair(4,5,(1,2,2),F(1,2))
    n += test('two speeds',multi,5,F(-2,5),F(4,3),2,-3)
    # A non-paired, zero-sum triangle with a null doublet.
    multi = [(4,5,(1,2,2),1),(1,2,(1,-1,1),1),(F(5,2),F(9,2),(-2,-1,-3),1)]
    multi += pair(0,3,(2,-2,1),F(1,3))
    n += test('with null streams',multi,3,F(3,4),F(3,2),-2,1)
    print('Four metric evolutions,',6*n,'exact mixed readings, all constraints passed')
    pilot()
    varied()



def weyl2(h):
    """Full 4D contraction at the central event. Initial h spatially flat."""
    K = mat(lambda i,j:HALF*h[i][j].dt())
    U = mat(lambda i,j:K[i][j].derivative(0,0))
    q = mul(U,U)
    def d(k,i,j):
        return K[i][j].derivative(0,1) if k==2 else F(0)
    # Label the time index by 3, space by 0,1,2.
    def R(i,j,k,l):
        if i==j or k==l:
            return F(0)
        if j==3:
            return -R(j,i,k,l)
        if l==3:
            return -R(i,j,l,k)
        if i==3 and k==3:
            return K[j][l].derivative(1,0)-q[j][l]
        if i==3:
            return d(k,l,j)-d(l,k,j)
        if k==3:
            return R(k,l,i,j)
        return U[i][l]*U[k][j]-U[i][k]*U[l][j]
    eta = [-1,-1,-1,1]
    A = range(4)
    ric = [[sum(eta[k]*R(k,i,k,j) for k in A) for j in A] for i in A]
    scalar = sum(eta[k]*ric[k][k] for k in A)
    assert all(ric[i][j]==ric[0][0]*int(i==j) for i,j in product(I,I))
    assert all(ric[i][3]==ric[3][i]==0 for i in I)
    K0 = ric[3][3]-HALF*scalar
    P0 = ric[0][0]+HALF*scalar
    R2 = sum(eta[i]*eta[j]*eta[k]*eta[l]*R(i,j,k,l)**2
             for i,j,k,l in product(A,repeat=4))
    Ric2 = sum(eta[i]*eta[j]*ric[i][j]**2 for i,j in product(A,A))
    return R2-2*Ric2+F(1,3)*scalar**2,K0,P0


def pilot():
    print('Local invariant pilot, N 1')
    A = [[0,1,0],[1,0,0],[0,0,0]]
    for s in (F(3,5),F(-2,7),F(0)):
        for beta in (F(-1),F(-1,2),F(0),F(1,2),F(1)):
            h,states = evolve(tetra(beta),1,s,1,A)
            _,R = read(h,states)
            C2,K0,P0 = weyl2(h)
            assert K0==3 and P0==F(2,3)
            assert C2==-16*s*s
            assert R.derivative(0,0)==-1 and R.derivative(1,0)==F(5,2)
            assert R.derivative(0,2)==2*s*s
            Rtt = R.derivative(2,0)
            box = Rtt+3*R.derivative(1,0)-R.derivative(0,2)
            J = box-C2*F(1,8)+F(77,24)
            assert J==Rtt+F(257,24)==KAP*s*beta
            if s:
                assert 12*J/(4*abs(s))==(1 if s>0 else -1)*beta
            print('s',s,'bias',beta,'C2',C2,'box R',box,'J',J)
    print('Fifteen pilot evolutions, all scalar identities and constraints passed')



def root(x):
    y = F(isqrt(x.numerator),isqrt(x.denominator))
    assert y*y==x
    return y


def decode(K,P,C2,Rdot,Rtt):
    # Inputs are geometric. No stream or preparation parameters supplied.
    H = root(K/3)
    B = Rdot/(3*H)
    X = (B-K+4*P)/(3*P)
    assert 0<X<F(1,3)
    Rbase = -3*HALF*(K+P)*B+K*(-3*K+(17-33*X+27*X*X)*P)
    return X, (Rtt-Rbase)/(P*(1-3*X)*root(X)*root(-C2))


def varied():
    A = [[0,1,0],[1,0,0],[0,0,0]]
    for m,e,c,H,s,beta in [
        (F(1,4), F(7,4), F(3,4), F(4,3), F(-1,6), F(-2,3)),
        (F(11,4), F(13,4), F(1,2), F(6,5), F(2,5), F(-5,8)),
        (F(47,8), F(49,8), F(1,3), F(5,4), F(-1,4), F(1,7))]:
        gas = [(m,e,p,c*w) for _,_,p,w in tetra(beta)]
        h,states = evolve(gas,1,s,H,A)
        _,R = read(h,states)
        C2,K,P = weyl2(h)
        assert R.derivative(0,1)==0
        X,b = decode(K,P,C2,R.derivative(1,0),R.derivative(2,0))
        assert X==1/(e*e) and b==beta*(1 if s>0 else -1)
        print('Metric-only inverse, component speed squared',X,'relative bias',b)


if __name__=='__main__':
    main()
