"""Neutral absorption, propagation fronts, finite reversal flags and controls."""
from math import pi
from fractions import Fraction
import numpy as np
from numpy.linalg import eigh, eigvalsh, norm

I = np.eye(2, dtype=complex)
X = np.array([[0,1],[1,0]], complex)
Z = np.diag([1.,-1.]).astype(complex)
Y = 1j*X@Z
S = (X,Y,Z)
rng = np.random.default_rng(579)

def kron(x,y,z):
    return np.kron(np.kron(x,y),z)

def trace(x):
    return np.trace(x)/len(x)

def dist(x):
    return norm(x)/np.sqrt(len(x))

def osc(h,t):
    a,V=eigh(h)
    return (V*np.exp(-1j*t*a))@V.conj().T

def cosine(h,t):
    c=osc(h,t)
    return (c+c.conj().T)/2

def residual(M,B,h):
    f=eigvalsh(M+h*B)
    g=eigvalsh(M-h*B)
    e=eigvalsh(B)
    r=len(M)//2
    return np.array([f[r]-g[r-1]-2*h*e[-1],g[r]-f[r-1]+2*h*e[0]])

def blocks(M,B):
    w,U=eigh(B)
    return [V.conj().T@M@V for V in [U[:,w>0],U[:,w<0]]]

def trial(M,B,h,t):
    D=len(M)
    L=M+h*B
    R=M-h*B
    paths=[osc(L,t),osc(L,-t),-osc(R,t),-osc(R,-t)]
    # Index j=0..3 is the programme arm. The initial and final uniform
    # programme overlaps contribute 1/2 each. The Choi state is normalized.
    state=np.stack([np.kron(U,np.eye(D))@np.eye(D).ravel()/np.sqrt(D) for U in paths])/2
    assert abs(norm(state)-1)<1e-11
    outcome=state.sum(axis=0)/2
    prob=norm(outcome)**2
    assert abs(prob-dist(cosine(L,t)-cosine(R,t))**2/4)<1e-12
    r=t*max(norm(L,2),norm(R,2))
    assert 0<r<pi
    defect=dist(M@B+B@M)
    expected=t**2*h*defect/2
    assert np.sin(r)/r*expected < np.sqrt(prob)+1e-10
    assert np.sqrt(prob) < expected+1e-10
    return prob

G=[kron(X,s,I) for s in S]
I8=np.eye(8)
beta=kron(Z,I,I)
J=kron(Y,I,Z)
def pencil(v):
    return sum(x*g for x,g in zip(v,G))

# A rational obstruction with exact threshold h=18.
m,d,eta=map(Fraction,[13,3,4])
r2=d*d+eta*eta
threshold=(m*m-r2)/(2*eta)
assert threshold==18
for numerator in range(1,201):
    p=Fraction(numerator,5)
    assert ((m*m+r2)**2>=4*(m*m*r2+eta*eta*p*p))==(p<=threshold)
m,d,eta=map(float,[m,d,eta])
M=kron(Z,I,m*I+d*Z)+eta*kron(I,I,X)
assert norm(M@J+J@M)<1e-12
for g in G:
    assert norm(g@J+J@g)<1e-12 and norm(beta@g+g@beta)<1e-12
    assert abs(trace(M@g))<1e-12
assert norm(M@beta-beta@M)<1e-12
eqs=np.vstack([np.kron(B,I8)-np.kron(I8,B.T) for B in [M,*G]])
assert np.linalg.matrix_rank(eqs,tol=1e-9)==63
print("Irreducible dimension 8, exact integer threshold",threshold,"(200 rational comparisons)")
print("momentum, neutral gap minus front, cosine flag at time 0.075")
for h in [1,8,17,18,19,20]:
    v=G[2]
    loss=residual(M,v,h)
    rad=np.sqrt(m*m*25+eta*eta*h*h)
    bands=np.sqrt(h*h+m*m+25+np.array([-2,2])*rad)
    assert np.allclose(loss,2*(bands[0]-h))
    prob=trial(M,v,h,.075)
    assert abs(prob-(eta*h/(2*rad))**2*np.diff(np.cos(.075*bands))[0]**2)<1e-12
    print("%2d  %+.8f  %.9f"%(h,loss[0],prob))
