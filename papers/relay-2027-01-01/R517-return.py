"""R517. Positive and completely positive steps near the trine clock.
Numerical stability examples, no hardware data. Python 3 and NumPy.
"""
from math import pi,cos,sin,sqrt
import numpy as np
from fractions import Fraction as Q
if not __debug__:
    raise RuntimeError("Enable assertions.")

norm=np.linalg.norm
I=np.eye(2,dtype=complex)
P=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
def unit(a):
    return np.array([cos(a),sin(a),0])
def affine_choi(M,d):
    # Unnormalized Choi matrix of linear extension to complex matrices.
    return (np.kron(I,I+np.einsum("i,ijk->jk",d,P))+
            sum(np.kron(P[j].T,np.einsum("i,ijk->jk",M[:,j],P)) for j in range(3)))/2
def frame(p,q):
    u,v=(p+q)/norm(p+q),(p-q)/norm(p-q)
    return np.stack((u,v,np.cross(u,v)),axis=1)
def distance(p,q):
    return norm(p-q)/2
def check(p,q,r,z,h):
    s=norm(q-r)/norm(p-q)
    assert distance(z,p)<=h+1.5*sqrt(max(0,1-s*s))+1e-9
    assert distance(z,p)<=4*sqrt(h)+1e-10
    assert abs(h*h-(norm(p+q+r)**2+sum(1-x@x for x in (p,q,r))))<2e-14
def tilted(theta):
    p,q,r=unit(-2*pi/3-theta),unit(0),unit(2*pi/3-theta)
    U,V=frame(p,q),frame(q,r)
    a,b,_=U.T@p
    c,d,_=V.T@q
    s=d/b
    t=s*s*a/c
    v=sqrt(s*s-t*t)
    M=V@np.array([[t,0,0],[0,s,0],[v,0,0]])@U.T
    off=V@np.array([c-t*a,0,-v*a])
    assert np.allclose(M@p+off,q,atol=1e-13,rtol=0)
    assert np.allclose(M@q+off,r,atol=1e-13,rtol=0)
    assert norm(M.T@off)<1e-13 and abs(norm(off)**2+s*s-1)<1e-13
    assert abs(np.linalg.svd(M,compute_uv=False)[0]-s)<1e-13
    choi=min(np.linalg.eigvalsh(affine_choi(M,off)))
    assert choi<-.1
    # Test a single coherent two-level reference in the p,q plane.
    def step_noncp(A):
        out=M@np.array([np.trace(A@j) for j in P])+np.trace(A)*off
        return (np.trace(A)*I+np.einsum('i,ijk->jk',out,P))/2
    def k(phi):
        return np.array([1,np.exp(1j*phi)])/sqrt(2)
    e,f,g=k(-2*pi/3-theta),k(0),k(2*pi/3-theta)
    f=f*np.exp(-1j*np.angle(np.vdot(e,f)))
    g=g*np.exp(-1j*np.angle(np.vdot(f,g)))
    def outer(x,y):
        return np.outer(x,y.conj())
    H=step_noncp(outer(e,f))
    block=np.block([[step_noncp(outer(e,e)),H],[H.conj().T,step_noncp(outer(f,f))]])
    eta=-np.minimum(0,np.linalg.eigvalsh(block)).sum()
    assert eta>0
    left=eta+2*sqrt((1+eta)*eta)
    a0,b0=np.vdot(e,f).real,np.vdot(f,g).real
    assert sum(np.linalg.svd(H-outer(f,g),compute_uv=False))<=left+(left+abs(a0-b0))/b0
    z=M@r+off
    h=2*sin(theta/2)
    check(p,q,r,z,h)
    return distance(z,p),h,choi

print("Positive map: theta, h, return distance, distance/sqrt(h), Choi minimum")
for theta in [.01,.001,.0001,.00001,.000001]:
    error,h,choi=tilted(theta)
    print(f"{theta:.6f} {h:.8f} {error:.8f} {error/sqrt(h):.7f} {choi:.6f}")
assert error>18*h
print("Single-reference inconsistency and defect bound checked for all five positive maps.")
print("Unitary: theta, h, return distance, distance/h")
for theta in [.01,.001,.0001,.00001,.000001]:
    p,q,r,z=[unit(j*(2*pi/3+theta)) for j in range(4)]
    h=abs(1+2*cos(2*pi/3+theta))
    check(p,q,r,z,h)
    error=distance(z,p)
    assert error<=18*h
    print(f"{theta:.6f} {h:.8f} {error:.8f} {error/h:.7f}")
assert abs(error/h-sqrt(3)/2)<2e-6

# Independent check on noisy channels. Mix the rotation with replacement by a random state.
rng=np.random.default_rng(517)
for _ in range(500):
    eps=10.**rng.uniform(-10,-4.5)
    ang=2*pi/3+rng.uniform(-.01,.01)
    L=(1-eps)*np.array([[cos(ang),-sin(ang),0],[sin(ang),cos(ang),0],[0,0,1]])
    u=rng.normal(size=3)
    off=eps*u/max(1.,norm(u))
    assert np.linalg.eigvalsh(affine_choi(L,off)).min()>-1e-12
    p=(1-eps)*unit(rng.uniform(0,2*pi))
    q=L@p+off
    r=L@q+off
    z=L@r+off
    h=sqrt(norm(p+q+r)**2+sum(1-x@x for x in (p,q,r)))
    check(p,q,r,z,h)
    assert h<.0625 and distance(z,p)<=18*h
