"""A nonlinear initial-slice check in the observer model."""
from bath import *
M=C*Y**3
R=OR*(147/L)**2*Y**4
J=3*M+4*R
critical=sqrt(3*J**2/(8*R))/Y
def one(b):
    k2=(b*Y)**2
    p=J/(4*k2+6*J)
    g=1-6*p
    heat=2*R/9*g*g/(M+R)
    grad=4*k2/3*p*p/(M+R)
    assert abs((heat-grad)-grad*((b/critical)**2-1))<3e-16
    return [b,2*p,g,heat,grad,heat-grad]
def table():
    return [one(b) for b in [1.,2.,2.5,3.,4.,5.,6.,7.,8.,9.,9.5,10.,critical,10.5,11.,12.,14.,16.,20.,25.,30.]]
def actual(b,refine=8,sgn=1):
    # Use psi as the input here. Solve for g and D to generate an exact test family.
    n=int(round(b/sqrt(w)))
    j=np.arange(refine*n)+.5
    chi=pi*j/len(j)
    vol=2*np.sin(chi)**2
    mean=lambda z:np.mean(vol*z)
    f=sqrt(2)*np.cos(n*chi)
    lap=-n*n*f-2*sqrt(2)*n*np.sin(n*chi)/np.tan(chi)
    eps=3*sqrt(exp(3.044)*1.e-10)
    t=eps*J/(4*n*n*w*Y**2+6*J)*sgn
    unit=(1/mean((1+t*f)**6))**(1/6)
    psi=unit*(1+t*f)
    assert abs(mean(psi**6)-1)<5e-14
    # Dimensionless D and pointwise derivative term.
    source=-(4/3)*Y**2*w*t*unit*lap/psi**5/(M+R)
    def inverse(d):
        s=d+source
        assert min(s)>.95
        g=np.ones_like(s)
        for _ in range(4):
            g-= (M*g+R*g**(4/3)-s*(M+R))/(M+4*R/3*g**(1/3))
        assert max(abs((M*g+R*g**(4/3))/(M+R)-s))<2e-15
        return g
    d=brentq(lambda d:mean(inverse(d)*psi**6)-1,.99,1.01,xtol=1e-15)
    g=inverse(d)
    rec=g*psi**6
    assert abs(mean(rec)-1)<2e-14
    zeta=np.log(rec)/3
    heat=R/(M+R)*mean(psi**6*(np.expm1(4/3*np.log(g))-4/3*(g-1)))
    geom=(4/3)*Y**2*w/(M+R)*(t*unit)**2*mean(-lap*f)
    assert abs(d-1-heat+geom)<1e-14
    # f=(U_n-U_{n-2})/sqrt2. Both coefficients enter with weight 1/2.
    leading=sum((4*w*Y**2*l*(l+2)+6*J)**2*one(sqrt(w*l*(l+2)))[5]
                for l in [n,n-2])*(t/J)**2/2
    assert abs(heat-geom-leading)<3e-5*abs(leading)+1e-19
    return [n,sqrt(mean(zeta*zeta)),sqrt(mean(psi**6*(g-1)**2)),heat,geom,heat-geom,leading]
if __name__=='__main__':
    print('y=10600, rd=147 Mpc, early effective matter and radiation')
    print('M %.9g R %.9g critical b %.10f'%(M,R,critical))
    print('b  log_metric  density  heat  gradient  net per unit variance')
    for row in table():
        print(' '.join('%.7g'%z for z in row))
    print('n   rms_zeta  rms_g-1  heat  grad   nonlinear_shift  predicted_shift')
    for b in [2.5,5.,9.5,10.,10.5,12.,20.]:
        a=actual(b)
        c=actual(b,12)
        neg=actual(b,8,-1)
        assert abs(c[5]-a[5])<1.e-18
        assert abs(neg[5]-a[5])<1.e-15
        assert abs(a[1]/sqrt(exp(3.044)*1e-10)-1)<1.e-5
        assert (b-critical)*a[5]>0
        print(' '.join('%.8g'%z for z in a))
    print('Nonlinear inverse tests passed.')
