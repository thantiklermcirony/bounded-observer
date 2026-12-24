"""R115 Shear. Standalone exact arithmetic in proper time. Python standard library."""
from fractions import Fraction as Q
from math import factorial

if not __debug__:
    raise RuntimeError("Enable assertions")

kap,C,q2=Q(3,2),Q(1,5),Q(1,96)
mu,L,B,F=Q(1,1000),Q(1,4),Q(1,3),Q(1,3)
ha,hb=Q(607,1920),Q(1,12)
A=(C+q2*F)*L
Z=q2*F*L


class J:
    """Ordinary Taylor coefficients through the current order."""
    degree=0
    def __init__(self,c):
        self.c=tuple(c) if isinstance(c,(tuple,list)) else (Q(c),)+(Q(0),)*self.degree
        assert len(self.c)==self.degree+1

    def __add__(self,b):
        if not isinstance(b,J):
            return J([self.c[0]+b,*self.c[1:]])
        return J([x+y for x,y in zip(self.c,b.c)])

    __radd__=__add__

    def __neg__(self):
        return J([-x for x in self.c])

    def __sub__(self,b):
        return self+(-b)

    def __rsub__(self,b):
        return -self+b

    def __mul__(self,b):
        if not isinstance(b,J):
            return J([x*b for x in self.c])
        return J([sum(self.c[i]*b.c[j-i] for i in range(j+1)) for j in range(self.degree+1)])

    __rmul__=__mul__

    def inv(self):
        z=[Q(1)/self.c[0]]
        for n in range(1,self.degree+1):
            z.append(-z[0]*sum(self.c[i]*z[n-i] for i in range(1,n+1)))
        return J(z)

    def __truediv__(self,b):
        return self*b.inv() if isinstance(b,J) else self*(Q(1)/b)

    def deriv(self):
        return J([(i+1)*x for i,x in enumerate(self.c[1:])]+[Q(0)])


def poly(s,coeff):
    out=J(0)
    for v in reversed(coeff):
        out=out*s+v
    return out


def exp0(s):
    assert not s.c[0]
    return poly(s,[Q(1,factorial(i)) for i in range(J.degree+1)])


def budget(xi,P):
    return (Q(247,9000)+4*(ha+hb)*xi/3-P*P)/F


def fields(modes,states,ia,ib,f):
    K,W,cross=J(0),J(0),J(0)
    for (z,w),x,y in zip(modes.items(),states[::2],states[1::2]):
        K+=w*y*y
        W+=w*z*ib*x*x
        cross+=w*z*ib*x*y
    return K,W,cross,(C+q2*f)*ia


def step(rows,rhs,n):
    assert len(rows)==len(rhs)
    for row,r in zip(rows,rhs):
        assert isinstance(r.c[n],Q)
        row.append(r.c[n]/(n+1))


def initial(P,xi,modes):
    assert sum(modes.values())==budget(xi,P)
    assert min(modes)>=0 and min(modes.values())>=0
    return [[Q(v)] for v in [0,0,L,B,Q(1,6),ha,hb,hb+xi,F,P]+[0,1]*len(modes)]


def generate(P,xi,eta,modes,law,order):
    """Full forward system with direct P evolution, unknown polynomial energy."""
    assert law[0]==mu
    rows=initial(P,xi,modes)
    law_s=[(j+1)*c for j,c in enumerate(law[1:])]
    for n in range(order):
        J.degree=n
        s,h,ia,ib,r,a,b,c,f,p,*waves=[J(z) for z in rows]
        theta=a+b+c
        K,W,cross,source=fields(modes,waves,ia,ib,f)
        D=eta*ia*W
        dD=2*eta*ia*(cross-(a+b)*W)
        u=poly(s,law)
        force=kap*r*(u+poly(s,law_s))/2
        y2=q2*(r/f)*(r/f)
        rho=r*u+((1+D)*p*p+f*(y2+K+W+q2*ia)+C*ia)/2
        assert not any((a*b+b*c+c*a-kap*rho).c)
        rhs=[theta,a,-2*a*ia,-2*b*ib,-theta*r,
             kap*source+force-theta*a,kap*f*W+force-theta*b,
             kap*D*p*p+force-theta*c,-p*f,
             -theta*p-(p*dD+f*(y2+K-W-q2*ia)/2)/(1+D)]
        for z,x,y in zip(modes,waves[::2],waves[1::2]):
            rhs.extend([y,(p-theta)*y-z*ib*(1-eta*ia*p*p/f)*x])
        step(rows,rhs,n)
    return rows[0],rows[1]


def channel(data):
    s,h=data
    assert len(s)==len(h)
    J.degree=len(s)-1
    theta,a=J(s).deriv(),J(h).deriv()
    diff=3*a-theta
    return ((diff.deriv()+theta*diff)/kap).c[:-2]


