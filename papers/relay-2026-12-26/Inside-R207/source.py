"""R207. Time-independent control comparison in a synthetic channel model.
Discrete angular cells are finite demonstrations of the channel controls.
The four-sector packet test and total mass computations are independent.
"""
from math import pi, sqrt
import numpy as np

def norm(x):
    return float(np.linalg.norm(x))

def unit(x):
    x = np.asarray(x,dtype=complex)
    return x/norm(x)

def check(a,b,tol=2.e-10):
    assert np.max(abs(np.asarray(a)-b)) < tol

def ph(t):
    return np.exp(1j*t)

settings = [1,-1,-1j,1j]
rng = np.random.default_rng(207101)
def z(g):
    return rng.normal(size=g)+1j*rng.normal(size=g)

# Different wave functions in each total-mass fiber. In particular the
# norm of the incident superposition need not be two in any given fiber.
for _ in range(160):
    shape = (19,12)
    F,G = unit(z(shape)),unit(z(shape))
    F[:3] = 0; G[-4:] = 0
    F,G = unit(F),unit(G)
    sign = rng.choice([-1,1],size=shape)
    op,_ = np.linalg.qr(z((12,12)))
    # A contraction to allow loss in unobserved channels.
    B = op @ np.diag(rng.uniform(.1,1.,size=12))
    R = np.sqrt(np.sum(abs(F)**2+abs(G)**2,axis=1)/2)
    score = []
    for lam in settings:
        x = F+lam*sign*G
        y = x/(2*R[:,None])
        dark2 = 1-np.sum(abs(y)**2,axis=1)
        assert np.min(dark2)>=-1e-12
        out = (R[:,None]*y) @ B.T
        check(out, (x @ B.T)/2)
        miss = 1-norm(out)**2
        assert miss>=np.sum(R**2*dark2)-1e-12
        score.append(np.sum(abs(out)**2*sign))
    got = score[0]-score[1]+1j*(score[2]-score[3])
    check(got,np.vdot(F@B.T,sign*((sign*G)@B.T)))
print("160 varying-fiber tests passed including unequal norms and lost probability.")

# Four symmetric momentum bins. Each is a shape in a scalar triple fiber.
# Total masses W=c-d*cos(theta) with m=1. Energies are W/3+u_i.
# Signs are constant on a small neighborhood of each selected shape over
# the entire open band. Use triangle inequalities to check realizability.
c,d,L = 4.5,.01,14.
offsets=np.array([[.08,.0,-.08],[.2,-.11,-.09],[.28,-.08,-.20],[.32,-.055,-.265]])
check(offsets.sum(axis=1),0.)
lo=(c-d)/3+offsets
hi=(c+d)/3+offsets
assert lo.min()>1
assert np.all((np.sqrt(lo**2-1).sum(axis=1)-np.sqrt(lo**2-1).max(axis=1))
              >np.sqrt(hi**2-1).max(axis=1))
# L=18 fails to keep a constant sign throughout every cell.
failed=[np.sign(np.cos(18*(W**2/3+(offsets**2).sum(axis=1)))) for W in (c-d,c+d)]
assert np.any(failed[0]!=failed[1])
print("L=18 rejected because a sign changes in the test band. L=14 checked below.")
center_phase=L*(c*c/3+(offsets**2).sum(axis=1))
margin=abs(np.mod(center_phase,pi)-pi/2)
assert np.min(margin)>L*(2*c*d+d*d)/3
J=np.sign(np.cos(center_phase))
assert abs(J.sum())<4
print("Four invariant momentum signs",*(int(i) for i in J))
F=unit([1,2j,-1,.5])
G=unit([2,1,1j,-2])
v=unit([1j,-.5,.25,1])
def query(x,kind):
    return x - (2*kind*np.vdot(v,x))*v
def target(kind):
    probs=[]
    for lam in settings:
        out=query((F+lam*J*G)/2,kind)
        probs.append([norm(out[J>0])**2,norm(out[J<0])**2,1-norm(out)**2])
    return np.array(probs)
def recover(probs):
    q = probs[:,0]-probs[:,1]
    return q[0]-q[1]+1j*(q[2]-q[3])

# Pointers 0,1,2 = blank, positive, negative. Query bins 0..3, A=4, dark=5.
# The program selects a block. All four blocks have the same source input.
def source(x,lam):
    out=x.copy()
    u=(F+lam*J*G)/2
    B=np.r_[u,0.,sqrt(max(0.,1-norm(u)**2))]
    b=(np.eye(6)[4]-B)/sqrt(2)
    out[:,:,0]-=2*(x[:,:,0]@b.conj())[:,None]*b[None,:]
    return out
