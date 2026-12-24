"""Recoil calculations. Integer upper certificates and independent floating tests."""
from fractions import Fraction as Q
from math import isqrt,sqrt,pi
import numpy as np
from numpy.polynomial.legendre import leggauss

def root(x):
    h=10**14
    return Q(isqrt((x*h*h)//1)+1,h)
def ceiling(x,digits=6):
    p=10**digits
    return ('%.*f'%(digits,float(Q(-((-x*p)//1),p))))
def certificate(k=512,M=10**8,T=6):
    # Upper endpoints, w=ell=L=1; 2 species in one slowed rail.
    p=Q(22,7)
    c=Q(1,12)/Q('3.14')
    a=p/(2*k)
    m=1-8*a/3
    B=Q(8,3)*a
    e,f,h=4*p*a,32*p*p*a/3,32*p**3*a
    v1=e/m
    v2=f/m**2+e**2/m**3
    v3=h/m**3+4*e*f/m**4+3*e**3/m**5
    t1=1/m
    t2=2*v1/m**2
    t3=v2*(1+1/m)/m**2+6*v1*v1/m**3
    size=1+1/m
    l0=2*B
    l1=v1*(1+t1)
    l2=v2+2*v1*v1*t1+v2*t1*t1+v1*t2
    l3=v3+3*v2*v1*t1+3*v1*(v2*t1*t1+v1*t2)+v3*t1**3+3*v2*t1*t2+v1*t3
    c0=c*(3*v1*v1/2+size*(v2*(1+1/m)/m+4*v1*v1/m**2))
    d0=root(c*size*l1*l2/2)
    d1=root(c*size*l2*l3/2)
    s=2*p*root(Q(1,3))
    u=4*p*p*root(Q(1,3))
    p1=k+s
    p2=k*k+2*k*s+u
    r=l0*p1+l1/2
    k1=2*r
    k2=2*(l0*l0*p2+2*l0*l1*p1+(l0*l2/2+l1*l1/4)+r*r)
    kp=2*l1*p1+l2
    a1=d0+c0+k1
    a2=3*d0*d0+2*l0*d1+l1*d0+2*c0*d0+c0*c0+2*k1*(d0+c0)+k2+d1+kp
    J1=s+a1
    J2=u+2*s*a1+a2
    # R122 commutator bound and finite mass Duhamel estimate.
    cm=root(root(Q(35*40,18*9))/(24*m**3))
    sb=a*(4*cm+s)
    stat=sb**2
    finite=(sb+T*J2/(2*M))**2
    shift=(T*J2+T*T*J1*J2/2+T**3*J2*J2/12)/M
    excess=2*root(k*k+s*s)+a*a*40*p/(216*m*m)+J1**2/(2*M)
    return J1,J2,stat,finite,2*shift,excess,T*J2/(2*M)
for k in (256,512,1024,2048,10**6):
    ans=certificate(k)
    print('k %7d; J1, J2, fixed error, moving error, recoil tolerance, excess energy, vector error'%(k,))
    print(' '.join(ceiling(x,9) for x in ans))
print('M=100000000, t<=6; preceding bounds rounded upward')
j1,j2,p0,pe,de,ee,df=certificate()
assert j1<21 and j2<520 and pe<Q('.000241') and de<Q('.102')
assert ee<Q('1024.026') and df<Q('.000016')
assert 2*j2/10**8<Q('.0000104')
assert Q('3.14')/2-de>Q('1.46')
# Station map and its first four derivatives in optical coordinates.
def profile(x):
    u=np.clip(x,0.,1.)
    s,c=np.sin(2*pi*u),np.cos(2*pi*u)
    b=u-2/(3*pi)*s+np.sin(4*pi*u)/(12*pi)
    t=np.where((x>=0)&(x<=1),1.,0.)
    return b,2/3*(1-c)**2*t,8*pi/3*s*(1-c)*t,16*pi*pi/3*(c-np.cos(4*pi*u))*t,32*pi**3/3*(-s+2*np.sin(4*pi*u))*t
def geom(x,al):
    b,b1,b2,b3,b4=profile(x)
    g=x-al*b
    v=1-al*b1
    vx=-al*b2/v
    vxx=-al*b3/v**2-al**2*b2*b2/v**3
    vxxx=-al*b4/v**3-4*al**2*b2*b3/v**4-3*al**3*b2**3/v**5
    return g,v,vx,vxx,vxxx
x,w=leggauss(128)
x,w=(x+1)/2,w/2
for k in [8,32,128,512]:
    al=pi/(2*k)
    g,v,vx,vxx,vxxx=geom(x,al)
    m=1-8*al/3
    assert min(v)>m and max(v)<=1
    naive=np.sum(w*(1-1/v))
    corrected=np.sum(w*(1-v))
    assert naive<-al and abs(corrected-al)<1e-14
    bterm=np.sum(w*(1/v-v))
    assert abs(naive+bterm-corrected)<1e-14
    C=1/(12*pi)
    E=C/2*np.sum(w*v*vx**2/v)
    J=-C*np.sum(w*v*(v*vxx-vx**2/2))
    assert abs(J-1.5*C*np.sum(w*v*vx**2))<1e-14
    print('k %4d   2k canonical %.9f  corrected %.9f  scalar energy %.9g  anomaly current %.9g'%
          (k,2*k*naive,2*k*corrected,E,J))
    # Check the Ward identity pointwise by differentiating two independent formulas.
    for t in np.linspace(.05,2.,17):
        # use material coordinate x at final time, x-t before
        gv,vi,vix,vixx,vixxx=geom(x-t,al)
        T=np.exp(-2*gv**2)
        Tx=-4*gv*T
        ai=(vix-vx)/v
        ax=(vixx*vi/v-vxx)/v-ai*vx/v
        sch=ax-.5*ai**2
        # separate differentiation in time (holding final coordinate) and space
        at=-vixx*vi/v
        axt=-(vixxx*vi+vixx*vix)*vi/v**2-at*vx/v
        axx=(vixxx*vi**2/v**2+vixx*vi*vix/v**2-vixx*vi*vx/v**2-vxxx)/v \
              -(vixx*vi/v-vxx)*vx/v**2-ax*vx/v-ai*(vxx/v-(vx/v)**2)
        F=(vi/v)**2*T-C*sch
        Ft=(vi/v)**2*(-2*vix*T-vi*Tx)-C*(axt-ai*at)
        Fx=(vi/v)**2*(2*ai*T+vi/v*Tx)-C*(axx-ai*ax)
        assert max(abs(Ft+v*Fx+2*vx*F-C*vxxx))<1e-8
        assert max(abs(v*Ft+2*v*vx*F+v*v*Fx-C*v*vxxx))<1e-8
        assert max(abs(v*v*Ft+3*v*v*vx*F+v**3*Fx-(v*v*vx*F+C*v*v*vxxx)))<1e-8
print('8704 local transport, anomalous energy and momentum identities checked')
# Mechanical response to a normalized smooth synthetic stress difference.
# The chosen e is a test of the transfer equations, not a Fock-state simulation.
k=512
al=pi/(2*k)
g,v,vx,vxx,vxxx=geom(x,al)
# Time t measured in local units after the source front reaches the station.
def transfer(t):
    q=x-t
    source=np.where((q>=-1)&(q<=0),8/3*np.sin(pi*q)**4,0.)
    # f=v' e since T=e/v^2
    force=-(w*v*vx*source)
    return np.array([force.sum(),(w*(1-v)*source).sum()])
# Outer integration over [0,2]. Use direct derivatives for impulses.
nodes,wt=leggauss(512)
times=1+nodes
force,mom=np.array([transfer(t) for t in times]).T
assert abs(wt@force)<1e-9 and abs(wt@mom-al)<1e-10
assert abs(wt@((2-times)*force)-al)<1e-8
print('Mechanical displacement from force moment %.10f and from flux %.10f'%(wt@((2-times)*force),wt@mom))
# Neumann elastic modes per unit transverse profile.
L=1.
cs=.5
for n in range(1,21):
    om=cs*pi*n/L
    # pressure-free body over the full unit interval, G maps optical x to physical g
    f_n=np.array([-2*np.sum(w*v*vx*np.where((x-t>=-1)&(x-t<=0),
                          8/3*np.sin(pi*(x-t))**4,0.)*np.cos(n*pi*g)) for t in times])
    late=np.arange(128)*2*L/(cs*128)+2
    xi=np.sin(om*(late[:,None]-times[None,:]))@(wt*f_n)/om
    assert abs(xi.mean())<1e-12
print('20 elastic modes cancel on the post-passage period average')
# Retarded outgoing null response and exterior tidal derivative.
for obs in (1.,4.,8.):
    for rho in (.01,.3,1.,2.):
        t=30.
        u=x-1
        K=t+u-obs
        y=obs+(K*K-rho**2)/(2*K)
        r=np.sqrt((obs-y)**2+rho**2)
        dydu=(1+rho**2/K**2)/2
        assert max(abs(y-t+r-u))<1e-13
        assert max(abs(dydu/r-1/K))<1e-13
for X in (10.,100.,1000.):
    radii=x**.5
    z=X+.5-x[:,None]
    B3=np.sum(w[:,None]*w[None,:]*3*z*(3*radii**2-2*z**2)/(z*z+radii**2)**3.5)
    assert abs(-B3*X**4/6-1)<4/X**2
    print('Distance %5.0f   tidal ratio to far leading term %.9f'%(X,-B3*X**4/6))
