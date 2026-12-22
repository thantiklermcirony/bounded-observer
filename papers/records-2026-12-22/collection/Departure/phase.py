"""Rational checks for a scalar on a radiation and baryon background.
Run with assertions enabled. No numerical quadrature of fast oscillations."""
from fractions import Fraction as Q
from math import factorial

Y, m, kmax = 10600, 10**11, 30
A, C0, C1, rad = Q('.00080594'), Q('.00033'), Q('.00035'), Q('1.3e-7')
E = Q('6e-7')      # eta / t^(3/2)
J = Q('5e-6')      # homogeneous energy error
D = 1-3*E/2
a = Q('.9999')
K = 260             # K(t)*t
U = Q('5.3e-5')     # K(t)*eta/sqrt(t)
L = Q('1.02e-11')   # K(t)*eta^2/t^2


def budget():
    assert sum(Q(10**j,factorial(j)) for j in range(17)) > Y
    assert (A+2*C1+rad*Y)*Y**3 < (a*m*E)**2 and 1-3*E**2>a*a
    assert 1/((1-Q(16,3)*E)*(1-Q('2.36')*E))-1<J
    assert (1-Q(16,3)*E)/(1+Q('2.36')*E)>1-J
    assert (1+J)/(1-J)<Q('1.000006')**2
    assert (1+J+A/C0)/(1-J)<Q('1.87')**2
    assert kmax**2/(C0*Y*(1-J)) < K
    assert kmax**4*Y/(C0*(1-J)*(a*m)**2)<U*U
    assert (kmax*Y)**2/(a*m)**2<L
    assert 3+Q('1.5')*E*(3+Q('1.5')*E)/D < Q('3.001')
    print('Homogeneous phase: relative energy error < 5e-6 on 1 <= y <= 10600.')
    # Unit input. Bootstrap V<=2.3, |L_phase|<=18+8K.
    v, l = Q('2.3'), 2100
    assert 18+8*K<l and 3+6*v<17 and 17+K*v<620
    assert 18+24*v+6*8<122 and 122+(4*v+8)*K<4700
    assert 1+Q('1.87')*2/3<Q('2.25')
    assert 1+3+6+3*Q('2.25')<17 and Q('1.87')**2*Q('2.25')<8
    ev=E*620/(2*D)+(L+12*E**2)*l/(2*D)
    assert ev<Q('.0002') and 1+3*v+ev < 8
    assert 2*620/D + (U+10*E)*l/(2*D) < 1300
    # Integrate by parts with lambda=eta^2/(2D^2).
    la=Q('1.81e-13')
    assert E**2/(2*D**2)<la
    assert 2*(3+Q('1.5')*E+Q('3.001'))<Q('12.1')
    vh=la*(Q('15.1')*620+4700)+(L+12*E**2)*l/(2*D)
    vd=la*620*Q('2.87')+Q('3.74')*vh
    assert vd<Q('7e-8')
    print('Same history V: error < 7e-8 t per unit input, t=y/10600.')
    # Density. q = g eta / D^2.
    q0=Q('.501')
    assert 1/(2*D**2)<q0
    assert 3*(1+Q('1.5')*E)+3+Q('1.5')*E+2*Q('3.001')<Q('12.1')
    slow=q0*E*(2*17+Q(2,3)*(122+Q('12.1')*17))
    assert slow<Q('.000077')
    # q K times the polynomial 7-12f is integrated by parts.
    la_k=Q('5.2e-12')
    assert L/(2*D**3)<la_k
    assert 2+3*E+3*Q('3.001')<Q('11.1')
    assert 6+3*(3+Q('1.5')*E)/D < Q('15.1')
    poly=Q('2.05')*la_k*(2*v+(Q('11.1')*v+8)/2)
    drive=2*q0*U*(1+Q('.0002')+Q('15.1')*E*v)
    ends=2*q0*U*v
    # Use one endpoint when f_i=1. Both are charged in the general bound.
    assert poly<Q('3e-10') and drive<Q('.000054') and ends<Q('.000123')
    # Remaining density terms.
    tail=la_k*(2*l+Q('8.1')*l+1300)
    tail+=Q('4.5')*la/4*(2*l+(Q('18.1')*l+1300)/2)
    tail+=Q('22.5')/4*E**2*l/(2*D)
    assert tail<Q('2e-7')
    memory=10*(K+9)*Q('7e-8')
    initial=Q('9.1e-7')
    assert 1/D-1<initial
    total=slow+poly+drive+ends+tail+memory+initial
    assert total<Q('.00045')
    extra=Q('1.5')*(18*E+8*U)
    assert total+extra<Q('.0011')
    assert Q(3,Y)<Q('.017')**2 and total+extra*Q('.017')<Q('.00046')
    print('L_phase error < 0.00045. Contrast error < 0.0011, below 0.00046 at y<=3.')
    # Alternative smooth background, same potentials.
    assert (1-Q('2.51e-6'))**2<1-J and (1+Q('2.51e-6'))**2>1+J
    assert (1+Q('2.51e-6'))/(1-Q('2.51e-6'))-1<Q('5.1e-6')
    assert Q('2.25')*Q('5.1e-6')<Q('1.15e-5')
    assert Q('1.15e-5')+Q('7e-8')<Q('1.16e-5')
    assert Q('1.87')**2*(Q('1.15e-5')+Q('2.25')*J)<Q('8e-5')
    assert Q('2.5')**2/(A+C1*(1+J)*3+rad*9)>3300
    assert (Q('.00046')+3*Q('1.15e-5'))/3300+Q('8e-5')<Q('8.1e-5')
    print('Smooth H, same potentials: V error < 1.16e-5.')
    print('Smooth H, 2.5<=b<=30, y<=3: contrast error / K < 8.1e-5 per unit input.')

    # Constraint residuals, keeping the exact H in the forcing.
    assert Q('1.5')*(Q('.0011')+17*J/(1-J))<Q('.0018')
    assert Q('1.5')*(Q('.00046')/3300+(Q(17,3300)+8)*J/(1-J))<Q('.000061')
    osc=Q('1.5')*q0*E*(2*v+Q(2,3)*(Q('12.01')*v+8))
    cross=3*E**2/(4*D)*(2*l+(Q('15.1')*l+1300)/2)
    mom=Q('1.5')*(Q('7e-8')+10*Q('2.25')*J/(1-J))
    assert osc<Q('1.4e-5') and cross<Q('6e-9')
    assert Q('1.25')*Q('1.87')**2<Q('4.38')
    assert osc+cross+mom < Q('.00019')
    print('Einstein source residuals: scaled density < 0.0018, cumulative momentum < 0.00019.')



