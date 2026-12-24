"""Exact proper-time series, inverse and failure witnesses. Python standard library."""
from fractions import Fraction as Q
from math import factorial

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

kappa, C, q2 = Q(3,2), Q(1,5), Q(1,96)
mu, B, w1, w2 = Q(1,1000), Q(1,4096), Q(1,20), Q(23,200)
H, h, F, L = Q(607,1920), Q(1,12), Q(1,3), Q(1,4)
G, R0 = 4*(H+h)/3, Q(1,36)-mu/3
extent = Q(1,20000)


class Poly:
    """Exact proper-time series. Each coefficient is the derivative divided by n!."""
    degree=0

    def __init__(self,x):
        self.c=tuple(x) if isinstance(x,(tuple,list)) else (Q(x),)+(Q(0),)*self.degree

    def at(self,n):
        return factorial(n)*self.c[n]

    def __neg__(self):
        return Poly([-x for x in self.c])

    def __add__(self,y):
        if not isinstance(y,Poly):
            return Poly((self.c[0]+y,)+self.c[1:])
        return Poly([a+b for a,b in zip(self.c,y.c)])

    __radd__=__add__

    def __sub__(self,y):
        return self+(-y)

    def __rsub__(self,y):
        return (-self)+y

    def __mul__(self,y):
        if not isinstance(y,Poly):
            return Poly([x*y for x in self.c])
        return Poly([sum(self.c[j]*y.c[n-j] for j in range(n+1))
                     for n in range(self.degree+1)])

    __rmul__=__mul__

    def inv(self):
        z=[1/self.c[0]]
        for n in range(1,self.degree+1):
            z.append(-sum(self.c[j]*z[n-j] for j in range(1,n+1))/self.c[0])
        return Poly(z)

    def __truediv__(self,y):
        return self*y.inv() if isinstance(y,Poly) else self*Q(1,y)

    def derivative(self):
        return Poly([j*self.c[j] for j in range(1,self.degree+1)]+[Q(0)])


def material(s,lam):
    # Only the analytic branch in a neighbourhood of launch is needed.
    a,b=1-s/w1,1-s/w2
    return mu*(1+B*lam*(a*a+b*b-2)), -2*mu*B*lam*(a/w1+b/w2)


def rhs(y,modes,eta,lam):
    # No equation for S or derivative identity is used to generate the data.
    s,a,b,c,ha,hb,hc,f,p=y[:9]
    theta=ha+hb+hc
    invV=(a*b*c).inv()/6
    ia,ib=(a*a).inv()/4,(b*b).inv()/3
    Fq=f*q2
    Y2=q2*(invV/f)*(invV/f)
    K,W,cross=Poly(0),Poly(0),Poly(0)
    for n,(k,v2) in enumerate(modes):
        u,v=y[9+2*n:11+2*n]
        K+=v2*v*v
        W+=v2*k*k*u*u*ib
        cross+=v2*k*k*u*v*ib
    D=eta*ia*W
    dD=2*eta*ia*(cross-(ha+hb)*W)
    energy,ds=material(s,lam)
    load=kappa*(energy+ds)*invV/2
    rho=energy*invV+((1+D)*p*p+f*(Y2+K+W+q2*ia)+C*ia)/2
    constraint=ha*hb+hb*hc+hc*ha-kappa*rho
    assert all(x==0 for x in constraint.c)
    z=[theta,a*ha,b*hb,c*hc,
       kappa*(C+Fq)*ia+load-theta*ha,
       kappa*f*W+load-theta*hb,
       kappa*D*p*p+load-theta*hc,
       -f*p,-theta*p-(p*dD+f*(Y2+K-W-q2*ia)/2)/(1+D)]
    speed=ib*(1-eta*p*p*ia/f)
    for n,(k,v2) in enumerate(modes):
        u,v=y[9+2*n:11+2*n]
        z.extend([v,(p-theta)*v-k*k*speed*u])
    return z


def launch(xi,P):
    # K from the scalar budget at t=0.  The RHS independently checks G_00.
    return (R0+G*xi-P*P)/F


def generate(xi,lam,P,eta,weights,order=5):
    # Per mode divide displacement and velocity by its initial velocity.
    # weights[k] is its share of K, so every operation remains rational.
    assert sum(weights.values())==1 and min(weights.values())>=0
    K=launch(xi,P)
    assert K>=0
    modes=[(k,r*K) for k,r in weights.items()]
    rows=[[Q(x)] for x in [0,1,1,1,H,h,h+xi,F,P]+[0,1]*len(modes)]
    for n in range(order):
        Poly.degree=n
        rates=rhs([Poly(row) for row in rows],modes,eta,lam)
        for row,v in zip(rows,rates):
            assert isinstance(v.c[n],Q)
            row.append(v.c[n]/(n+1))
    return tuple(factorial(n)*v for n,v in enumerate(rows[0]))


zero={0:Q(1)}


def signal(jet,lam):
    """Recover S, S', S'', S''' solely from s[0..5] and the material."""
    Poly.degree=5
    s=Poly([v/factorial(j) for j,v in enumerate(jet[:6])])
    theta=s.derivative()
    inv=Poly(1)
    term=Poly(1)
    for n in range(1,6):
        term=(-s)*term/n
        inv=inv+term
    u,d=material(s,lam)
    value=(theta.derivative()+theta*theta)/kappa-(u+d)*inv/4
    return tuple(value.at(n) for n in range(4))


def matrix(xi,P,K):
    theta=H+2*h+xi
    dP=-theta*P-F*K/2
    E=L*P*P
    dE=2*L*P*(dP-H*P)
    a,b,c,d=F,E,-3*F*P,3*dE+F*q2*P*L*L
    det=a*d-b*c
    assert det==F*P*L*(6*P*P-6*(theta+H)*P-3*(R0+G*xi)+F*q2*L)
    return a,b,c,d,det


