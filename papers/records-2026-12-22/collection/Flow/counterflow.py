"""Offline checks for Counterflow.md. Standard Python 3.11+, assertions enabled.
Use physical energy and squared wavenumber divided by Y^2 throughout the tables.
"""
from decimal import Decimal as D, getcontext
from fractions import Fraction as Q

getcontext().prec = 65
Y = 10600
ruler = Q("147.76460497")
scale = (ruler / Q("2997.92458"))**2
C = Q(".00033987793462")
B = Q(".02237")*scale
G = Q("2.4729027417213614e-5")*scale
# Checked rational rounding of the thermal factor for this illustrative input.
root = Q(".259551220183")
assert root**3 < Q(4,11)**4 < (root+Q("1e-12"))**3
N = G*Q(7,8)*root*Q("3.044")
Mp, Mc, Rp, Rn = B*Y, (C-B)*Y, G*Y**2, N*Y**2
wp, wc, wn = Mp+4*Rp/3, Mc, 4*Rn/3
W = wp+wc+wn
E0 = Mp+Mc+Rp+Rn
H2 = Q(".00080594")/Y**2 + E0
b2 = Q(15810*15812,10**7)


def dec(x):
    return D(x.numerator)/D(x.denominator)


def fluid(M,R,P):
    """Solve flux=(M gamma + 4R gamma^(2/3)/3) v by monotone bisection."""
    M,R=dec(M),dec(R)
    def at(v):
        g=1/(1-v*v).sqrt()
        h=(2*g.ln()/3).exp()
        return (M*g+4*R*h/3)*v, M*g+R*(4*h-1/h**2)/3
    lo,hi=D(-1),D(1)
    for _ in range(195):
        v=(lo+hi)/2
        if at(v)[0]<P:
            lo=v
        else:
            hi=v
    j,rho=at(v)
    assert abs(j-P)<D("1e-46")
    assert rho>=M+R and rho>=abs(j)
    if not M:
        # Sharp weighted Holder inequality at the maximizing multiplier.
        assert abs(rho-v*j-R*((2*(1-v*v).ln()/3).exp()))<D("1e-55")
    return v,j,rho


def hopf():
    print("Homogeneous exact data on S^3. Label loads and conformal factor all one.")
    print("eps     v_plasma      v_cold        v_nu        (D-D0)/D0      /eps^2")
    coeff=(wp+wc/4+(wp-wc/2)**2/wn)/(2*E0)
    print("Quadratic prediction for last column =",f"{dec(coeff):.10f}")
    for t in ("1e-5","0.01","0.5","2","10"):
        e=D(t)
        p=dec(wp)*e
        c=-dec(wc)*e/2
        vals=[fluid(Mp,Rp,p),fluid(Mc,0,c),fluid(0,Rn,-p-c)]
        assert abs(sum(row[1] for row in vals))<D("1e-45")
        vp,vc,vn=[row[0] for row in vals]
        shift=sum(row[2] for row in vals)/dec(E0)-1
        assert shift>0 and all(abs(x)<1 for x in (vp,vc,vn))
        if t=="1e-5":
            assert abs(shift/e**2-dec(coeff))<D("1e-9")
        print(f"{t:5} {vp:12.8f} {vc:13.8f} {vn:13.8f} {shift:16.9e} {shift/e**2:13.9f}")


def angular():
    # z=cos(angle with a unit Hopf vector). Average z^(2j) = 1/(2j+1).
    from math import comb
    def avg(n):
        return sum(comb(n,k)*(-Q(1,3))**(n-k)/(2*k+1) for k in range(n+1))
    assert avg(0)==1 and avg(1)==0 and avg(2)==Q(4,45)
    def moment(n,e):
        return sum(comb(n,k)*e**k*avg(k) for k in range(n+1))
    print("Pure quadrupole Theta proportional to 1+eps*(z^2-1/3).")
    print("eps      (angular fourth moment - 1)/eps^2   limit 8/45")
    for e in (Q("1e-6"), Q("0.1"), Q("1"), Q("-1")):
        c3,c4=moment(3,e),moment(4,e)
        assert c3>0 and c4**3>c3**4
        shift=dec(c4)*(-4*dec(c3).ln()/3).exp()-1
        if e==Q("1e-6"):
            assert abs(shift/dec(e)**2-dec(Q(8,45)))<D("1e-7")
        print(f"{str(float(e)):6} {shift/dec(e)**2:26.10f}")