def pointer(x):
    out=x.copy()
    for j in range(4):
        k=1 if J[j]>0 else 2
        out[:,j,0]=x[:,j,k]
        out[:,j,k]=x[:,j,0]
    return out
def dresser(x,lam):
    fx=np.fft.fft(x,axis=0)
    h=len(fx)//2
    # Nonnegative Fourier frequencies act on the incoming states.
    # Remove the projections of the entire unknown interaction range.
    # Hence Gamma fixes T_0 times ANY internal vector regardless of law.
    theta=(np.arange(len(fx))+.5)*pi/len(fx)
    t0=np.fft.fft(np.sin(theta/2))
    for sl,gate in [(slice(0,h),lambda a:source(a,lam)),(slice(h,None),pointer)]:
        line=unit(t0[sl])
        proj=line[:,None,None]*np.einsum("n,njk->jk",line.conj(),fx[sl])
        fx[sl]=proj+gate(fx[sl]-proj)
    return np.fft.ifft(fx,axis=0)

def run(n,scaled,kind,P):
    theta=(np.arange(n)+.5)*pi/n
    C=np.sqrt(2/n)*np.cos(np.outer(np.arange(n)+.5,theta))
    T=np.sqrt(2/n)*np.sin(np.outer(np.arange(n)+.5,theta))
    W=c-d*np.cos(theta)
    E=np.hypot(W,P)
    phase=ph((E-np.hypot(c,P))*(scaled/d))
    profile=unit(np.exp(-1/np.maximum(1.e-8,1-((theta-pi/2)/1.12)**2)))
    # Finite calibration S(t) = exp(i H0 t) Gamma exp(-2i H t) Gamma* exp(i H0 t).
    # The bare candidate H differs from H0 only in one active angular line.
    def bare(x):
        y=x*(phase.conj()**2)[:,None,None]
        if kind:
            coeff=np.einsum("njk,j->nk",x[:,:4,:],v.conj())
            free=coeff*(phase.conj()**2)[:,None]
            new=T.T@(C@((phase.conj()**2)[:,None]*(C.T@(T@coeff))))
            y[:,:4,:]+=(new-free)[:,None,:]*v[None,:,None]
        return y
    protected=T[0,:,None,None]*np.arange(1.,19.).reshape(1,6,3)
    state=np.zeros((n,6,3),complex)
    state[:,4,0]=profile*phase
    probs=[]
    for lam in settings:
        check(dresser(protected,lam),protected)
        x=dresser(state,lam)
        check(dresser(x,lam),state)
        y=dresser(bare(x),lam)*phase[:,None,None]
        check(norm(y),1)
        probs.append([norm(y[:,:,j])**2 for j in (1,2,0)])
    return np.array(probs)

for kind in (0,1):
    ideal=target(kind)
    signed=np.vdot(query(F,kind),J*query(J*G,kind))
    check(recover(ideal),signed)
    print("Candidate %d, exact signed amplitude %.8f %+.8fi" %
          (kind,signed.real,signed.imag))
    for P in (0.,3.):
        err=[]
        for scaled in (10.,40.,140.):
            actual=run(512,scaled,kind,P)
            err.append(np.max(abs(actual-ideal)))
        finer=run(768,140.,kind,P)
        check(finer,actual,2e-5)
        assert err[-1]<.0001
        print("  P=%g, max pointer errors at d*t=10,40,140:"%P,
              " ".join("%.3e"%e for e in err))
assert norm(target(0)-target(1))>.1
print("Both laws used the same additive mass coupling and initial source.")

# Section 5.2. For a rank-one perturbation -d |u><u|, the exact trace
# error from leaving the bare interaction unchanged is
# 2d*sqrt(1-|<u,Gamma_N u>|^2). No protected directions are used here.
n=16384
theta=(np.arange(n)+.5)*pi/n
u=np.zeros((n,6,3),complex)
u[:,:4,0]=unit(np.sin(theta/2))[:,None]*v[None,:]
uf=np.fft.fft(u,axis=0,norm="ortho")
trace=[]
for cut in (1,8,64,512):
    moved=uf.copy()
    moved[cut:n//2]=source(uf[cut:n//2],1j)
    moved[n//2:n+1-cut]=pointer(uf[n//2:n+1-cut])
    check(norm(moved),1.)
    eps=2*d*sqrt(max(0.,1-abs(np.vdot(moved,uf))**2))
    assert eps<=2*d*norm(moved-uf)+1.e-12
    trace.append(eps)
assert trace[-1]<trace[0]/10
print("Trace error for one rank-one term, no protected modes, N=1,8,64,512:")
print(" ".join("%.7e"%q for q in trace))
