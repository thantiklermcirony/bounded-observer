"""Finite receiver with a static, current-sensitive link. NumPy only.

Read-only checks. Small systems use the entire position x ring x bit matrix.
The longer retention test resolves one conserved circulation mode at a time.
"""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
from math import pi, sqrt, sin, cos, comb
from fractions import Fraction as F
import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

I2 = np.eye(2)
X = I2[::-1]
Z = np.diag([1.,-1.])
I4 = np.eye(4)
T = np.roll(I4,1,axis=0)
S = .5j*(T-T.T)
PLUS,MINUS = (I2+X)/2,(I2-X)/2
blank = np.array([1.,0.])
K,g,mu = .5,1.,2.
rng = np.random.default_rng(5013)


def mode(sign):
    return np.exp(1j*sign*pi*np.arange(4)/2)/2


def tag(error):
    return np.kron(I4,PLUS)+1j*np.exp(1j*error)*np.kron(T,MINUS)


def hops(L):
    return np.array([g*sqrt(r*(L+1-r))/(L+1) for r in range(1,L+1)])


def channel(L,marked,onsite,perturb=None,bias=None):
    """Build a block tridiagonal Hamiltonian, row order by longitudinal site."""
    assert L%2==1
    dim=len(onsite)
    h=np.kron(np.eye(L+1),onsite).astype(complex)
    if bias is not None:
        h+=np.kron(np.diag(bias),np.eye(dim))
    rates=hops(L)
    if perturb is not None:
        rates+=perturb
    for r,J in enumerate(rates,1):
        if isinstance(marked,dict):
            link=marked.get(r,np.eye(dim))
        else:
            link=marked if r==(L+1)//2 else np.eye(dim)
        a=slice((r-1)*dim,r*dim)
        b=slice(r*dim,(r+1)*dim)
        h[b,a]=-J*link
        h[a,b]=-J*link.conj().T
    assert np.max(abs(h-h.conj().T))==0
    return h


def propagator(h):
    vals,vecs=np.linalg.eigh(h)
    def evolve(v,t):
        return vecs@(np.exp(-1j*t*vals)*(vecs.conj().T@v))
    return evolve,vals


def binomial(L,t):
    a=g*t/(L+1)
    return np.array([comb(L,r)*sin(a)**(2*r)*cos(a)**(2*(L-r))
                     for r in range(L+1)])


def norm2(v):
    return float(np.vdot(v,v).real)


def random_vec(n):
    v=rng.normal(size=n)+1j*rng.normal(size=n)
    return v/np.linalg.norm(v)


def full_checks():
    count=0
    for sign in (-1,1):
        u=mode(sign)
        assert np.linalg.norm(S@u-sign*u)<1e-14
        current=2*K*np.imag(u*np.roll(u.conj(),-1))*(-1)
        assert np.max(abs(current-sign*K/2))<1e-14
    for L in (3,7,11):
        d=(L+1)//2
        launch=np.eye(L+1)[0]
        end=pi*(L+1)/(2*g)
        for error in (0,.17,pi/2,pi):
            gate=tag(error)
            assert np.max(abs(gate.conj().T@gate-np.eye(8)))<1e-14
            onsite=np.kron(mu*I4-K*(T+T.T),I2)
            h=channel(L,gate,onsite)
            evolve,eig=propagator(h)
            assert abs(eig[0]-(mu-2*K-g*L/(L+1)))<1e-12
            assert abs(eig[-1]-(mu+2*K+g*L/(L+1)))<1e-12
            for u in (mode(1),mode(-1),random_vec(4)):
                state=np.kron(np.kron(launch,u),blank)
                energy=np.vdot(state,h@state)
                if abs(np.vdot(u,S@u))>.999999:
                    assert abs(energy-mu)<1e-12
                    assert abs(norm2(h@state-mu*state)-g*g*L/(L+1)**2)<1e-12
                calibration=np.real(1j*np.exp(1j*error)*np.vdot(u,T@u))
                for t in (0,.14*end,.5*end,.71*end,end,1.21*end,2*end):
                    v=evolve(state,t)
                    assert abs(np.vdot(v,h@v)-energy)<1e-11
                    pos=v.reshape(L+1,4,2)
                    prob=binomial(L,t)
                    assert np.max(abs((abs(pos)**2).sum(axis=(1,2))-prob))<2e-12
                    if abs(np.vdot(u,S@u))>.999999:
                        # Every position probability agrees for the two signs.
                        assert np.max(abs((abs(pos)**2).sum(axis=2)-prob[:,None]/4))<2e-12
                    crossed=prob[d:].sum()
                    ans=norm2(pos[:,:,0])-norm2(pos[:,:,1])
                    assert abs(ans-(1-crossed+crossed*calibration))<2e-12
                    count+=1
            # Arbitrary left-side shape, chirality sectors in superposition.
            envelope=random_vec(d)
            spin=random_vec(2)
            u=spin[0]*mode(-1)+spin[1]*mode(1)
            line=np.r_[envelope,np.zeros(d)]
            state=np.kron(line,np.kron(u,blank))
            target=(1j**L*np.exp(-1j*mu*end)*
                    np.kron(line[::-1],gate@np.kron(u,blank)))
            assert np.linalg.norm(evolve(state,end)-target)<2e-12
    print("%d full Hamiltonian checks on 3, 7, 11 links and 12 packet mirror checks."%count)