class Poly(dict):
    """Integer coefficients by monomial. Each key is the sorted list of factors."""
    def __add__(self, other):
        out=Poly(self)
        for m,c in other.items():
            out[m]=out.get(m,0)+c
            if out[m]==0:
                del out[m]
        return out

    def __neg__(self):
        return Poly((m,-c) for m,c in self.items())

    def __sub__(self, other):
        return self+(-other)

    def __mul__(self, other):
        if isinstance(other,int):
            other=Poly({'':other})
        out=Poly()
        for m,c in self.items():
            for n,d in other.items():
                mn=''.join(sorted(m+n))
                out[mn]=out.get(mn,0)+c*d
                if out[mn]==0:
                    del out[mn]
        return out

    __rmul__=__mul__


def polynomial():
    # Independent indeterminates, including k2=k^2. Subscript d is a proper-time derivative.
    H,v,s,w,k2,q,p,F,Be,U=(Poly({x:1}) for x in 'HvswkqpFBU')
    j=v*v+s*s
    Hd=-Be*H*H-v*v
    vd=-3*H*v-s*w
    sd=w*v
    wd=-s*v
    vdd=-3*Hd*v-3*H*vd-(w*w-s*s)*v
    Pd=H*(U-F)+v*q
    qd=p+v*F
    pd=-3*H*p-(k2+w*w-s*s)*q+3*v*Pd-s*w*F
    # L=a/d, V=c/d and script A (the driving term) = T/(H^2 d).
    d=w*j+3*v*s*H
    a=2*w*(v*p-vd*q)
    c=H*(v*w*q-s*p)
    dd=wd*j+w*(2*v*vd+2*s*sd)+3*(vd*s*H+v*sd*H+v*s*Hd)
    ad=2*wd*(v*p-vd*q)+2*w*(vd*p+v*pd-vdd*q-vd*qd)
    cd=Hd*(v*w*q-s*p)+H*((vd*w+v*wd)*q+v*w*qd-sd*p-s*pd)
    T=3*H*H*U*d-(k2+3*Be*H*H)*c
    assert 2*w*H*d*q == 2*w*v*c+s*H*a
    assert 2*H*d*p == H*v*a+2*vd*c
    assert 2*d*(v*p+s*w*q) == j*a-6*v*v*c
    assert 2*w*H*d*v*q == 2*w*v*v*c+v*s*H*a
    # Clear denominators H^2 w d^2 and 2 H^2 w d^2 in the two rows of (2).
    assert H*w*(ad*d-a*dd) == 2*w*w*v*v*T+v*s*H*(3*w*v*v-w*k2-3*v*s*H)*a
    assert 2*w*H*(cd*d-c*dd) == (2*w*(H*H*d*d*F+Hd*c*d-v*s*H*T)
                                    +s*s*H*H*(k2-j-3*v*v)*a)
    print('Both regular evolution laws, inverses, energy and momentum agree as polynomials.')