def driven(data,P,eta,modes,end,energy=False):
    """Evolve only the hidden coordinates with observed s,h, no material input."""
    sr,hr=data
    rows=[[Q(v)] for v in [hb-ha,B,F,P,mu]+[0,1]*len(modes)]
    for n in range(end+1):
        J.degree=n
        s,h=J(sr[:n+1]),J(hr[:n+1])
        theta,a=[J([(j+1)*x for j,x in enumerate(v[1:n+2])]) for v in (sr,hr)]
        ap=J([(j+1)*(j+2)*x for j,x in enumerate(hr[2:n+3])])
        ia,r=L*exp0(-2*h),exp0(-s)/6
        delta,ib,f,m,u,*waves=[J(z) for z in rows]
        b=a+delta
        K,W,_,source=fields(modes,waves,ia,ib,f)
        D=eta*ia*W
        p=m/(1+D)
        tracefree=2*source-(f+eta*p*p*ia)*W
        y2=q2*(r/f)*(r/f)
        if energy:
            c=theta-a-b
            scalar=((1+D)*p*p+f*(y2+K+W+q2*ia)+C*ia)/2
            assert not any((u-((a*b+b*c+c*a)/kap-scalar)/r).c)
            assert channel((sr[:n+3],hr[:n+3]))==tracefree.c
            J.degree=n
        if n==end:
            return tracefree.c,u.c
        rhs=[kap*(f*W-source)-theta*delta,-2*b*ib,-f*p,
             -theta*m-f*(y2+K-W-q2*ia)/2,
             theta*(2*((ap+theta*a)/kap-source)/r-u)]
        for z,x,y in zip(modes,waves[::2],waves[1::2]):
            rhs.extend([y,(p-theta)*y-z*ib*(1-eta*ia*p*p/f)*x])
        step(rows,rhs,n)


def leading(P,theta,K):
    E=P*P*L
    dp=-theta*P-F*K/2
    c,d=-3*P*F,6*L*P*(dp-ha*P)-2*F*q2*P*L*L
    det=F*d-E*c
    assert det==F*P*L*(6*P*(P-theta-ha)-3*(P*P+F*K)-2*Z)
    return E,c,d,det


def zero_factor(theta,K):
    p=-F*K/2
    return Z*Z*(theta-ha)/5-p*Z*(15*theta-7*hb+8*ha)/10+p*p*(3*theta+2*ha-hb)


def infer(data):
    """Input restricted to the two observed jets. No law, wave numbers or weights."""
    s,h=data
    theta=s[1]
    xi=theta-ha-2*hb
    obs=channel(data)
    assert obs[0]==2*A
    P=-(obs[1]/2+2*ha*A)/Z
    K=budget(xi,P)
    ref=driven(data,P,0,{0:K},3)[0]
    U=2*(ref[2]-obs[2])
    if not U:
        return None
    if P>0:
        E,c,d,det=leading(P,theta,K)
        assert det<0
        T=6*(ref[3]-obs[3])-3*(P-theta-2*hb)*U
        Wpp=(d*U-E*T)/det
        eta=(F*T-c*U)/(det*Wpp)
        return xi,P,eta,[K,Wpp/(2*B)]
    assert P==0
    M1=U/(2*B*F)
    ref=driven(data,P,0,{M1/K:K},5)[0]
    y4,y5=obs[4]-ref[4],obs[5]-ref[5]
    p=-F*K/2
    factor=zero_factor(theta,K)
    assert factor>0
    eta=(y5+(theta+3*hb)*y4)/(L*B*M1*factor)
    m2=M1*M1/K+3*(y4-eta*L*B*M1*p*(Z/2-p))/(F*B*B)
    return xi,P,eta,[K,M1,m2]


def moment(modes,m):
    return sum(w*z**m for z,w in modes.items())


def solve(rows,b):
    rows=[list(map(Q,r))+[Q(y)] for r,y in zip(rows,b)]
    for j in range(len(b)):
        i=next((i for i in range(j,len(b)) if rows[i][j]),None)
        if i is None:
            return None
        rows[i],rows[j]=rows[j],rows[i]
        rows[j]=[x/rows[j][j] for x in rows[j]]
        for i in range(len(b)):
            if i!=j:
                rows[i]=[x-rows[i][j]*y for x,y in zip(rows[i],rows[j])]
    return [row[-1] for row in rows]


def spectrum(nodes,mom):
    return dict(zip(nodes,solve([[z**j for z in nodes] for j in range(len(mom))],mom)))