def repeated(L,sign,error,perturb,bias,reads):
    """Direct evolution interleaved with projective reads on the same system."""
    marker=PLUS+sign*np.exp(1j*error)*MINUS
    h=channel(L,marker,mu*I2,perturb,bias)
    evolve,_=propagator(h)
    initial=np.kron(np.eye(L+1)[0],blank)
    wrong=1 if sign==1 else 0
    state=initial
    last=0.
    errors=[]
    for t in reads:
        solo=evolve(initial,t).reshape(-1,2)
        errors.append(norm2(solo[:,wrong]))
        state=evolve(state,t-last).reshape(-1,2)
        state[:,wrong]=0
        state=state.ravel()
        last=t
    failure=max(0.,1-norm2(state))
    assert failure<=4*sum(errors)+1e-11
    return max(errors),failure


def copies():
    # Two independent tags on different links. Both are left behind.
    L=7
    links=(2,4)
    eye=np.eye(16)
    gates={links[0]:np.kron(tag(0),I2),
           links[1]:np.kron(I4,np.kron(I2,PLUS))+1j*np.kron(T,np.kron(I2,MINUS))}
    onsite=np.kron(mu*I4-K*(T+T.T),I4)
    h=channel(L,gates,onsite)
    evolve,energies=propagator(h)
    plain=channel(L,eye,onsite)
    assert max(abs(energies-np.linalg.eigvalsh(plain)))<1e-12
    for sign in (-1,1):
        initial=np.kron(np.eye(L+1)[0],np.kron(mode(sign),np.kron(blank,blank)))
        for t in np.linspace(0,pi*(L+1)/g,33):
            out=evolve(initial,t).reshape(-1,4,4)
            expected=np.zeros((L+1,4))
            for r,p in enumerate(binomial(L,t)):
                label=0 if sign==1 else 2*int(r>=links[0])+int(r>=links[1])
                expected[r,label]=p
            assert np.max(abs((abs(out)**2).sum(axis=1)-expected))<1e-12
    print("Two independent local memory bits, 66 records and spectrum check passed.")


def long_checks():
    L=127
    d=(L+1)//2
    end=pi*(L+1)/(2*g)
    times=np.linspace(2*end/3,4*end/3,100)
    # Rational upward bounds on sqrt(delta), time and sin(error/2).
    root_error=F(108,10**6)
    assert root_error**4 > F(3,4)**L
    assert 2*F(22,7)*(L+1)/3<269
    bound=(root_error+269*F(3,10**6))**2+F(1,400)**2
    assert 400*bound < F(29,10000)
    assert 400*root_error**2<F(47,10**7)
    print("127 links. Arrival %.8f, read window [%.8f, %.8f] in units of 1/g."%
          (end,times[0],times[-1]))
    print("Exact binomial wrong-side tail at the window edge %.10g."%
          binomial(L,times[0])[:d].sum())
    print("Analytic bounds for 100 reads, ideal failure <4.7e-6, perturbed failure <0.0029.")
    for perturbed in (False,True):
        err=.005 if perturbed else 0.
        delta=g*1e-6 if perturbed else 0.
        a=rng.uniform(-delta,delta,L)
        b=rng.uniform(-delta,delta,L+1)
        for s in (1,-1):
            marginal,failure=repeated(L,s,err,a,b,times)
            assert marginal < (float(bound) if perturbed else float(root_error**2))+1e-11
            print("perturbed=%d sign=%+d  worst separate failure %.9g  same-run failure %.9g"%
                  (int(perturbed),s,marginal,failure))
    result=[]
    for f in (0.,.25,.5,2/3,1.,4/3,1.5,2.):
        p=binomial(L,f*end)[d:].sum()
        result.append(p)
        if f<=1/3:
            assert p<=float(root_error**2)
        print("t / arrival = %.6f    transmitted %.11g    ideal success %.11g"%(f,p,.5+.5*p))
    assert abs(result[2]-.5)<1e-12 and abs(result[4]-1)<1e-12
    assert abs(result[-1])<1e-13
    print("End, mirror, reverse crossing and recurrence controls passed.")


if __name__=='__main__':
    full_checks()
    copies()
    long_checks()