def identity(i):
    # Direct rational differentiation of both regular variables. No division by v.
    H=Q(7,5)
    v,s = [(1,0),(0,1),(-1,1),(1,-1),(0,-1),(-1,0),(1,1)][i]
    v,s=Q(v),Q(s)
    w=Q(20+i)
    k=Q(2*i+1,3)
    F=Q(1-i,7)
    q,p=Q(i+1,13),Q(i-5,11)
    Be,U=Q(2,7),Q(i-1,9)
    j=v*v+s*s
    f,g=v*v/j,v*s/j
    R,K=j/H**2,k*k/H**2
    B=Be+R*f
    vd=-3*H*v-s*w
    sd=w*v
    wd=-s*v
    Hd=-B*H**2
    jd=-6*H*v*v
    vdd=-3*Hd*v-3*H*vd-(w*w-s*s)*v
    Pd=H*(U-F)+v*q
    qd=p+v*F
    pd=-3*H*p-(k*k+w*w-s*s)*q+3*v*Pd-s*w*F
    e=H/w
    d=1+3*g*e
    gd=(vd*s+v*sd-g*jd)/j
    dd=3*(gd*e+g*(Hd-e*wd)/w)
    x=2*(v*p-vd*q)/(j*d)
    z=H*(v*q-s*p/w)/(j*d)
    xd=2*(vd*p+v*pd-vdd*q-vd*qd)/(j*d)-x*(jd/j+dd/d)
    zd=H*(vd*q+v*qd-(sd*p+s*pd)/w+s*p*wd/w**2)/(j*d)+z*(Hd/H-jd/j-dd/d)
    force=3*U-(K+3*Be)*z
    assert q==v*z/H+s*x/(2*w)
    assert p==v*x/2+vd*z/H
    assert xd/H==2*f*force/d+(3*R*f-K-3*R*g*e)*g*e*x/d
    assert zd/H==F-B*z-g*e*force/d+e*e*(1-f)*(K-R-3*R*f)*x/(2*d)
    assert (v*p+s*w*q)*2/j==x-6*f*z
    assert Pd/H+F==U+R*f*z+R*g*e*x/2


def seed():
    # Nominal Chapter 34 parameters, seed contrast and potential per unit loading.
    c=Q('.00033987793462')
    rd=Q('147.76460497')
    g=Q('2.4729027417213614e-5')*(rd/Q('2997.92458'))**2
    # Rational enclosure from a checked cube, for the displayed rounded value of R.
    lo=Q('.259551220183')
    hi=lo+Q('1e-12')
    assert lo**3<Q(4,11)**4<hi**3
    print('Seed per unit label perturbation. n, b, density, P_i; V_i=0.')
    for n in [7905,15810,31622,94867]:
        b2=Q(1,10**7)*n*(n+2)
        rows=[]
        for root in (lo,hi):
            r=g*(1+Q(7,8)*root*Q('3.044'))
            j=3*c*Y+4*r*Y**2
            density=2*b2/(2*b2+3*j)
            P=-j/(2*b2+3*j)
            assert density/3-P==Q(1,3)
            rows.append('%6d   %10.6f    %.7f    %.7f'%(n,float(b2)**.5,float(density),float(P)))
        assert rows[0]==rows[1]
        print(rows[0])


if __name__=='__main__':
    budget()
    polynomial()
    for i in range(7):
        identity(i)
    print('Rational derivative checks at seven states, including both turns, agree.')
    seed()
