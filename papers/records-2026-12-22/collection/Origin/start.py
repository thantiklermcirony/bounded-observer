"""Integer and rational certificates for Start.md. Python standard library.

No sampling of the high-frequency history. Each parameter block controls *all*
start times and harmonic degrees inside it by the inequalities in the paper.
"""
from fractions import Fraction as F
from math import isqrt

m = 10**11
A,C,w = F('.00080594'),F('.00034124'),F('1e-7')
Ymin = 10600
p0 = F('.46647')



def block_params(lo,hi,jmin,jmax,x,w0,a0,a1,dmax,sw):
    jmin,jmax,x,w0,a0,a1,dmax = map(F,(jmin,jmax,x,w0,a0,a1,dmax))
    u0 = F((30*hi)**2,m*m)
    ux0 = u0*900/(3*C*hi)
    assert (A+C*jmax*hi**3) < (m*x)**2
    assert 1-3*x*x > w0*w0
    eta=x/w0
    DM=1-F(3,2)*eta
    floor=DM-F(9,4)*eta**2
    assert floor>0 and 1/floor<jmax
    assert 3*F(3,4)*C/(m*m)<F('1e-21')
    drift=6*(F(27,8)+F(9,8)*eta)*(18*A+C*jmax*hi**3/3)/(floor*w0*w0*m*m)
    assert (1-F('1e-21'))*(1-drift)/(1+F(3,2)*eta)>jmin
    assert A/(C*jmin*Ymin**3)<F('3e-12')
    # Q oscillator
    change=u0+6*x+6*x*x
    assert 1-change>a0*a0 and 1+change<a1*a1
    assert F('1.4')>4/F('2.99')
    zerr = (F('1.96')*x+F('4.5')*x*x+u0/2+max(a1-1,1-a0)**2/2)/a0
    zlo,zhi=1-zerr,1+zerr
    assert zlo>0
    omega_err=(F('1.51')*x+(u0+F('5.25')*x*x)/(2*w0))/(DM*a0)
    # Transfer
    assert 900**2*hi < dmax*dmax*(2*m*w0*DM)**2*C*jmin
    l=1/(2*w0*w0*DM*DM)
    L=8+3*eta+3*eta*(3+F(3,2)*eta)/DM
    B=L+4+dmax+F(8,3)
    r=2*dmax+l*u0*(F(5,2)+B/2)+2*l*ux0/jmin
    beta=l*(2+B/(3-dmax))
    gamma=2*l/(jmin*(2-dmax))
    assert r < F('.1')
    mlo=F('.46643')*(1-2*dmax)*(1-2*r)/(1-r)
    mhi=F('.46650')/(1-2*dmax)/(1-r)
    leak=zhi*(3*beta*x+gamma*2*dmax*w0*DM*jmax)/(1-2*r)
    theta=omega_err+leak
    # F relative floor scale multiplier squared and U relative growing multiplier squared.
    e=1+F('3e-12')
    fmin = zlo*(1-2*dmax)**2/e
    fmax = zhi/(1-2*dmax)**2
    gmin = (mlo/p0)**2/zhi
    gmax = (mhi/p0)**2*e/zlo
    # theta error if all ratios admitted. F/G dominance improves it for the early slabs.
    s0=F(1) if lo<10**6 else F(sw)
    assert s0==1 or (3*m)**2*(A+C)*fmax < (s0*8*w*lo**3*p0)**2*gmin
    coeff = min(1,2*s0)*theta
    low = min(fmin,gmin)*(1-coeff)
    high = max(fmax,gmax)*(1+coeff+theta**2)
    ini=(zlo/jmax,zhi/jmin)
    # uniform shape in k0<=12 irrespective of start
    q=F(12,30)**2
    eps=q*u0/(2*a0*a0)
    a=2*dmax*q
    mint=l*q*u0*(1+L/4)
    mu=mint/(1-mint)
    B0=3*x*zhi*l*(2+(L+4+F(8,3))/3)
    S0=1+omega_err+B0
    dlim=a*w0*DM/(F("2.99")*zlo)
    ratio=1+F("3e-12")
    Hratio=F(isqrt(((ratio*jmax/jmin)*10**16)//1)+1,10**8)
    assert Hratio**2>ratio*jmax/jmin
    Babs=6*zhi*Hratio/(w0*DM)+4*l*x*zhi
    E2=2*l*zhi*a*w0*DM*jmax/jmin
    dr=eps*omega_err+q*u0/(2*w0*DM*a0)
    loss=a+(Babs+E2)*dlim
    diff=(dr+Babs*mu+eps*B0+E2*(1+mu)+loss*S0)/(1-loss)
    hfrac=3*m*F('.034')*zhi/(4*lo**3)*(1+mu)/F('.46643')
    assert loss<1 and mint<1
    terr=diff
    perr=diff+mu*(S0+diff)+hfrac
    assert terr < perr < 1
    assert (1-perr)**2/(1+eps)>F('.988')**2
    assert (1+perr)**2*(1+eps)<F('1.012')**2
    err = perr + eps*(1+perr)
    assert err<F('.012')
    assert low>0
    return low,high,low/ini[1],high/ini[0],err

configs=[
(10600,10**5,'.99998','1.00002','.000006','.99999999','.99998','1.00002','.00008','1'),
(10**5,10**6,'.9997','1.0003','.000185','.9999999','.99944','1.00056','.00025','1'),
(10**6,10**7,'.99','1.01','.0059','.99994','.982','1.018','.0008','.03'),
(10**7,3*10**7,'.94','1.06','.0313','.9985','.897','1.1','.0015','.0001'),
(3*10**7,5*10**7,'.85','1.15','.0701','.9925','.736','1.21','.00215','.0001'),
]


def decimal_out(x,digits,upper=False):
    n = -((-x*10**digits)//1) if upper else (x*10**digits)//1
    return f"{n//10**digits}.{n%10**digits:0{digits}d}"


def sqrt_out(x,digits,upper=False):
    n = isqrt((x*10**(2*digits))//1)+int(upper)
    return decimal_out(F(n,10**digits),digits)


def interval(a,b,digits=6):
    return f"[{sqrt_out(a,digits)}, {sqrt_out(b,digits,True)}]"


def cold():
    # Rectangles on [0,1] for increasing 2 sqrt(A+C) x^4 / sqrt(C+A x^6).
    # The last grid point contributes exactly 2.
    N,S=2**18,10**14
    a,c=int(A*10**8),int(C*10**8)
    left=sum(isqrt((4*(a+c)*i**8*S**2)//((c*N**6+a*i**6)*N*N)) for i in range(N))
    p_lo,p_hi=1-F(left+N+2*S,N*S),1-F(left,N*S)
    assert (A+C)<F('.034')**2
    assert (A+C)<4*F('.85')*C
    assert 4<F('2e-10')**2*Ymin**5
    assert 1/(1-F('3e-5'))<(1+F('1.6e-5'))**2
    assert F('.46643')<p_lo-F('1.6e-5')-F('1e-9')
    assert F('.46650')>p_hi+F('1.6e-5')+F('1e-9')
    print("Dust coefficient enclosure",decimal_out(p_lo,8),decimal_out(p_hi,8,True))


def jets():
    # Local algebra independent of the envelope. m^2 = omega^2 + s^2.
    for v,s in ((F(3),F(4)),(F(-3),F(4)),(F(0),F(5)),(F(5),F(0))):
        h,om,k2 = F(3),F(30),F(7)
        m2=om*om+s*s
        j=v*v+s*s
        dv=-3*h*v-om*s
        ds=om*v
        dom=-s*v
        u=s*v/om
        du=(ds*v+s*dv)/om-u*dom/om
        assert du==v*v-s*s-3*h*u+u*u
        c=j/2+F(3,2)*h*u-F(3,8)*v**4/om**2
        dc=v*dv+s*ds+F(3,2)*(h*du-v*v*u)-F(3,2)*v**3*dv/om**2+F(3,4)*v**4*dom/om**3
        assert dc+3*h*c==((F(27,8)*h-F(3,4)*u)*v**4+F(3,2)*h*s*s*v*v)/om**2
        R,f,g=j/h**2,v*v/j,v*s/j
        B=dv+v**3/h
        b=R*f
        sq=k2+om**2-s*s+2*(3-b)*v*v+4*om*v*s/h
        # zeta times Omega/m. Avoid roots via (1+t^2)/2 substitution.
        lhs=(v*v*sq+B*B)/(m2*j)-(1+sq/m2)/2
        rhs=2*g*om*h*(3+b-R)+(f-F(1,2))*k2-f*s*s+(2*f-1)*(3-b)*v*v+f*(3-b)**2*h*h
        assert lhs==rhs/m2
        dot=B*(v+s*v*v/(om*h))+v*s*sq/om
        assert dot/j==f*h*(3*(R-1)-2*b)+g*(k2-s*s+(3-b)*v*v)/om
    assert F(27,16)<F('1.30')**2  # maximum of (2 g f)^2 times 4
    assert F('1.96') >= F('.01')+3*F('.65')
    assert F('1.012')**2 < F('1.025') and F('.988')**2>F('.975')
    print("Corrected-energy and vacuum identities checked at 4 exact jets.")


def reference_squared(Y,k2):
    return (A+C)/(C*Y**3) + p0**2*k2**2*Y**3/(9*m*m*C)


def check():
    jets()
    cold()
    assert F('2.7')**18>5*10**7
    assert w*94867*94869<=900<w*94868*94870
    print("Y range              sigma_o / (sigma_* R)    (sigma_o / sigma_i) / R   shape error")
    ranges=[]
    for i,row in enumerate(configs):
        a,b,c,d,err=block_params(*row)
        print(f"{row[0]:>8d}..{row[1]:>8d}  {interval(a,b)}  {interval(c,d)}  {decimal_out(err,7,True)}")
        if i<3:
            assert a>F('.985')**2 and b<F('1.015')**2
            assert c>F('.973')**2 and d<F('1.027')**2
        ranges.append((c,d))
    print("Growth at block endpoints, rms today / initial by degree")
    for Y,i in ((10600,0),(10**5,0),(10**6,1),(10**7,2),(3*10**7,3),(5*10**7,4)):
        c,d=ranges[i]
        for n in (2,3161,31621,94867):
            f=reference_squared(Y,w*n*(n+2))
            print(f"Y={Y:8d} n={n:5d}  {interval(c*f,d*f,9)}")
    print("Guaranteed no growth below k_low and growth above k_high at listed starts.")
    for i,(Y,kl,kh) in enumerate(((10**5,'19.3','19.5'),(10**6,'3.43','3.46'),(10**7,'.60','.63'),
                                  (3*10**7,'.23','.30'),(5*10**7,'.11','.23'))):
        c,d=ranges[i]
        assert d*reference_squared(Y,F(kl)**2)<1<c*reference_squared(Y,F(kh)**2)
        print(f"Y={Y:8d} k_low={kl} k_high={kh}")
    # Example power ratio. Same unknown amplitude cancels.
    assert 4 < w*6324*6326 < w*31621*31623 < 144
    ratio=F(31621*31623,6324*6326)**2
    assert ratio*F('.988')**2/F('1.012')**2>593
    assert ratio*F('1.012')**2/F('.988')**2<657
    print("Degree 31621 / 6324 power ratio at every start in (593,657).")


if __name__=="__main__":
    check()
