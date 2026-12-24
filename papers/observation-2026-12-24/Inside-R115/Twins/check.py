"""Controlled launches with shared elastic matter. Exact rational arithmetic."""
from fractions import Fraction as Q
from math import factorial

if not __debug__:
    raise RuntimeError("Enable assertions")

kap, C, q2, mu = Q(3,2), Q(1,5), Q(1,96), Q(1,1000)
A, B, F = Q(1,4), Q(1,3), Q(1,3)  # A here denotes a^-2 at launch
ha, hb = Q(607,1920), Q(1,12)
Z = F*q2*A


class Poly:
    """Ordinary Taylor series in proper time, truncated to degree n."""
    n = 0

    def __init__(self, seq):
        data = list(seq) if isinstance(seq, (tuple,list)) else [Q(seq)]
        self.a = (data+[Q(0)]*(self.n+1))[:self.n+1]

    def __add__(self, other):
        other = as_poly(other)
        return Poly([a+b for a,b in zip(self.a,other.a)])

    __radd__ = __add__

    def __neg__(self):
        return Poly([-x for x in self.a])

    def __sub__(self, other):
        return self+(-other)

    def __rsub__(self, other):
        return -self+other

    def __mul__(self, other):
        if not isinstance(other,Poly):
            return Poly([x*other for x in self.a])
        return Poly([sum(self.a[i]*other.a[j-i] for i in range(j+1))
                     for j in range(self.n+1)])

    __rmul__ = __mul__

    def inv(self):
        p = [1/self.a[0]]
        for j in range(1,self.n+1):
            p.append(-p[0]*sum(self.a[i]*p[j-i] for i in range(1,j+1)))
        return Poly(p)

    def __truediv__(self, other):
        return self*(other.inv() if isinstance(other,Poly) else 1/Q(other))

    def dot(self):
        return Poly([j*x for j,x in enumerate(self.a) if j])

    def at(self,n):
        return self.a[n]*factorial(n)


def as_poly(z):
    return z if isinstance(z,Poly) else Poly(z)


def evaluate(z,c):
    out = Poly(0)
    for b in reversed(c):
        out = out*z+b
    return out


def exp0(z):
    assert z.a[0] == 0
    return evaluate(z,[Q(1,factorial(j)) for j in range(Poly.n+1)])


def trans(y):
    total=sum(y)
    return [total-x for x in y]


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def material(x,V,correction):
    # Density per coordinate cell and gradient in the three log stretches.
    a,b,c=x
    u=mu*(1-a/8+b/9-c/5+a*b+b*c/2+a*c/4+a*b*c+b*b*b/3)
    du=[mu*(-Q(1,8)+b+c/4+b*c),
        mu*(Q(1,9)+a+c/2+a*c+b*b),
        mu*(-Q(1,5)+b/2+a/4+a*b)]
    if correction:
        y,z,l,m=correction
        dy,dz=b-evaluate(a,y),c-evaluate(a,z)
        by=l*dy+m*dz
        bz=m*dy
        da=-by*evaluate(a,[j*y[j] for j in range(1,len(y))])
        da-=bz*evaluate(a,[j*z[j] for j in range(1,len(z))])
        potential=l*dy*dy/2+m*dy*dz
        u+=potential/V
        du=[p+(g-potential)/V for p,g in zip(du,[da,by,bz])]
    return u,[(u+sum(du)-2*p)/(2*V) for p in du]


def budget(P,xi):
    return (Q(247,9000)+4*(ha+hb)*xi/3-P*P)/F


def fields(x,h,states,eta,modes):
    a,b,_=x
    f,m,*waves=states
    L,ib,V=A*exp0(-2*a),B*exp0(-2*b),6*exp0(sum(x))
    K,W=Poly(0),Poly(0)
    for (z,weight),u,v in zip(modes.items(),waves[::2],waves[1::2]):
        K+=weight*v*v
        W+=weight*z*ib*u*u
    D=eta*L*W
    p=m/(1+D)
    theta=sum(h)
    Y2= q2*(V*f).inv()*(V*f).inv()
    rhs=[-p*f,-theta*m-f*(Y2+K-W-q2*L)/2]
    for z,u,v in zip(modes,waves[::2],waves[1::2]):
        rhs += [v,(p-theta)*v-z*ib*(1-eta*L*p*p/f)*u]
    rho=(p*m+f*(K+W+Y2+q2*L)+C*L)/2
    return [(C+f*q2)*L,f*W,D*p*p],rhs,rho,V