for _ in range(100):
    v=rng.normal(size=3)
    p=pencil(v)
    assert norm(p@p-v@v*I8)<1e-11
    assert norm(eigvalsh(M+p)-eigvalsh(M-p))<1e-10
    assert trial(M,p,.5,.08)>0
print("100 oblique opposite spectra identical while all interference flags detect the difference")
front=blocks(M,G[0])
assert abs(sum(abs(trace(osc(C,.1))) for C in front)/2-np.cos(.4))<1e-11
print("Total absolute normalized front amplitudes at t=0.1: %.9f"%np.cos(.4))
# Aliases in time and in direction selection.
U=osc(M,pi)
assert norm(U-I8)<1e-11
assert norm(M@G[0]+G[0]@M)>1
assert abs(abs(trace(G[0]@U@G[0]@U))-1)<1e-11
assert abs(sum(abs(trace(osc(C,pi/eta))) for C in front)/2-1)<1e-11
A=np.diag([1,1,-2])
B=np.diag([1,-2,1])
assert [len(np.unique(np.diag(P))) for P in [A,B,A+B,A-B]]==[2,2,2,3]
print("Temporal alias controls passed. A,B,A+B each have two slopes while A-B has three.")
# Kinematic passivity for a translated massive cone, origin identified by trace.
z0=np.array([.14,-.6,.2])
T=1.2*I8+pencil(z0)+kron(Z,I,np.diag([2.,3.]))
origin=trace(T)*I8+sum(trace(T@g)*g for g in G)
assert norm(T-origin-kron(Z,I,np.diag([2.,3.])))<1e-12
for _ in range(100):
    v=rng.normal(size=3)
    v/=norm(v)
    g=pencil(v)
    assert min(residual(T,g,rng.uniform(.1,50)))>=-1e-11
    assert trial(T-origin,g,.7,.13)<1e-24
print("Translated two-mass cone, 100 neutral and calibrated flag controls passed")
# Random Hermitian rest terms. Quantitative estimates in both directions.
for _ in range(250):
    v=rng.normal(size=3)
    g=pencil(v/norm(v))
    A=rng.normal(size=(8,8))+1j*rng.normal(size=(8,8))
    A=(A+A.conj().T)/2
    w=np.ptp(eigvalsh(A))
    h=w+rng.uniform(1,100)
    c=blocks(A,g)
    widths=np.array([np.ptp(eigvalsh(z)) for z in c])
    gap=2*h-w
    # The off-diagonal block is bounded by w/2 after recentering.
    slack=np.sqrt(gap*gap+w*w)-gap
    deficits=residual(A,g,h)
    assert min(deficits+widths)>=-1e-10
    assert max(deficits+widths)<=slack+1e-10
    assert min(residual(A,g,h/2)-deficits)>=-1e-10
    A-=trace(A)*I8+sum(trace(A*b)*b for b in G)
    rem=A.copy()
    echo,spread=0.,0.
    t=.7/(1+norm(A,2))
    U=osc(A,t)
    for b in G:
        rem=(rem-b@rem@b)/2
        a2=dist(A@b+b@A)**2
        s=1-abs(trace(b@U@b@U))**2
        assert 4*t*t*a2/pi**2-1e-10<=s<=t*t*a2+1e-10
        echo+=s
        spread+=max(np.ptp(eigvalsh(x)) for x in blocks(A,b))**2
    assert dist(A-rem)**2<=pi**2*echo/(16*t*t)+1e-10
    assert dist(A-rem)**2<=spread/4+1e-10
    assert all(norm(rem@b+b@rem)<1e-10 for b in G)
    trial(A,g,.6,t)
print("250 random pencils passed the finite gap, echo, cosine and projection bounds")
