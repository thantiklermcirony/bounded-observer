"""R114 Precision. Exact rational propagation through a clipped inverse."""
from fractions import Fraction as Q
from math import comb

if not __debug__:
    raise RuntimeError("Enable assertions")

kappa = Q(3,2)
H, h, F, L = Q(607,1920), Q(1,12), Q(1,3), Q(1,4)
C, q = Q(1,5), Q(1,96)   # q means q^2 in the paper
w1, w2, B, mu = Q(1,20), Q(23,200), Q(1,4096), Q(1,1000)
S, J = 1/w1+1/w2, 1/w1**2+1/w2**2
R0, G = Q(247,9000), 4*(H+h)/3
xi_max = Q(1,20000)
theta0 = H+2*h
A = (C+F*q)*L
pmin, pmax = Q(1,10), Q(1,6)
Xmax, Zmax, Umax = Q(408), Q(4896), Q(170)
pivot_min = Q(1,100)

# Each pair holds a magnitude bound on BOTH values and a difference bound.
class Pair:
    def __init__(self,m,e=0):
        self.m, self.e = Q(m), Q(e)
        assert self.m >= 0 and self.e >= 0

    def __neg__(self):
        return self

    def __add__(self,v):
        v = pair(v)
        return Pair(self.m+v.m,self.e+v.e)

    __radd__ = __add__

    def __sub__(self,v):
        return self+v

    __rsub__ = __sub__

    def __mul__(self,v):
        v = pair(v)
        return Pair(self.m*v.m,self.m*v.e+self.e*v.m)

    __rmul__ = __mul__

    def __truediv__(self,v):
        return self*(1/Q(v))


def pair(v):
    return v if isinstance(v, Pair) else Pair(abs(v))


def project(x,lo,hi):
    if isinstance(x, Pair):
        return Pair(max(abs(lo),abs(hi)), x.e)
    return min(hi,max(lo,x))


def quotient(n,d,bound,lo):
    # y = n/d, clipped to [0,bound]. Use |n_hat - d_hat*y|/d_hat.
    if isinstance(n, Pair):
        return Pair(bound, (n.e+bound*d.e)/lo)
    assert d >= lo
    return project(n/d,0,bound)


def reference(theta, P, R, g):
    g0,g1,g2,g3 = g
    s2 = kappa*(A+g0) - theta*theta
    Kf = R-P*P
    dp = -theta*P-Kf/2
    ddp = -s2*P-theta*dp+P*Kf/2-(P-theta)*(Kf+F*q*L)-F*q*H*L
    df = -F*P
    ddf = F*(P*P-dp)
    dddf = F*(-P*P*P+3*P*dp-ddp)
    dl = -2*H*L
    da = (C+F*q)*dl+q*df*L
    s3 = kappa*(da+g1*theta)-2*theta*s2
    dh = kappa*(A+g0/3)-theta*H
    ddh = kappa*(da+g1*theta/3)-s2*H-theta*dh
    ddl = -2*(dh*L+H*dl)
    dddl = -2*(ddh*L+2*dh*dl+H*ddl)
    dda = (C+F*q)*ddl+q*(2*df*dl+ddf*L)
    ddda = (C+F*q)*dddl+q*(3*df*ddl+3*ddf*dl+dddf*L)
    s4 = kappa*(dda+g2*theta*theta+g1*s2)-2*(s2*s2+theta*s3)
    s5 = kappa*(ddda+g3*theta*theta*theta+3*g2*theta*s2+g1*s3)-2*(3*s2*s3+theta*s4)
    return s2,s3,s4,s5


def fluid(lam):
    # Derivatives in s of g=mu/4 * exp(-s) * (1+lambda*B*polynomial).
    b = [1-2*B*S*lam, 2*B*(J-S)*lam, 2*B*J*lam]
    return [mu/4*sum((-1)**(j-i)*comb(j,i)*b[i] for i in range(min(j+1,3)))
            for j in range(4)]


def decode(data,xmin):
    t,s2,s3,s4,s5 = data
    theta = project(t,theta0-xi_max,theta0+xi_max)
    xi = project(theta-theta0,-xi_max,xi_max)
    lam = project((1-4*((s2+theta*theta)/kappa-A)/mu)/(2*B*S),0,1)
    g = fluid(lam)
    P = project(-((s3+2*theta*s2)/kappa-theta*g[1]+2*H*A)/(F*q*L),pmin,pmax)
    R = R0+G*xi
    K = (R-P*P)/F
    _,_,r4,r5 = reference(theta,P,R,g)
    U = project((s4-r4)/kappa,0,Umax)
    pivot = P*L*(6*P*(theta+H-P)+3*R-F*q*L)
    Z = quotient(-(s5-r5)/kappa-(5*theta+6*h)*U,pivot,Zmax,pivot_min)
    X = project((U-P*P*L*Z)/F,xmin,Xmax)
    eta = quotient(Z,X,12,xmin)
    return xi,lam,P,K,U,pivot,Z,X,eta


