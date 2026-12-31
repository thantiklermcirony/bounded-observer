"""Verify the protected-reference inequality by independent evaluations. NumPy only."""
import numpy as np
from itertools import product
from math import sqrt
if not __debug__:
    raise RuntimeError("Assertions must be enabled.")
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.])
P=[X,Y,Z]
I=np.eye(2)
k=np.kron
om=np.array([1,0,0,1])/sqrt(2)
sm=np.array([0,1,-1,0])/sqrt(2)
bell=np.outer(om,om)
w=np.eye(4)/4
tr=lambda a:np.trace(a).real
eig=lambda a:np.linalg.eigvalsh(a)[0]
def partial(a):
    return np.trace(a.reshape(2,2,2,2),axis1=0,axis2=2)

def choi(T):
    u=np.eye(2)
    return np.block([[T(np.outer(a,b)) for b in u] for a in u])/2

def J(a,b):
    return (a@b+b@a)/2

u=[k(a,I)/4 for a in P]
v=[k(I,a.T)/4 for a in P]
c=[k(a,a.T)/4 for a in P]
assert tr(J(c[0],c[1])@c[2])==1/16
parity=[e for e in product([-1,1],repeat=3) if np.prod(e)==1]
def B(e):
    return w+sum(i*x for i,x in zip(e,c))
def records(i,a,b):
    return w+a*u[i]+b*v[i]+a*b*c[i]
for e in parity:
    z=B(e)
    assert tr(z)==1 and np.allclose(z@z,z)
    a=1/3
    state=w+a*(z-w)
    for _ in range(9):
        out=state+state@state
        state=out/tr(out)
        a=(6*a+2*a*a)/(5+3*a*a)
        assert np.allclose(state,w+a*(z-w))

def verify(F):
    T=lambda a:partial(F(k(I/2,a)))
    A=choi(T)
    errors=[]
    mirror=[]
    q=[1,-1,1]
    measured=[]
    E=[]
    slack=0.
    for i,U in enumerate(P):
        S=lambda a:partial(k(U,I)@F(k(U/2,a)))
        E.append(choi(lambda a:(T(a)-S(a))/2))
        errors.append(sum(tr(k((I-s*U)/2,I)@F(w+s*u[i]))/2 for s in (-1,1)))
        mirror.append(sum(tr((I-s*U)@T((I+s*U.T)/2))/4 for s in (-1,1)))
        for s in (-1,1):
            measured.extend((tr(F(w+s*u[i])@(w-s*u[i])),tr(F(w+s*v[i])@(w-q[i]*s*v[i]))))
            for t in (-1,1):
                slack+=tr(F(records(i,s,t))@records(i,-s,-q[i]*t))/4
    for e in parity:
        slack+=tr(F(B(e))@B(-np.array(e)*q))/4
    L=sum(errors)
    m=sum(measured)/12
    assert abs(m-1/12-slack/6)<1.e-11 and slack>=-1.e-11
    assert abs(m-(L+sum(mirror))/12)<1.e-11
    assert abs(sm@A@sm-(sum(mirror)-1)/2)<1.e-11
    JE=sum(E)/3
    M=2*partial(JE)
    delta=2*JE-k(I,M)/2
    assert abs(tr(M)-2*L/3)<1.e-11
    assert eig(A-delta)>-1.e-11 and eig(delta)>=-L/2-1.e-11
    assert eig(A)>=-L/2-1.e-11
    assert eig((A+2*L*w)/(1+2*L))>=-1.e-11
    return L,eig(A),m

print("p, total loss, Choi minimum, plus probability")
for p in [0,.01,.1,.5,1.]:
    L,g,m=verify(lambda a:(1-p)*a+p*a.T)
    assert abs(L-p)+abs(g+p/2)+abs(m-1/12)<1.e-12
    print(f"{p:.2f} {L:.5f} {g:.5f} {(1+m)/2:.8f}".replace("-0.00000 ","0.00000 "))

rng=np.random.default_rng(518)
def unitary():
    q,r=np.linalg.qr(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))
    return q
def channel():
    K=rng.normal(size=(12,4))+1j*rng.normal(size=(12,4))
    return np.linalg.qr(K)[0].reshape(3,4,4)
for i in range(240):
    K=channel()
    U=unitary()
    p=rng.random()
    def F(a):
        return (1-p)*sum(v@a@v.conj().T for v in K)+p*(U@a.T@U.conj().T)
    verify(F)
# Another positive map on the joint algebra, using an antisymmetric unitary.
W=k(1j*Y,I)
assert np.allclose(W.T,-W)
verify(lambda a:(np.trace(a)*np.eye(4)-a-W@a.T@W.conj().T)/2)
print("240 mixed maps and an antisymmetric-unitary reduction map passed.")
print("All mirror slack identities, Bell-ray iterations and Choi repairs passed.")
