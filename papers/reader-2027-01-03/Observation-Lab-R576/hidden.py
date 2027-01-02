"""Conserved-record rivals. Independent finite matrix checks using NumPy."""
import numpy as np
import runpy
from pathlib import Path
base=Path(__file__).resolve().parents[1]/'Draft-R576'
s=runpy.run_path(str(base/'localmass.py'))
I=np.eye
X,Y,Z=s['X'],s['Y'],s['Z']
G=np.kron(np.ones(2),[1,0,0,1])/2
H=np.kron(np.ones(2),np.kron(X,I(2))@[1,0,0,1])/2
plus=(I(2)+X)/2
neg=(I(2)-X)/2
V=np.kron(np.ones((2,1))/np.sqrt(2),I(4))
T=np.kron(X,I(4))
letters={r:np.kron(s['step'](r),I(2)) for r in s['rays']}
def equal(A,B,tol=1e-12):
    assert np.max(abs(A-B))<tol
def clock(phi):
    return np.kron(plus+np.exp(1j*phi)*neg,I(4))
def pulse(n,k):
    return sum(np.kron(np.roll(I(n),r[0],axis=0)*np.exp(1j*np.dot(k,r)),M) for r,M in letters.items())
def calc(phi,n=3):
    U=pulse(n,[0,0,0])
    C=clock(phi)
    equal(C@G,G);equal(C@H,H)
    for r,M in letters.items():
        equal(M@C@G,M@G)
        for P in (X,Y,Z):
            Q=np.kron(I(4),P)
            equal(Q@M@C,M@C@Q)
    for j,P in enumerate([X,Y,Z]):
        L=V.conj().T@sum(r[j]*M@C for r,M in letters.items())@V
        equal(L,np.kron(P,I(2)))
    W=U@np.kron(I(n),C)
    evals=np.linalg.eigvals(W)
    slow=int(sum(abs(evals-1)<1e-9))
    gap=min(abs(np.angle(z)) for z in evals if abs(z-1)>1e-9)
    merged=np.kron(I(n),np.stack([G,H],axis=1))
    equal(U@merged,W@merged)
    equal(merged@merged.conj().T@U@merged,U@merged)
    J=np.kron(I(n),G[:,None])
    for a in np.linspace(0,np.pi,13):
        P=pulse(n,[0,a,0])
        Q=P@np.kron(I(n),C)
        equal(Q@J,P@J)
        equal(Q.conj().T@Q,I(n*8))
        v=Q@Q@J[:,0]
        b=np.sin(phi/2)**2
        e=np.sin(a)**2
        # Switch ordering after one tick by flipping the hidden branch.
        # Same-order product at a general twist gives a local term proportional to sin²(a),
        # with an additional X-orthogonal term arising from the Y rotation.
        coeff=(1+np.exp(1j*phi))/2
        swapped=(1-np.exp(1j*phi))/2
        p=abs(np.vdot(J[:,0],v))**2
        equal(p,b*e**2)
        if abs(a-np.pi/2)<1e-10:
            equal(np.linalg.norm(v[:8])**2,b)
        # Paired angles separated by their sign isolate the imaginary control.
        v0=(P@P@J[:,0])[:8]
        v1=(P@np.kron(I(n),T)@P@J[:,0])[:8]
        equal(v[:8],coeff*v0+swapped*v1)
    for a in np.linspace(-1.2,1.2,7):
        for b in np.linspace(-.7,.7,5):
            U1=pulse(n,[0,a,0])@np.kron(I(n),C)
            U2=pulse(n,[0,b,0])@np.kron(I(n),C)
            z=np.vdot(J[:,0],U2@U1@J[:,0])
            equal(z,-(1-np.exp(1j*phi))/2*np.sin(a)*np.sin(b))
    print('angle / pi % .7f  slow %d  next gap / pi %.7f  return %.9f'%(phi/np.pi,slow,gap/np.pi,np.sin(phi/2)**2))
    return slow,gap
for r in [0,.25,1/3,.5,2/3,-2/3,.75,.95,.999,1]:
    slow,gap=calc(np.pi*r)
    assert slow==(8 if r in (1/3,1) else 4)
    if r not in (1/3,1):
        assert abs(gap/np.pi-min(abs(r-x) for x in (-1,-1/3,1/3,1)))<1e-10
print('Four slow and one retained qubit hold at both 0 and 2pi/3. Endpoint pi doubles the slow sector.')
# Test recovery of an arbitrary spin completion from the four Bell amplitudes.
rng=np.random.default_rng(576)
Bp=np.array([1,0,0,1])/np.sqrt(2)
I2=np.eye(2)
J=np.kron(I(3),G[:,None])
Q=pulse(3,[0,np.pi/2,0])
U=pulse(3,[0,0,0])
for test in range(120):
    a=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
    L,vals,R=np.linalg.svd(a)
    D=L@R
    C=np.kron(plus,I(4))+np.kron(neg,np.kron(D,I2))
    W=Q@np.kron(I(3),C)
    v=(W@W@J[:,0])[:8]
    F=(Z@D@Z-I2)/2
    equal(v,V@np.kron(F,I2)@Bp)
    B=[I2,X,Y,Z]
    launch=[V@np.kron(P,I2)@Bp for P in B]
    O=sum(np.vdot(w,v)*P for w,P in zip(launch,B))
    equal(Z@(I2+2*O)@Z,D)
    equal(np.linalg.norm(v)**2,.5-.25*D.trace().real)
    ev=np.linalg.eigvals(U@np.kron(I(3),C))
    gap=min(abs(np.angle(z)) for z in ev if abs(z-1)>1e-9)
    assert np.linalg.norm(v)**2<=(1+np.cos(gap))/2+1e-10
print('120 arbitrary 2 by 2 completions, four complex amplitudes and the gap bound verified.')
# Fixed adjacent-axis samples witnessing trivial intersection of extreme kernels.
def exponential(P,t):return np.cos(t)*I2+1j*np.sin(t)*P
for axis in range(3):
    for sign in [-1,1]:
        R=[exponential(P,t) for P,t in zip([X,Y,Z],[.37,.62,.91])]
        R[axis]=(I2+sign*[X,Y,Z][axis])/2
        col=np.vstack([R[0]@R[1]@R[2],R[2]@R[1]@R[0]])
        assert np.linalg.matrix_rank(col)==2
print('All six extreme-coefficient stacked matrices have a full rank example.')
