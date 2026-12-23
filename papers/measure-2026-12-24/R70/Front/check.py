"""Strict wave fronts and retained free clock coherence.
The first section uses interval arithmetic. The second uses floating diagnostics.
"""
from flint import arb as R, ctx
ctx.prec=192
one=R(1)
pi=R.pi()
def show(z):return z.str(11)
print("Arb 192 bits. Compact separation counterexample on the unit circle.")
d=one/16
ell=(8/(5*d)).sqrt()*8*d/(3*pi)
# Heat time 1/32 to 1/16, one periodic image and separation at most 3/8.
heat=ell**2*16/(4*pi)*(-(one/16+9*one/8)).exp()
t=one/10**6
assert 2*t<one/8
kin2=2*(5+2*3*(pi/(2*d))**2)
remote=t*heat-t*t*kin2/2
print("Static masses 1 and 2, relative speed limit 2. Test time 1e-6.")
print("Remote scalar amplitude lower bound",show(remote),"probability",show(remote**2))
assert remote>R("2.41e-8")

P=R(2**34)
d=one/128
sigma=3*pi/(2*d*R(5).sqrt())
fourth=R(3).sqrt()*pi/(2*d)
rate=R(".009")
acc=R(".00026")
D=one/2**14
gap=R(5)
spin=R(0)
source=R(0)
torque=R(0)
negative=R(0)
rough=R(0)
phaseL=R(0)
phase2=R(0)
motion=R(0)
badLo=badHi=R(0)
both=R(1)
print("Large-momentum compact packet, P=2^34, half-width 1/128.")
for i in (1,2):
    m=i*P
    lo=m-gap
    # Bounds over all real q, uniform in dimensionless time 0 through 1.
    lam=(rate/4+(acc+2*rate**2)/8+rate**2/32)/lo
    print("Branch",i,"adiabatic propagator error bound",show(lam))
    l2=(sigma+gap)/(2*lo)+lam
    l4=(fourth+gap)/(2*lo)+lam
    negative+=l2**2
    spin+=2*((sigma+gap)/lo)**2+2*lam
    # Sharper two-sided negative weight by exact spinor angles at launch.
    b=R(10**6)
    outside=(1+gap/b)**2*fourth**4/b**2
    Ehi=(m+gap)**2+(P+b)**2
    Elo=(m-gap)**2+(P-b)**2
    co=1-((b+gap)/lo)**2/2
    origin=m*m+P*P
    mean=sigma*sigma+(gap/i)**2
    tiny=m**2*(mean-outside)/(4*Ehi*origin)
    large=m**2*mean/(2*Elo*(1+co)*origin)+outside/(4*lo**2)
    assert tiny>0 and tiny.sqrt()>lam
    badLo+=(tiny.sqrt()-lam)**2
    badHi+=(large.sqrt()+lam)**2
    both*=l4**2
    phaseL+=2*gap/lo
    phase2+=1/lo**2
    motion+=(sigma+gap)/lo+lam
    source+=2*(m+gap+P+sigma)*l4**2
    torque+=l2/2*(1+4*rate)
    rough+=2*(P+sigma)*l2
assert negative<R("1e-16")
assert R("2.5274e-17")<badLo-both<badHi<R("2.5280e-17")
print("Narrow all-time union interval",show(badLo-both),show(badHi))
phase=gap**3*phase2+sigma**2/2*(4*gap*phase2+phaseL**2)
positive=(sigma**2+gap**2)/P
eps=(9*positive+source+torque)/P
metric=D*eps/(1-R(".06")-10*D)
coherence=phase+spin+50*metric
print("Probability of either negative branch below",show(negative))
print("Norm error vs embedded free scalar on same history",show(motion))
print("Fixed trajectory, spin trace and spectral errors",show(spin),show(phase))
print("Mean pressure instantaneous residual / P below",show((9*positive+source+rough)/P))
print("Integrated source budget / P",show(eps),"rate and log scale budget",show(metric))
print("Coherence error vs cold central age phase at respective crossings",show(coherence))
assert (9*positive+source+rough)/P<R("1e-6")
assert metric<R("1.83e-19")
assert coherence<R("4.35e-13")
assert motion<R("2.4e-8")
# Strict stage estimates for the self-consistency argument.
v=lambda a:(1/(1+a*a).sqrt()+1/(1+4*a*a).sqrt())/a
h=((R(2).sqrt()+R(5).sqrt())*D/3).sqrt()
assert rate.exp()<R("1.01") and h+R("2.5")*D<rate
assert h*(-3*rate).exp()>R(".0083")
assert v(rate.exp())>R("1.13") and v(one)<R("1.16")
assert 3*rate**2<acc and R("2.5")*D<acc
assert (R(2).sqrt()+R(5).sqrt())<R("3.651")
assert ((1+rate.exp()**-2).sqrt()+(4+rate.exp()**-2).sqrt())>R("3.6")