def initial(P,modes):
    return [[F],[P]]+[[Q(j)] for z in modes for j in (0,1)]


def step(rows,rhs,n):
    assert len(rows)==len(rhs)
    for row,v in zip(rows,rhs):
        assert isinstance(v.a[n],Q)
        row.append(v.a[n]/(n+1))


def launch(P,xi,eta,modes,correction=None):
    assert min(modes.values())>=0 and sum(modes.values())==budget(P,xi)
    rows=[[Q(0)] for _ in range(3)]+[[ha],[hb],[hb+xi]]+initial(P,modes)
    for n in range(7):
        Poly.n=n
        y=[Poly(w) for w in rows]
        x,h=y[:3],y[3:6]
        T,rhs,rho,V=fields(x,h,y[6:],eta,modes)
        u,M=material(x,V,correction)
        constraint=h[0]*h[1]+h[1]*h[2]+h[2]*h[0]-kap*(rho+u/V)
        assert not any(constraint.a)
        step(rows,h+[kap*(t+m)-sum(h)*v for t,m,v in zip(T,M,h)]+rhs,n)
    Poly.n=7
    return [Poly(y) for y in rows[:3]]


def rates(x):
    return [t.dot() for t in x]


def observed(x):
    H=rates(x)
    return [(v.dot()+sum(H)*v)/kap for v in H]


def reference(x,P,modes):
    # Formal driven field solution on one measured geometry.
    data=[row.a[:] for row in x]
    rows=initial(P,modes)
    for n in range(6):
        Poly.n=n
        y=[Poly(row) for row in data]
        h=[Poly([j*r[j] for j in range(1,len(r))]) for r in data]
        _,rhs,_,_=fields(y,h,[Poly(v) for v in rows],0,modes)
        step(rows,rhs,n)
    Poly.n=7
    return fields(x,rates(x),[Poly(y) for y in rows],0,modes)[0]


def projected(x,y,T,U):
    V=6*exp0(sum(x))
    V2=6*exp0(sum(y))
    g=[V*V*a for a in trans(T)]
    f=[V2*V2*a for a in trans(U)]
    return (dot(rates(x),[a-b for a,b in zip(f,g)])-
            dot([a-b for a,b in zip(y,x)],rates(g)))/(V*V)


def deltas(x,y):
    assert all(a.a[:4]==b.a[:4] for a,b in zip(x,y))
    out=[a-b for a,b in zip(observed(y),observed(x))]
    theta=sum(rates(x)).a[0]
    X=out[1].at(2)/F
    assert out[1].at(3)==-3*(theta+2*hb)*F*X
    return out,theta,X


def moving(x,y):
    d,theta,X=deltas(x,y)
    assert X
    c,a=d[2].at(2),d[0].at(3)
    if not c:
        assert not a
        return X,0,None,None
    P=Z*c/a
    eta=c/(X*A*P*P)
    K=-P*(d[2].at(3)/(3*c)-P+3*theta+2*hb+2*ha)/F
    return X,eta,P,K


def coefficients(x,K):
    H = rates(x)
    theta=sum(H).a[0]
    oa,ob,oc=trans(H)
    p=-F*K/2
    p2=-3*theta*p+Z*(theta-ha)
    a4,c4=Z*p/4,p*p
    a5=Z*((p2/2-p*(theta+2*hb+2*ha))/5-ha*p/2)
    c5=p*p2-p*p*(theta+2*hb+2*ha)
    D4=oa.at(0)*a4+oc.at(0)*c4
    D5=oa.at(1)*a4+oc.at(1)*c4+oa.at(0)*a5+oc.at(0)*c5
    slope=ob.at(1)/ob.at(0)-theta-3*hb
    return D4,D5,slope


def stopped(x,y):
    d,theta,X=deltas(x,y)
    assert X and not d[2].at(2) and not d[0].at(3)
    K=budget(Q(0),theta-ha-2*hb)
    r=X/(2*B)
    S=reference(x,Q(0),{0:K})
    T=reference(y,Q(0),{0:K-r,1:r})
    leftover=projected(x,y,observed(x),observed(y))-projected(x,y,S,T)
    assert not any(leftover.a[:4])
    D4,D5,slope=coefficients(x,K)
    assert D5-slope*D4 < Q("-.0001")
    eta=2*(leftover.a[5]-slope*leftover.a[4])/(A*X*(D5-slope*D4))
    dM2=r-3*(leftover.a[4]-eta*A*X*D4/2)/(F*B*B*(theta-hb))
    return eta,dM2



