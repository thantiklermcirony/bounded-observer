"""R206. Coherent query construction and upper bounds in normalized energy units.

Basis order: vacuum with two memory labels, high packet with the first label.
One common unitary is constructed per step. The input columns are the two
possible states, not measurements of the hypothesis. The phase models are
synthetic. No local implementation of the inter-query controls is assumed.
"""
from math import sqrt, pi, tan, sin, cos, atan, ceil, acosh, sinh
import numpy as np

lo,hi=pi/4,pi/2
for _ in range(60):
    s=(lo+hi)/2
    if tan(s)<2*s:lo=s
    else:hi=s
s=(lo+hi)/2
assert abs(tan(s)-2*s)<2e-14
energy=sqrt(s)
C=2*sin(s)/energy
def envelope(lam):
    return sqrt(1-max(0,1-C*lam)**2)

def near(a,b,tol=1.e-9):
    assert np.max(abs(np.asarray(a)-b))<tol

def frame(pair):
    # Positive real R diagonals fix the same orthonormalization convention.
    Q,R=np.linalg.qr(pair,mode="complete")
    for k in (0,1):
        assert abs(R[k,k])>1.e-9
        Q[:,k]*=R[k,k]/abs(R[k,k])
    return Q

def setup(lam,phase,seed_fraction):
    """Construct a schedule offline, in the frame of the first hypothesis."""
    delta=1-phase
    d=abs(delta)
    budget=lam/energy
    first=seed_fraction*min(1.,budget)
    initial=np.array([sqrt(1-first),0,sqrt(first)],complex)
    pair=np.column_stack([initial,initial])
    pair[2,1]*=phase
    r1=abs(np.vdot(pair[:,0],pair[:,1]))
    left=budget-first
    controls=[]
    powers=[first]
    while left>1.e-14:
        z=np.vdot(pair[:,0],pair[:,1])
        r=abs(z)
        if r<1.e-12:break
        p=min(left,r/d,(1-r)/2)
        assert 0<p and p*(2-r*d)<=1-r*r+1.e-12
        # e^(i beta) makes e^(i beta) * (1-phase) parallel to z.
        rel=(z/r)*(d/delta)
        h=(z-p*rel)/(1-p)
        assert abs(h)<=1+1.e-12
        u=sqrt(1-p)
        target=np.array([[u,u*h],[0,u*sqrt(max(0,1-abs(h)**2))],
                         [sqrt(p),sqrt(p)*rel]],complex)
        near(target.conj().T@target,pair.conj().T@pair)
        U=frame(target)@frame(pair).conj().T
        near(U.conj().T@U,np.eye(3))
        near(U@pair,target)
        controls.append(U)
        powers.append(p)
        pair=target
        pair[2,1]*=phase
        znew=np.vdot(pair[:,0],pair[:,1])
        near(znew,(r-p*d)*z/r)
        left-=p
        assert len(controls)<512
    r=abs(np.vdot(pair[:,0],pair[:,1]))
    near(r,max(0,r1-d*(budget-first)))
    assert max(0,1-d*budget)-1.e-10<=r<=max(0,1-d*budget)+d*first+1.e-10
    assert sum(powers)*energy<=lam+1.e-10
    return initial,controls,np.array(powers),r

def replay(plan,phase,spread=0.):
    """Independent forward pass. Fourth mode tests a split high-packet phase."""
    initial,controls,powers,r=plan
    pair=np.zeros((4,2),complex)
    pair[:3,:]=initial[:,None]
    # The high-sector eigenvalues are phase * exp(+/-i spread).
    V=phase*np.array([[cos(spread),1j*sin(spread)],
                      [1j*sin(spread),cos(spread)]])
    near(V.conj().T@V,np.eye(2))
    cost=np.zeros(2)
    for k,p in enumerate(powers):
        if k:pair[:3]=controls[k-1]@pair[:3]
        before=np.vdot(pair[:,0],pair[:,1])
        prob=np.sum(abs(pair[2:])**2,axis=0)
        near(prob,p,1.e-9+2*k*abs(spread))
        cost+=energy*prob
        pair[2:,1]=V@pair[2:,1]
        after=np.vdot(pair[:,0],pair[:,1])
        assert abs(after-before)<=(abs(1-phase)+abs(spread))*sqrt(prob[0]*prob[1])+1.e-12
        near(np.linalg.norm(pair,axis=0),1.)
    n=len(powers)
    near(abs(after),r,1.e-9+n*abs(spread))
    near(cost,energy*sum(powers),1.e-9+energy*n*(n-1)*abs(spread))
    return sqrt(max(0,1-abs(after)**2)),cost

def cluster(A):
    n=ceil(A**.25)
    u=acosh(sqrt(A*s)/(2*n))
    # Same-cluster relative phases vanish. The n^2 cross terms survive.
    t=4*n*n*atan(sinh(2*u)/A)
    assert 0<t<2*s
    return np.exp(1j*t)

print('tan(s)=2s: s %.9f, slope %.9f, normalized threshold %.9f'%(s,C,1/C))
ideal=np.exp(2j*s)
tests=0
for lam in [.002,.05,.2,.4,1/C,.75,1.]:
    last=0.
    for seed in (.1,.001,.00001,.0000001):
        plan=setup(lam,ideal,seed)
        D,cost=replay(plan,ideal)
        assert max(cost)<=lam+1.e-9
        assert last<=D+1.e-9 and D<=envelope(lam)+1.e-9
        replay(plan,ideal,1.e-6)
        last=D
        tests+=1
    near(D,envelope(lam),2.e-7)
    print('lambda %.7f  limit %.9f  achieved %.9f'%(lam,envelope(lam),D))
print(tests,'schedules with explicit common unitaries and split-phase controls checked.')
for A in (10**4,10**8,10**12,10**16):
    phase=cluster(A)
    D,cost=replay(setup(.4,phase,1.e-6),phase)
    assert max(cost)<=.4+1.e-9
    assert D<=envelope(.4)+1.e-9
    print('A=%d  lambda=0.4  cluster distance %.9f'%(A,D))
near(D,envelope(.4),2.e-6)

# General one-query hybrid estimate. Random normalized entangled columns,
# normalized energy and independently sampled phases respecting t <= 2 E^2.
rng=np.random.default_rng(206)
for _ in range(2048):
    E=np.r_[0.,10**rng.uniform(-2,1,11)]
    t=2*E**2*rng.random(len(E))
    pair=rng.normal(size=(len(E),4,2))+1j*rng.normal(size=(len(E),4,2))
    pair/=np.linalg.norm(pair,axis=(0,1))
    a,b=pair[:,:,0],pair[:,:,1]
    diff=np.vdot(a,(1-np.exp(1j*t))[:,None]*b)
    Ex,Ey=np.sum(E[:,None,None]*abs(pair)**2,axis=(0,1))
    assert abs(diff)<=C*sqrt(Ex*Ey)+1.e-12
print('2048 entangled input pairs obeyed the hybrid overlap bound.')