def recover(data):
    xi,P,eta,mom=infer(data)
    obs=channel(data)
    speed=(1-eta*P*P*L/F)*B
    if len(mom)==3 and mom[2]*mom[0]==mom[1]**2:
        return {mom[1]/mom[0]:mom[0]}
    for j in range(len(mom),len(obs)//2+1):
        nodes=[n*n for n in range(j+1)]
        proxy=spectrum(nodes,mom+[0])
        compare=driven(data,P,eta,proxy,2*j)[0]
        assert compare[:2*j]==obs[:2*j]
        factor=-(F+eta*P*P*L)*B*2**(2*j-1)*(-speed)**(j-1)
        mom.append((obs[2*j]-compare[2*j])*factorial(2*j)/factor)
        if j%2:
            continue
        r=j//2
        gram=[mom[i:i+r+1] for i in range(r+1)]
        if solve(gram,[0]*(r+1)) is not None:
            continue
        p=solve([x[:r] for x in gram[:r]],[-x[r] for x in gram[:r]])+[Q(1)]
        # Integer wave numbers on a 2pi torus in these tests.
        bound=abs(next(x for x in p if x))
        assert bound.denominator==1
        nodes=[z*z for z in range(bound.numerator+1) if sum(a*z**(2*i) for i,a in enumerate(p))==0]
        assert len(nodes)==r
        modes=spectrum(nodes,mom[:r])
        assert all(w>0 for w in modes.values())
        return modes
    raise AssertionError("Need higher derivatives")


law=[mu,-mu/100,mu/200]
Pstar=Q(3,20)


def truncated(data,n):
    return tuple(x[:n+1] for x in data)


def verify(P,xi,eta,weights,law,order=None):
    K=budget(xi,P)
    modes={z:v*K for z,v in weights.items()}
    jet=generate(P,xi,eta,modes,law,order or (5 if P else 7))
    assert infer(truncated(jet,5 if P else 7))==(xi,P,eta,
        [moment(modes,j) for j in range(2 if P else 3)])
    end=len(jet[0])-3
    coeff=driven(jet,P,eta,modes,end,True)[1]
    J.degree=end
    assert coeff==poly(J(jet[0][:end+1]),law).c
    if order:
        assert recover(jet)==modes
    return jet


def twins():
    theta=ha+2*hb
    K=budget(0,Pstar)
    E,c,d,det=leading(Pstar,theta,K)
    y=Q(1,2)
    z=y*F/(F+12*E)
    a=verify(Pstar,0,0,{0:1-y,1:y},law)
    b=verify(Pstar,0,12,{0:1-z,1:z},law)
    assert truncated(a,4)==truncated(b,4)
    gap=6*(channel(b)[3]-channel(a)[3])
    assert gap==-12*det*2*B*K*y/(F+12*E)>0
    print("P=3/20 twins eta=0,12. Both histories equal through order 4.")
    print("  moving fractions",y,z,"; J''' gap",gap)
    K=budget(0,0)
    p=-F*K/2
    W2=B*K
    f=-12*L*W2*p*(Z/2-p)/(F*B*B*K)
    d=-2*6*12*Z*L*W2*p/(20*theta**4)
    assert 0<f<1
    a=verify(0,0,0,{1:Q(1)},law,7)
    b=verify(0,0,12,{0:3*f/4,1:1-f,4:f/4},law+[0,0,d])
    assert truncated(a,6)==truncated(b,6)
    gap=channel(b)[5]-channel(a)[5]
    assert gap==12*L*W2*zero_factor(theta,K)>0
    print("P=0 twins eta=0,12. Both histories equal through order 6.")
    print("  fraction redistributed",f,"; extra u_5",d,"; [t^5]J gap",gap)


def run():
    print("Exact rational Bianchi I check. Time series use ordinary coefficients.")
    count=0
    for P in [Pstar,Q(1,10000),Q(0)]:
        for xi in [Q(-1,20000),Q(0),Q(1,20000)]:
            for eta in [Q(0),Q(11,7),Q(12)]:
                verify(P,xi,eta,{1:Q(1,3),9:Q(2,3)},law+[mu/137,-mu/347])
                count+=1
    print(count,"two-channel inversions recovered initial conditions, eta, early moments and energy")
    P,xi=Q(1,10000),Q(-147500267,2877330000)
    K=budget(xi,P)
    det=leading(P,ha+2*hb+xi,K)[-1]
    assert det+3*F*P*L*Z==0
    for eta in [0,12]:
        verify(P,xi,eta,{0:Q(1,3),4:Q(2,3)},[mu])
    print("R114 singular volume pivot 0, shear determinant",det)
    twins()
    for P,eta,wt in [(Pstar,12,{0:Q(1,7),1:Q(2,7),9:Q(4,7)}),
                     (0,Q(11,7),{4:Q(2,9),25:Q(7,9)})]:
        order=4*len(wt)+2
        verify(P,Q(1,20000),eta,wt,law,order)
        print("Order",order,"recovered eta",eta,"and all squared wave numbers",sorted(wt))
    K=budget(0,Pstar)
    jets=[generate(Pstar,0,eta,{0:K},law,10) for eta in (0,12)]
    assert jets[0]==jets[1] and infer(jets[0]) is None
    print("Zero spatial gradient control. No eta separation through order 10.")
    print("PASS")


if __name__=="__main__":
    run()
