"""Stress and transport identities, an Einstein evolution and delay examples."""
import sympy as s
import numpy as np
t,h,b,a,T,U,V=s.symbols('theta phi exp2sigma dot T ua vb',positive=True)
j=s.Matrix([[U,h*V],[t*U,V]])
g=s.Matrix([[0,b/2],[b/2,0]])
gram=T*s.Matrix([[b*t*U**2,a],[a,b*h*V**2]])
ind=j.T*g*j-gram/T
assert ind[0,0]==ind[1,1]==0
gamma=j.inv().T*ind*j.inv()
response=2*T*ind[0,1]/(b*j.det())
K=(1+t*h)/(1-t*h)
N=T*b*t/(1-t*h)
M=T*b*h/(1-t*h)
scale=s.trace(gamma.inv()*g)*response/2
assert s.cancel(scale-T*K)==0
R=response*g*gamma.inv()*g-scale*g
for e in R-s.diag(N,M):assert s.cancel(e)==0
su,sv,tu,hv=s.symbols('su sv tu hv')
tv=-h*tu+2*t*(h*su-sv)
hu=-t*hv+2*h*(t*sv-su)
def deriv(expr,X,Y,Z):return s.diff(expr,b)*2*b*X+s.diff(expr,t)*Y+s.diff(expr,h)*Z
u=lambda q:deriv(q,su,tu,hu)
v=lambda q:deriv(q,sv,tv,hv)
assert s.cancel(v(N)+T*b*u(K)/2)==0
assert s.cancel(u(M)+T*b*v(K)/2)==0
assert s.cancel(tv+h*tu+2*t*(h*su+sv)-4*t*h*su)==0
assert s.cancel(hu+t*hv+2*h*(t*sv+su)-4*h*t*sv)==0
print('Exact induced metric, orientation-independent stress, transport and constraint source identities passed.')

# Exact symmetry sector. psi in rotated internal coordinates = (k integral c dt, k z).
a,T,k,clock=0.7,1.0,1.3,0.24
def derived(state):
    area,da,om,dom,read,xa,ha,la=state
    b=np.exp(2*om)/np.sqrt(area)
    c=1/np.sqrt(1+2*k*k/(b*T))
    acc=2*b*(a+T*(1/c+c)/2)
    N=k*k*c/2
    return acc,c,N,b
def rhs(state):
    area,da,om,dom,read,xa,ha,la=state
    acc,c,N,b=derived(state)
    Y=clock/area
    X=T*b
    return np.array([da,acc,dom,-acc/(4*area)-Y*Y/2,Y,
                     X,acc/2-a*b,k*k*c])
def solve(steps):
    st=np.array([1.,1.4,0.,0.,0.,0.,0.,0.])
    acc,c,N,b=derived(st)
    st[3]=(acc+clock**2+4*N)/(2*st[1])
    worst=0.
    dt=.24/steps
    for _ in range(steps):
        s1=rhs(st)
        s2=rhs(st+dt*s1/2)
        s3=rhs(st+dt*s2/2)
        s4=rhs(st+dt*s3)
        st+=dt*(s1+2*s2+2*s3+s4)/6
        acc,c,N,b=derived(st)
        worst=max(worst,abs(acc-2*st[3]*st[1]+clock**2/st[0]+4*N))
        X,H,L=rhs(st)[-3:]
        assert abs(H**2-X**2-L**2)<2e-12 and st[0]>0 and 0<c<1
    return st,worst
prev=None
for steps in [32,64,128,256]:
    st,err=solve(steps)
    if prev is not None:assert err<prev/10
    prev=err
    print('Homogeneous crossing unit z width, steps %3d, constraint < %.2e, X H L %.8f %.8f %.8f'%(
        steps,1.01*err,*st[-3:]))
    X,H,L=st[-3:]
    assert H*H > X*X+L*L
assert err<1.e-9
print('Plateau approach, fixed speed floor 0.4, theoretical X/L = 20/21, H/L = 29/21')
c=.4
for width in [.2,.02,.002,.0002]:
    # Smooth cosine amplitude taper on both edges, identical packets.
    # Exact integrals of amplitude and its square on the unit interval.
    peak=(1-c)/(1+c)
    total_amp=np.sqrt(peak)*(1-width)
    delay=peak*(1-1.25*width)
    X,H,L=(1-delay**2)/2,(1+delay**2)/2,total_amp**2
    assert X/L>20/21 and H/L>29/21 and H**2>X**2+L**2
    print('edge %.4f   X/L %.6f   H/L %.6f   flat delay %.6f'%(width,X/L,H/L,delay))
assert abs(X/L-20/21)<.001
