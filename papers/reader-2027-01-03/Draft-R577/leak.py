"""Finite calibration at the reference companion. Build directly from the marks."""
import numpy as np
from itertools import product
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.])
def adj(t):return t.conj().T
def check(a,b,eps=2e-11):assert np.max(abs(a-b))<eps,(a,b)
def spin(a,theta):return np.cos(theta)*I+1j*np.sin(theta)*a
def proj(A,x):return (I+x*A)/2
P=np.kron(np.array([[1],[1]])/np.sqrt(2.),I)
M=np.kron(np.array([[1],[-1]])/np.sqrt(2.),I)
R=P@(1j*Z)/np.sqrt(2.)+M/np.sqrt(2.)
check(adj(R)@R,I)
R0=R@adj(R)
marks=list(product([-1,1],repeat=3))
edges=[]
for a,b,c in marks:
    T=proj(X,a)@proj(Y,b)@proj(Z,c)
    edges.append(np.block([[0*I,T],[adj(T),0*I]]))
gates=np.array([sum(-1j*a*b*r[j]*t for r,t in zip(marks,edges) for a,b,c in [r]) for j in range(3)])
U=sum(-a*b*e for (a,b,c),e in zip(marks,edges))
check(U@R,R)
check((U+np.eye(4))/2,R0)
basis=[Y,X,Z]
for i in range(3):
    check(adj(gates[i])@gates[i],np.eye(4))
    check(adj(R)@gates[i]@R,1j*basis[i])
def run(D):
    cn=P@adj(P)+M@D@adj(M)
    H=(I+D)/2
    E=H-I
    check(adj(H)@H+adj(E)@E,I)
    prod=R.copy()
    failed=0*I
    for j in [1,0,2]:
        W=gates[j]@cn
        check(adj(R)@W@R,1j*basis[j]@H)
        failed+=adj(prod)@adj(W)@(np.eye(4)-R0)@W@prod
        prod=R0@W@prod
    prob=adj(prod)@prod
    check(prob+failed,I)
    p=np.trace(adj(E)@E).real/2
    low,high=np.linalg.eigvalsh(prob)
    assert 1-high>=p/3-1e-11 and 1-low<=6*p+1e-11
    return low,high
omega=np.exp(2j*np.pi/3)
for a,b in product(range(3),repeat=2):
    D=omega**a*proj(X,1)+omega**b*proj(X,-1)
    low,high=run(D)
    pred=[(1,1),(1/16,1/4),(1/64,1/64)][(a!=0)+(b!=0)]
    check(np.array([low,high]),np.array(pred))
    print('labels',a,b,'success interval %.6f %.6f'%(low,high))
rng=np.random.default_rng(7709)
for _ in range(320):
    Q,H=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))
    D=Q@np.diag(np.exp(1j*rng.uniform(-np.pi,np.pi,2)))@adj(Q)
    run(D)
    # Full unprojected triple of the generators in the two branches.
    k=rng.normal(size=3)
    terms=[np.exp(1j*k@r)*t for r,t in zip(marks,edges)]
    u=sum(terms)
    L=[sum(r[j]*t for r,t in zip(marks,terms))@adj(u) for j in range(3)]
    z=L[2]@L[0]@L[1]
    check((z-adj(z))/(2j),np.cos(2*k[1])*np.eye(4))
print('320 arbitrary unitaries passed the uniform bound over every input spin.')
print('320 independent twists matched the full signed triple identity.')
# Two projected calls can be blind to a phase on the orthogonal spin.
D=X
x=np.ones((2,1))/np.sqrt(2)
cn=P@adj(P)+M@D@adj(M)
prod=R@x
for j in [1,0]:
    prod=R0@gates[j]@cn@prod
    check(adj(prod)@prod,np.ones((1,1)))
print('D=X on the X-positive launch passes both first projections with certainty.')
