"""Unbalanced stationary sources. All quantities are predictions or numerical checks."""
from inside import superop,vec,noise,ham,jump,mul,tr,lyap
import numpy as np
from numpy.linalg import solve,norm,eigvalsh
assert __debug__

I=np.eye(4)
u=vec(I)
rng=np.random.default_rng(1376)
def random_mat():
    return (rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))/3

def source(D,L,noises):
    k=L.conj().T@L
    J=jump(L)
    R=mul(k)-D
    F=J-R
    # Solve F_*rho=0 at unit trace using a rank-one shift
    rho=solve(np.outer(u,u)-F.conj().T,u).reshape(4,4)
    assert norm(F.conj().T@vec(rho))<1e-9 and min(eigvalsh(rho))>0
    assert abs(np.trace(rho)-1)<1e-10
    sigma=L@rho@L.conj().T
    delta=sigma-(k@rho+rho@k)/2
    b=tr(sigma)
    d=sum(abs(eigvalsh(delta)))/(2*b)
    g=tr(k@sigma)/b**2
    assert abs(-tr(k@delta)/b**2-(tr(rho@k@k)/b**2-g))<1e-10
    # P is the time integral of |Y><Y|
    P=lyap(R,np.outer(u,u))
    a=vec(sigma)/b
    T=np.eye(16)-np.outer(u,a.conj())
    mass=np.vdot(a,P@a).real
    surplus=.5-b*mass
    diff=np.vdot(vec(delta),P@a).real
    positive=tr(superop(lambda x:k@x@rho+x@sigma)@T@P@T.conj().T)
    for N in noises:
        lift=superop(lambda x:N@x-x@N)
        positive+=tr(superop(lambda x:x@rho)@lift@P@lift.conj().T)
    assert abs(surplus-(positive/2-diff))<1e-9
    assert surplus>=-d-1e-10 and positive>=-1e-10
    return a,R,b,d,g,surplus+.5

def make():
    h=random_mat()
    noises=[random_mat() for _ in range(2)]
    return source(ham(h+h.conj().T)+sum(noise(n) for n in noises),random_mat(),noises)

def crossing(one,two):
    a,R,b,d,_,_=one
    c,L,e,f,_,_=two
    P=solve(np.kron(R,np.eye(16))+np.kron(np.eye(16),L),np.kron(u,u))
    p=1-2*b*e/(b+e)*np.vdot(np.kron(a,c),P).real
    assert p>=1-np.sqrt(b*e*(1+2*d)*(1+2*f))/(b+e)-1e-9
    assert p>=.5-(d+f)/2-1e-9

# Directed four-cycle with alternating marked and unmarked transitions.
# A single jump combines two transitions with disjoint heads and tails.
l=np.zeros((4,4))
n=np.zeros((4,4))
l[1,0]=l[3,2]=1
n[2,1]=n[0,3]=1
# Separate dephasing terms ensure a unique stationary state without changing
# the wait distribution, which depends only on the diagonal.
ns=[n]+[np.diag(row) for row in I]
res=source(sum(noise(t) for t in ns),l,ns)
assert np.allclose(res[2:],[.5,1,0,.375])
print('Two-stage process. Rate, imbalance, zero-delay correlation, repeat probability',
      *[format(x,'.5f') for x in res[2:]])
samples=[make() for _ in range(200)]
for a,b in zip(samples[::2],samples[1::2]):
    crossing(a,b)
print('200 stationary quantum sources passed the unbalanced energy identity and deficit bound.')
print('100 different-device comparisons passed both bounds.')
print('Published fit 0.40 with quoted uncertainty 0.02. Minimum projection at central / upper value',
      format(1-.40,'.2f'),format(1-.42,'.2f'))