def upper(x, digits=4):
    if not x:
        return "0"
    e=0
    while x < 1:
        e-=1
        x*=10
    while x >= 10:
        e+=1
        x/=10
    m = -((-x.numerator*10**digits)//x.denominator)
    return f"{m//10**digits}.{m%10**digits:0{digits}d}e{e}"


def prove(errors,xmin):
    assert max(errors) <= Q("1e-18")
    # True magnitudes of s2 and s3 via the reference equations.
    g = fluid(Pair(1))
    t = Pair(theta0+xi_max)
    s2,s3,r4,r5 = reference(t,Pair(pmax),Pair(R0+G*xi_max),g)
    # s4 and s5 enter only sums; their sizes do not contribute to errors.
    a4 = r4.m+kappa*Umax
    a5 = r5.m+kappa*((5*t.m+6*h)*Umax+Q(".04")*Zmax)
    data = [Pair(v+e,e) for v,e in zip([t.m,s2.m,s3.m,a4,a5],errors)]
    result = decode(data,xmin)
    for label,x in zip("xi lambda P K U pivot Z X eta".split(), result):
        print(f"  {label} <= {upper(x.e)}")
    return result[-1].e


def ranges():
    assert theta0-xi_max+H > Q(".79")
    assert R0-G*xi_max > Q(".027") and R0+G*xi_max < Q(1,36)
    assert pmin*L*(6*pmin*(Q(".79")-pmax)+3*Q(".027")-F*q*L) > pivot_min
    assert pmax*L*(6*pmax*(theta0+xi_max+H)+3*Q(1,36)) < Q(".04")
    assert Q(2,3)*107**2*(Q(1,36)-pmin**2)/F < Xmax
    assert 12*Xmax == Zmax and (F+12*pmax**2*L)*Xmax == Umax


def history():
    # Independent restatement of the History interpolation error and chain rule.
    from math import factorial, prod
    R,b,n = Q(1,1712),Q(1,200),24
    cap = Q("2.23")
    delta = Q("1e-10")/2**252
    E = cap/(1-b)*Q(1,66)**n
    E += 3*w2*w2*delta*(100*n/R)**3*Q((3*n)**(n-1),factorial(n-1))
    er = [E*comb(i+3,3)*factorial(i)/(b*R)**i for i in range(5)]
    assert max(er)<Q("6e-19")
    # Error in each term of s^(j)(0) from absolute first partial derivatives.
    M = [Q(2)]+[cap*factorial(i)/R**i+1 for i in range(1,5)]
    polynomials = [
        [(1,-1,0,0,0,0)],
        [(-1,-3,1,0,0,0)],
        [(3,-5,2,0,0,0),(-1,-4,0,1,0,0)],
        [(-15,-7,3,0,0,0),(10,-6,1,1,0,0),(-1,-5,0,0,1,0)],
        [(105,-9,4,0,0,0),(-105,-8,2,1,0,0),(10,-7,0,2,0,0),
         (15,-7,1,0,1,0),(-1,-6,0,0,0,1)]]
    bounds = [Q(s) for s in ("2e-44","9e-39","8e-33","8e-27","9e-21")]
    for terms,eps in zip(polynomials,bounds):
        total=0
        for c,*powers in terms:
            total += abs(c)*prod(x**j for x,j in zip(M,powers))*sum(
                abs(j)*e/x for x,j,e in zip(M,powers,er))
        assert total < eps
    return bounds


def witnesses(errors):
    # Field equations in the sibling chapter generate data independently.
    from pathlib import Path
    from runpy import run_path
    generate = run_path(str(Path(__file__).resolve().parents[1]/"Replay"/"check.py"))["generate"]
    P = Q(3,20)
    xi, lam = Q(0), Q(1,2)
    K = (R0-P*P)/F
    rows=[]
    for eta in (0,12):
        fraction = F/(2*(F+eta*P*P*L))
        weights={0:1-fraction, 10:fraction}
        X=Q(2,3)*100*fraction*K
        jet=generate(xi,lam,P,Q(eta),weights)[1:6]
        rows.append(jet)
        assert X>Q(".4")
        values=decode(jet,Q(".1"))
        assert values[:4]==(xi,lam,P,K) and values[-3:]==(eta*X,X,eta)
        ref = generate(xi,lam,P,0,{0:Q(1)})[2:6]
        assert ref == reference(theta0,P,R0,fluid(lam))
        for j in range(32):
            noisy = [x+(-1 if j&(1<<i) else 1)*eps for i,(x,eps) in enumerate(zip(jet,errors))]
            assert abs(decode(noisy,Q(".1"))[-1]-eta)<Q("8e-18")
        print("  eta",eta,"X",X,"exact recovery and 32 perturbed corners passed")
    assert rows[0][:4] == rows[1][:4]
    gap = rows[1][4]-rows[0][4]
    assert abs(gap)>Q(".18")
    print("  common first four derivatives, fifth difference",gap)


if __name__ == "__main__":
    ranges()
    print("Absolute error bounds, all five derivatives within 1e-18")
    assert prove([Q("1e-18")]*5,Q(".1")) < Q("5e-8")
    print("Absolute error bounds, individual History estimates")
    errors = history()
    assert prove(errors,Q(".1")) < Q("8e-18")
    print("Two full-field witnesses")
    witnesses(errors)
    print("PASS")