def invert(jet):
    # Entry zero is s(0). No data past the fifth derivative may be used.
    assert len(jet)==6 and jet[0]==0
    theta=jet[1]
    xi=theta-H-2*h
    A=L*(C+F*q2)
    lam=(1-4*((jet[2]+theta*theta)/kappa-A)/mu)/(2*B*(1/w1+1/w2))
    s=signal(jet,lam)
    assert s[0]==A
    P=-(s[1]+2*H*A)/(F*q2*L)
    K=launch(xi,P)
    ref=signal(generate(xi,lam,P,0,zero),lam)
    assert s[:2]==ref[:2]
    U=s[2]-ref[2]
    T=s[3]-ref[3]-3*(P-theta-2*h)*U
    a,b,c,d,det=matrix(xi,P,K)
    if not det or not U:
        return None
    W2=(d*U-b*T)/det
    etaW2=(a*T-c*U)/det
    return xi,lam,P,K,W2,etaW2/W2


def test(xi,lam,P,eta,weights):
    K=launch(xi,P)
    expected=2*K*sum(k*k*v for k,v in weights.items())/3
    jet=generate(xi,lam,P,eta,weights)
    assert invert(jet)==(xi,lam,P,K,expected,eta)
    base=signal(generate(xi,lam,P,0,zero),lam)
    v=signal(jet,lam)
    theta=jet[1]
    a,b,c,d,det=matrix(xi,P,K)
    assert det<0
    assert v[2]-base[2]==(a+b*eta)*expected
    assert v[3]-base[3]==3*(P-theta-2*h)*(v[2]-base[2])+(c+d*eta)*expected


def difference(xi,P,x,y,order=6):
    # x,y are (eta, weights). Find the first order in s that distinguishes them.
    jets=[generate(xi,Q(1,2),P,*z,order) for z in (x,y)]
    diffs=[v-u for u,v in zip(*jets)]
    for j,v in enumerate(diffs):
        if v:
            return j,v
    return None,Q(0)


def main():
    assert R0-G*extent>Q(27,1000)
    assert R0+G*extent<Q(1,36)
    assert 2*H+2*h-extent>Q(79,100)
    assert F*q2*L<3*Q(27,1000)
    print("Exact rational Taylor replay. Hamiltonian residual checked at every RHS order.")
    spectra=[{0:Q(5,18),2:Q(11,18),19:Q(2,18)},
             {1:Q(3,5),7:Q(2,5)},
             {10*n:Q(r,4096) for n,r in enumerate([924,1584,990,440,132,24,2])},
             {0:1-Q(1,10**7),107:Q(1,10**7)}]
    trials=0
    for n,weights in enumerate(spectra):
        for m,xi in enumerate([-extent,Q(0),extent]):
            for j,P in enumerate([Q(1,10000),Q(3,20),Q(33,200)]):
                eta=[Q(0),Q(11,7),Q(12)][(n+m+j)%3]
                lam=[Q(0),Q(1,2),Q(1)][(n+m+2*j)%3]
                test(xi,lam,P,eta,weights)
                trials+=1
    print(trials,"launches inverted from s derivatives 1 through 5, no spectrum supplied")

    P=Q(3,20)
    xi=Q(0)
    K=launch(xi,P)
    jet=generate(xi,1,P,12,spectra[0])
    print("Example s derivatives",*(f"{float(x):.12g}" for x in jet[1:]))
    print("Recovered xi, lambda, P, K, W'', eta",*invert(jet))

    def twins(P,fraction=Q(1,2)):
        v=fraction*F/(F+12*L*P*P)
        return (0,{0:1-fraction,1:fraction}),(12,{0:1-v,1:v})

    # Keep the first four observations fixed and vary the fifth.
    for m in (1,10**3,10**6):
        frac=Q(1,2*m)
        a,b=twins(P,frac)
        n,gap=difference(xi,P,a,b)
        det=matrix(xi,P,K)[-1]
        assert n==5 and gap==12*kappa*det*(2*K*frac/3)/(F+12*L*P*P)
        print(f"eta=0 vs 12, first four equal, energy fraction {frac}, fifth gap {float(gap):.8e}")

    assert difference(xi,P,(0,zero),(12,zero),7)[0] is None
    assert invert(generate(xi,1,P,12,zero)) is None
    print("Only k=0, eta invisible through order 7 (identical equations)")

    n,gap=difference(xi,Q(0),*twins(Q(0)))
    assert n==6
    print(f"P=0, eta=0 vs 12, five equal, sixth gap {float(gap):.8e}")

    a,b=(5,{1:Q(15,16),3:Q(1,16)}),(5,{0:Q(10,16),2:Q(6,16)})
    n,gap=difference(xi,P,a,b,8)
    assert n==8
    print(f"Different spectra matched through order 7, eighth gap {float(gap):.8e}")

    P=Q(1,10000)
    xi=(6*P**2-6*(2*H+2*h)*P-3*R0+F*q2*L)/(6*P+3*G)
    K=launch(xi,P)
    assert h+xi>0 and K>0 and xi < -extent
    assert matrix(xi,P,K)[-1]==0
    a,b=twins(P)
    n,gap=difference(xi,P,a,b)
    assert n==6
    print("Outside the shift interval, all rates positive, P=1/10000, determinant zero")
    print("xi",xi,"K",K)
    print(f"eta=0 vs 12, five equal, sixth gap {float(gap):.8e}")
    print("PASS")


if __name__=="__main__":
    main()