# Floating tests. No finite grid has an exact continuum front.
import numpy as np
from scipy.integrate import solve_ivp
def static_demo(N):
    x=np.arange(N)/N-.5
    dx=1/N
    q=2*np.pi*np.fft.fftfreq(N,d=dx)
    def pack(z):
        return np.where(abs(z)<=1/16,np.sqrt(128/5)*np.cos(8*np.pi*z)**3,0.)
    f=pack(x)
    target=pack(x-.25)
    p=np.fft.fft(f)
    e1,e2=np.hypot(1,q),np.hypot(2,q)
    t=1.e-6
    scalar=np.fft.ifft(np.exp(-1j*t*(e1+e2))*p)
    amplitude=abs(np.vdot(target,scalar))*dx
    assert amplitude>float(remote)
    # Positive and negative energies both present. Constant upper-component launch.
    def spinor(m,p,t):
        e=np.hypot(m,p)
        return (np.cos(e*t)-1j*m/e*np.sin(e*t),-1j*p/e*np.sin(e*t))
    t=.02
    s1,s2=spinor(1,q,t),spinor(2,-q,t)
    out=sum(abs(np.fft.ifft(p*u*v))**2 for u in s1 for v in s2)
    leakage=dx*np.sum(out[abs(x)>1/16+2*t+.01])
    assert abs(dx*np.sum(out)-1)<1e-11 and leakage<1e-15
    print("Grid %d: scalar overlap %.7g, spinor exterior norm squared <1e-15"%(N,amplitude))
print("Floating diagnostics only.")
for N in (4096,16384,32768):static_demo(N)
# Independent time-ordered two-level spin evolution. Smaller masses resolve
# the rapidly oscillating branches. Compare full matrix vs the adiabatic one.
def trial(m,q):
    def angle(s):return np.arctan2(q*np.exp(-.008*s),m)
    def ortho(t):
        c,s=np.cos(t/2),np.sin(t/2)
        return np.array([[c,-s],[s,c]])
    def rhs(s,y):
        p=q*np.exp(-.008*s)
        H=np.array([[m,p],[p,-m]])
        return np.r_[(-1j*H@y[:4].reshape(2,2)).ravel(),np.hypot(m,p)]
    r=solve_ivp(rhs,(0.,1.),np.r_[np.eye(2,dtype=complex).ravel(),0j],
                method="DOP853",rtol=4e-13,atol=2e-14)
    assert r.success
    U=r.y[:4,-1].reshape(2,2)
    phase=r.y[4,-1].real
    W=ortho(angle(1))@np.diag([np.exp(-1j*phase),np.exp(1j*phase)])@ortho(angle(0)).T
    assert np.linalg.norm(U-W,ord=2)<(.008/4+2*.008**2/8+.008**2/32)/m
    spin=U@np.array([.6,.8])
    x=2*(spin[0].conjugate()*spin[1]).real
    z=abs(spin[0])**2-abs(spin[1])**2
    p=q*np.exp(-.008)
    E2=m*m+p*p
    assert abs(p*x-(p*p*(m*z+p*x)+m*p*(m*x-p*z))/E2)<1e-12
for m in (2.,13.,40.):
    for q in (-10.,-.1,0.,3.,17.):trial(m,q)
print("15 direct spinor evolutions and pressure identities passed.")
def cold(t,y):
    a,b,A,B,U,V,X=y
    f,g=np.hypot(1,1/a),np.hypot(2,1/a)
    v=(1/f+1/g)/a**2
    rho=(f+g)/(a*b*b*2**14)
    p=v/(a*b*b*2**14)
    return [a*A,b*B,-A*(A+2*B)+(rho+p)/2,-B*(A+2*B)+(rho-p)/2,1/f,2/g,v]
def return_event(t,y):return y[-1]-1
return_event.terminal=True
o=solve_ivp(cold,(0.,1.),[1.,1.,float(h),float(h),0.,0.,0.],events=return_event,
            method="DOP853",rtol=2e-13,atol=2e-15)
assert o.status==1
phi=10*(o.y[4,-1]-o.y[5,-1])
print("Reference cold crossing s=%.10f, phase %.10f, parity-minus %.9f"%(o.t[-1],phi,(1-np.cos(phi))/2))
