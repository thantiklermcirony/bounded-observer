"""Compact free flight: interval certificates plus a separate floating diagnostic."""
from flint import arb as A, ctx
ctx.prec = 192
pi = A.pi()
P = 2**34
w = A(1)/64
n0 = 2734261102
offset = P - 2*pi*n0
assert A('1.9209353') < offset < A('1.9209354')
e0 = A(2).sqrt()+A(5).sqrt()
delta = e0 / 2**14
amax = (2*(delta/3).sqrt()+2*delta).exp()
assert amax < A('1.01784')
def v(a):
    return (1/(1+a*a).sqrt()+1/(1+4*a*a).sqrt())/a
def delay(a):
    u = (1+1/a**2).sqrt()
    t = (4+1/a**2).sqrt()
    return 3/((u+t)*(2*u+t))
assert v(A('1.02'))>A('1.11') and v(A(1))<A('1.16')
arc = 10*delay(A(1)).union(delay(A("1.02")))
assert A('1.62')<arc<A('1.65')
assert 2*arc>pi and 2*arc<2*pi
assert (arc.sin())**2 > A('0.993')
print("Arb 192 bits. Nearest lattice offset",offset.str(12))
print("Two time units, scale below 1.02, speed in (1.11,1.16), phase per turn in (1.62,1.65).")

def kernel(n):
    return [2*w]+[(2*pi*j*w).sin()/(pi*j) for j in range(1,n)]

def pivots(n,target):
    k=kernel(n)
    M=[[A(target)-k[0] if j==i else -k[i-j] for j in range(i+1)] for i in range(n)]
    for i,row in enumerate(M):
        # Store only the lower triangle. Entries in the pivot column stay fixed.
        assert row[i]>0
        for j in range(i+1,n):
            factor=M[j][i]/row[i]
            for t in range(i+1,j+1):
                M[j][t]-=factor*M[t][i]
    print(n,"positive pivots at",target,"last",M[-1][-1].str(10))

def concentration(coeff):
    n=len(coeff)
    K=kernel(n)
    norm=sum(x*x for x in coeff)
    return K[0]+2*sum(K[j]*sum(coeff[i]*coeff[i+j] for i in range(n-j))
                       for j in range(1,n))/norm

def block(B):
    # These integer labels are only a search bracket. Certify its edges.
    span=B//12+3
    assert 2*pi*span-abs(offset)>A(B)/2
    labels=[]
    for i in range(-span,span+1):
        r=2*pi*i-offset
        if abs(r)<A(B)/2:labels.append(i)
        else:assert abs(r)>A(B)/2
    return labels

def error(B):
    return 2*((A(B)/2)**2+25)/P

pivots(71,"0.98964")
pivots(72,"0.99051")
assert block(454)==list(range(-35,37))
X=[A(2*j-71)/72 for j in range(72)]
mass=concentration([100-128*x*x+47*x**4 for x in X])
assert mass>A('0.99048')
assert mass-error(454)>A('0.99047')
print("72-mode quartic launch",mass.str(12),"uniform moving-aperture lower bound",(mass-error(454)).str(12))

# Three readable encounter labels. Offset the first and second masses oppositely.
nu=A('12.83')
increment=nu*delay(A(1)).union(delay(A('1.01784')))
err=abs(increment-2*pi/3)
assert err<A('0.01268')
survival=((1+2*(2*err).cos())/3)**2
eps3=2*A(227**2+13**2)/P
assert 1/(A(P)-13)+1/(2*A(P)-13)<2/A(P)
assert eps3<A('0.00000602')
assert survival>A('0.999571')
assert mass*survival-eps3>A('0.99005')
print("Per-turn qutrit phase error <",err.upper().str(12))
print("Uniform joint success lower bound", (mass*survival-eps3).lower().str(12))
print("R68 samples. B, modes, launch aperture, two-unit state norm bound.")
for B,count in [(1,0),(8,1),(64,10),(128,20),(256,41),(512,82),(1024,163),(4096,652)]:
    labels=block(B)
    assert len(labels)==count
    if not labels:
        print(B,0,"no packet")
        continue
    c=[(pi*(2*pi*j-offset)/B).cos() for j in labels]
    p=concentration(c)
    eps=error(B)
    print(B,len(labels),p.str(12),eps.str(10))
    if B==8:assert p==2*w
    if B==1024:
        assert eps<A("0.00003053")
        assert ((1-p).sqrt()+eps)**2<A("0.001084")
        assert ((1-p).sqrt()+eps/2)**2<A("0.001083")
        assert (arc.sin())**2-eps>A("0.993")
        assert A(1)/3+eps<A("0.333364")
        assert A(2)/3-eps>A("0.666636") and A(2)/3+eps<A("0.666698")
        print("1024 miss or isolated off-window probability bound",(((1-p).sqrt()+eps)**2).str(12))