print("500 noisy quantum channels passed.")

# Exact hidden-label rival, mixtures of two valid swap comparators.
# For the distinct initial labels the block comparator has zero signed return.
for eps in (Q(1,10),Q(1,1000),Q(1,1000000)):
    C=-(1-eps)**2/8
    assert C+Q(1,8)==eps*(2-eps)/8 and 1-Q(1,4)*(1-eps)>=Q(3,4)
print("Hidden-label example: deficits vanish, final sign-mean error stays at least 3/4.")

def norm1(X):
    return sum(np.linalg.svd(X,compute_uv=False))
def ket(a):
    return np.array([cos(a/2),sin(a/2)])
def proj(u):
    return np.outer(u,u.conj())
def overlap(X,Y):
    return np.trace(X@Y).real
def product(X,Y):
    return (X@Y+Y@X)/2
def block(p,i):
    x=np.zeros((3,2,2))
    x[i]=p
    return x
def labels(X,Y,eps):
    hidden=block(product(sum(X),sum(Y)),0)
    visible=np.array([product(x,y) for x,y in zip(X,Y)])
    return (1-eps)*hidden+eps*visible
def mass(X):
    return np.trace(sum(X))
ks=[proj(ket(i*2*pi/3)) for i in range(3)]
def step(X):
    return sum(np.trace(X[i])*block(ks[min(i+1,2)],min(i+1,2)) for i in range(3))
X,Y,Z=[block(ks[i],i) for i in range(3)]
assert np.allclose(step(X),Y) and np.allclose(step(Y),Z) and np.allclose(step(Z),Z)
for eps in [.1,.01,1e-6]:
    z=mass(labels(labels(X,Y,eps),Z,eps))
    assert abs(z+(1-eps)**2/8)<1e-14
    assert abs(mass(labels(step(Z),X,eps))-(1-eps)/4)<1e-14
print("Hidden-label block matrices checked.")
# Independent test in larger dimension. A small replacement term plus unitary motion.
# All calculations use the full ambient matrices.
def leading(X):
    return np.linalg.eigh(X)[1][:,-1]
def span(u,v):
    U=np.linalg.qr(np.column_stack([u,v]))[0]
    return U@U.conj().T
def randomket(n):
    m=rng.standard_normal(n)+1j*rng.standard_normal(n)
    return m/norm(m)
def verify_channel(n):
    h=rng.uniform(.0001,.001)
    a=pi/3+h
    U=np.eye(n,dtype=complex)
    U[:2,:2]=[[cos(a),-sin(a)],[sin(a),cos(a)]]
    U[2:,2:]=np.linalg.qr(rng.standard_normal((n-2,n-2))+1j*rng.standard_normal((n-2,n-2)))[0]
    W=proj(randomket(n))
    t=rng.uniform(1e-9,1e-7)
    def T(x):
        return (1-t)*(U@x@U.conj().T)+t*np.trace(x)*W
    u=np.eye(n)[:,0]+h*randomket(n)
    X=(1-2*t)*proj(u/norm(u))+2*t*W
    Y=T(X)
    Z=T(Y)
    delta=overlap(product(X,Y),Z)+1/8
    p,q,r=[leading(H) for H in (X,Y,Z)]
    A,B,C=[proj(v) for v in (p,q,r)]
    D=overlap(product(A,B),C)+1/8
    assert delta<=1/96 and D<=delta/(1-24*delta)+1e-14
    S=A+B+C
    k=sqrt(6*D)
    assert k<1/12
    a,b=abs(np.vdot(p,q)),abs(np.vdot(q,r))
    q=q*np.exp(-1j*np.angle(np.vdot(p,q)))
    r=r*np.exp(-1j*np.angle(np.vdot(q,r)))
    assert abs(np.vdot(p,q)-a)+abs(np.vdot(q,r)-b)<1e-13
    assert max(abs(a-.5),abs(b-.5))<=sqrt(2*D)+1e-12
    H=T(np.outer(p,q.conj()))
    joint=np.block([[T(A),H],[H.conj().T,T(B)]])
    assert np.linalg.eigvalsh(joint)[0]>-1e-12
    assert 1/3<a<2/3 and 1/3<b<2/3
    M,N=span(p,q),span(q,r)
    for W0 in [M,N]:
        assert norm1(S-1.5*W0)<=sqrt(10)*k+1e-12
    E=norm1(T(A)-B)+norm1(T(B)-C)
    assert E<=96*delta+1e-12
    w=2*sqrt(48*delta)
    L=w+(w+abs(a-b))/b
    assert norm1(H-np.outer(q,r.conj()))<=L+1e-12
    cap=(E+2*a*L+2*abs(a-b)+2*abs(a*a-b*b))/(1-a*a)
    actual=norm1(T(M)-N)
    assert actual<=cap+1e-12
    tau=norm1(T((A-B)/norm1(A-B))-(B-C)/norm1(B-C))
    assert actual<=8*sqrt(tau)+1e-12
    bound=2*(48*delta+sqrt(10)*k)+1.5*cap
    assert norm1(T(Z)-X)<=bound+1e-12
for n in [3,4,8,16]:
    for _ in range(50):
        verify_channel(n)
print("200 higher-dimensional mixed-input channel checks passed in dimensions 3, 4, 8 and 16.")