def harmonics():
    print("n=15810, b =", f"{dec(b2).sqrt():.9f}",
          "W_p,W_c,W_n in units of Y^2 =",*(f"{dec(t):.8f}" for t in (wp,wc,wn)))
    # Compensated 2 by 2 kinetic matrix without normalization by E0.
    aa=wp+wp**2/wn
    ab=wp*wc/wn
    bb=wc+wc**2/wn
    assert aa*bb-ab**2==wp*wc*W/wn
    print("Minimum (D-D0)/D0 at quadratic order per unit relative speed squared",
          f"{dec(wp*wc/(wp+wc)/(2*E0)):.9f}")
    print("Unit columns. P, v_nu, quadratic shift of mean(H)^2 / D0.")
    print("For common speed only, H is spatially varying.")
    b,H=dec(b2).sqrt(),dec(H2).sqrt()
    a,c,r=map(dec,(wp,wc,wn))
    j=3*dec(W)
    for i,name in enumerate(("ad","vp","vc","common","ep","ec","quad")):
        ad,vp,vc,v,ep,ec,q=[D(int(i==k)) for k in range(7)]
        en=-(a*ep+c*ec)/r
        vn=-(a*vp+c*vc)/r
        var=-j*v/(2*b)
        assert abs(a*(v+vp)+c*(v+vc)+r*(v+vn)+2*b*var/3)<D("1e-55")
        load=[3*(ad+e) for e in (ep,ec,en)]
        p=(3*sum(u*f for u,f in zip((a,c,r),load))-6*H*var)/(4*b*b+6*j)
        P=-2*p
        assert abs(P+3*j*(ad+H*v/b)/(2*b*b+3*j))<D("1e-55")
        dp,dc,dn=[f-6*p for f in load]
        kin=(a*(vp+v)**2+c*(vc+v)**2+r*(vn+v)**2)/2
        cost=(2*(dec(Rp)*dp**2+dec(Rn)*dn**2)/9+2*dec(Rn)*q**2+
              kin-4*b*b*p**2/3-var**2)
        if name in ("vp","vc","ep","ec","quad"):
            assert abs(P)<D("1e-55") and cost>0
            P=D(0)
        print(f"{name:7} {P+0:15.9f} {vn+v+0:15.9f} {cost/dec(E0):17.10f}")


def phase():
    # Ratios exact for s=v and for s=0. J=v^2+s^2.
    for v,s in [(Q(2),Q(0)),(Q(1),Q(1)),(Q(1),Q(-1))]:
        H,w=Q(3,7),Q(11)
        q,delta=Q(-7,8),Q(3,11)
        j=v*v+s*s
        f,g=v*v/j,v*s/j
        eta=H/w
        p=(j*delta/2-s*w*q)/v
        vc=2*H*v*q/j
        L=(delta+3*vc)/(1+3*g*eta)
        V=H*(v*q-s*p/w)/(j*(1+3*g*eta))
        assert 2*f*V+g*eta*L==vc
        if not s:
            assert 2*V==vc
        else:
            assert V==vc-g*eta*L
    print("Phase flux and delay identities agree at a crossing and both midpoints.")
    print("Constant physical loading phase cap for one strictly positive sine lobe, proper frequency k=bY.")
    # pi k/(2m sqrt(1-x^2)), x=sqrt(3 M_c)/m. Use an upper bound on pi.
    x2=3*Mc*Y**2/10**22
    assert 1/(1-x2)<(1+Q("1e-12"))**2
    for b in (Q("2.5"),Q(5),Q(10),Q(30)):
        cap=Q("3.141592654")*b*Y*(1+Q("1e-12"))/(2*10**11)
        print(f"b={float(b):4.1f}  speed < {dec(cap):.15e}")


if __name__=="__main__":
    hopf()
    angular()
    harmonics()
    phase()