# Illustrative central trajectory and the calibrated three-outcome qubit measurement.
import numpy as np
from scipy.integrate import solve_ivp
def ode(t,y):
    a,b,H,J,X,U,V=y
    f,g=np.hypot(1,1/a),np.hypot(2,1/a)
    rho=(f+g)/(2**14*a*b*b)
    pressure=(1/f+1/g)/(2**14*a**3*b*b)
    return (a*H,b*J,-H*(H+2*J)+(rho+pressure)/2,-J*(H+2*J)+(rho-pressure)/2,
            (1/f+1/g)/a**2,1/f,2/g)
def first(t,y):return y[4]-1
def second(t,y):return y[4]-2
h=np.sqrt(float(delta)/3)
trajectory=solve_ivp(ode,(0,2),[1,1,h,h,0,0,0],events=[first,second],
                     method="DOP853",rtol=1e-13,atol=1e-15,dense_output=True)
assert trajectory.success
theta=[0.]
print("Floating illustration. Turn, time, phase, ideal minus probability.")
for j,(times,events) in enumerate(zip(trajectory.t_events,trajectory.y_events),1):
    assert len(times)==1
    phase=10*(events[0,6]-events[0,5])
    assert 1.62<phase-theta[-1]<1.65
    theta.append(phase)
    print("%d %.10f %.10f %.10f"%(j,times[0],phase,np.sin(phase/2)**2))
a,b=theta[1:]
weights=np.sin([b-a,-b,a])
weights/=sum(weights)
assert np.all(weights>0)
states=[np.array([1,np.exp(-1j*t)])/np.sqrt(2) for t in theta]
effects=[2*p*np.outer(v,v.conj()) for p,v in zip(weights,states)]
assert np.linalg.norm(sum(effects)-np.eye(2))<1e-13
success=sum(np.vdot(v,M@v).real for v,M in zip(states,effects))/3
assert abs(success-2/3)<1e-13
print("Ideal equal-prior success %.12f, conditional correct rates %.8f %.8f %.8f"%
      (success,*list(2*weights)))

js=np.arange(-1,2)
F=np.exp(2j*np.pi*np.outer(js,np.arange(3))/3)/np.sqrt(3)
assert np.linalg.norm(F.conj().T@F-np.eye(3))<1e-13
z=2*np.pi*np.arange(-35,37)-float(offset)
pos=np.arange(72)
K=2*float(w)*np.sinc(2*float(w)*(pos[:,None]-pos))
coeff=np.array([float(100-128*x*x+47*x**4) for x in X])
coeff/=np.linalg.norm(coeff)
assert abs(coeff@K@coeff-float(mass))<1e-13
def propagated(turn,end,n):
    nodes,gw=np.polynomial.legendre.leggauss(n)
    a=trajectory.sol((nodes+1)*end/2)[0]
    def change(m,dm):
        # Remove a large common carrier energy before integrating.
        num=dm*(2*m+dm)+(z*(2*P+z))[:,None]/a**2
        return num/(np.hypot(m+dm,(P+z)[:,None]/a)+np.hypot(m,P/a))
    def evolve(j):
        diff=change(P,j*12.83)+change(2*P,-j*12.83)
        return coeff*np.exp(1j*(turn*z-(diff@gw)*end/2))/np.sqrt(3)
    return np.array([evolve(j) for j in js])
print("Floating qutrit comparison. Turn, ideal label accuracy, joint ideal, joint propagated.")
for label,t in enumerate(theta):
    state=np.exp(1j*js*t*12.83/10)/np.sqrt(3)
    pc=abs(np.vdot(F[:,label],state))**2
    assert pc>float(survival)
    end=0 if not label else trajectory.t_events[label-1][0]
    psi=propagated(label,end,32)
    assert np.linalg.norm(psi-propagated(label,end,64))<1e-11
    assert np.linalg.norm(psi-np.outer(state,coeff))<float(eps3)
    amplitude=F[:,label].conj()@psi
    joint=np.vdot(amplitude,K@amplitude).real
    assert abs(joint-pc*float(mass))<float(eps3) and joint>0.99005
    print("%d %.10f %.10f %.10f"%(label,pc,pc*float(mass),joint))