def graph(x,i):
    row=[Q(0)]
    for n in range(1,7):
        diff=x[i].a[n]-evaluate(x[0],row).a[n]
        row.append(diff/ha**n)
    return row


def same(x,y,n):
    return all(a.a[:n+1]==b.a[:n+1] for a,b in zip(x,y))


def moment(modes,n):
    return sum(w*z**n for z,w in modes.items())


def run():
    num=0
    for xi in [Q(-1,20000),Q(0),Q(1,20000)]:
        for P in [Q(0),Q(3,20)]:
            K=budget(P,xi)
            one={1:K/2,4:K/2}
            two={0:K/3,1:K/3,16:K/3}
            d1=moment(two,1)-moment(one,1)
            d2=moment(two,2)-moment(one,2)
            for eta in [0,Q(3,7),12]:
                x,y=[launch(P,xi,eta,modes) for modes in (one,two)]
                assert same(x,y,3) and not same(x,y,4)
                if not eta:
                    plain=y
                if P:
                    result=(2*B*d1,eta,P,K) if eta else (2*B*d1,0,None,None)
                    assert moving(x,y)==result
                    if eta:
                        assert same(plain,y,3) and not same(plain,y,4)
                else:
                    assert same(plain,y,5)
                    assert stopped(x,y)==(eta,d2)
                    assert stopped(y,x)==(eta,-d2)
                num+=1
    print("Coupled pairs checked, exact Hamiltonian tests through degree 6:",num)
    print("Moving: X, eta and (eta > 0) P,K recovered. Orders 3 vs 4 checked.")
    print("Stopped: eta and signed moment difference recovered in both orders.")

    # Pivot certificate with conservative bounds, including all DEC launches.
    # Absolute bounds on p, p2 and material terms.
    lo,hi=Q(27,2000),Q(14,1000)
    t=ha+2*hb+Q(1,20000)
    assert lo < F*budget(Q(0),-Q(1,20000))/2
    assert F*budget(Q(0),Q(1,20000))/2 < hi
    assert 3*(ha+2*hb-Q(1,20000)) > Q("1.44") and hb-2*ha < Q("-.54")
    assert 2*hb-Q(1,20000)>Q(".16") and 2*hb+Q(1,20000)<Q(".17")
    assert ha+hb-Q(1,20000)>Q(".39")
    assert (C+F*q2)*A+Q(2,3000)<Q(".052")
    assert kap*2*Q(".052")/Q(".39")<=Q(".4")
    assert t+3*hb+kap*(Q(".001")/Q(".16")+Q(".052")/Q(".39")) < Q("1.1")
    assert Z*hi/4 < Q(".0000031")
    assert Z*(((3*t*hi+Z*(t-ha))/2+hi*(t+2*hb+2*ha))/5+ha*hi/2)<Q(".00001")
    assert Q(".39")*lo**2*Q("1.58")-Q(".17")*(Q(".00001")+Q("1.1")*Q(".0000031"))>Q(".0001")
    print("Stopped pivot bound I5-rho*I4 < -1/10000 checked.")

    xi=P=Q(0)
    K=budget(P,xi)
    one={0:K}
    two={0:K/3,1:K/3,4:K/3}
    x,y=[launch(P,xi,0,modes) for modes in (one,two)]
    X=2*B*moment(two,1)
    D4=coefficients(x,K)[0]
    eta=Q(1,100)
    tau=eta*A*X*D4/(8*F*B*B*(ha+hb))
    alt={0:K/3+3*tau,1:K/3-4*tau,4:K/3+tau}
    assert min(alt.values())>0 and moment(alt,1)==moment(two,1)
    p=-F*K/2
    vec=[eta*A*X*Z*p/8,-4*F*B*B*tau,eta*A*X*p*p/2]
    grad=[-36*z for z in trans(vec)]
    assert dot(grad,[ha,hb,hb])==0
    dx=kap*F*X/24
    correction=graph(x,1),graph(x,2),grad[1]/dx,grad[2]/dx
    x2,y2=[launch(P,xi,eta,modes,correction) for modes in (one,alt)]
    assert same(x,x2,7) and same(y,y2,6) and not same(y,y2,7)
    assert stopped(x,y)==(0,moment(two,2))
    assert stopped(x2,y2)==(eta,moment(alt,2))
    print("Same two metric jets through order 6, unequal at 7, eta=0 vs",eta)
    print("Transfer tau =",tau)
    print("PASS")


if __name__=="__main__":
    run()
