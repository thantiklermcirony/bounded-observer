"""R366. Check signs, moments, spectral widths and their preparation assumptions."""
from functools import reduce
import numpy as np
I=np.eye(2)
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
def kron(*a):return reduce(np.kron,a)
def vec(w):return sum(a*M for a,M in zip(w,[X,Y,Z]))
def hid(u):
    return kron(vec(u[0]),I)+kron(I,vec(u[1]))
def width(u):
    v=np.linalg.eigvalsh(u)
    return (v[-1]-v[0])/2

rng=np.random.default_rng(3661)
def random_state():
    w=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
    z=w@w.conj().T+np.eye(4)
    return z/np.trace(z)

def probe(H,s,right,difference):
    # Endpoints first, then two hidden qubits.
    A=X/2 if difference else (I+X)/2
    h=kron(I/2,A,s) if right else kron(A,I/2,s)
    read=kron(I,Y,np.eye(4)) if right else kron(Y,I,np.eye(4))
    return (-1j*read@(H@h-h@H)).reshape(4,4,4,4).trace(axis1=0,axis2=2)

def sigma(a,b):
    # t^4 coefficient of log(normalized trace of exp(t M)) for centered M.
    def fourth(m):
        t=np.trace(m@m)/4
        return np.trace(np.linalg.matrix_power(m,4))/96-t*t/8
    return (fourth(a+b)+fourth(a-b))/2-fourth(a)-fourth(b)

def run(i):
    a,b=rng.normal(size=(2,2,3))
    if i%4==0:a[1]=b[0]=0
    if i%4==1:b=a
    if i%4==2:b=-a
    A,B=hid(a),hid(b)
    expected=-sum(x@x*(y@y)+2*(x@y)**2 for x,y in zip(a,b))/6
    assert abs(sigma(A,B)-expected)<1e-10
    assert (abs(expected)<1e-10)==(i%4==0)
    A+=.7*np.eye(4)
    B-=.1*np.eye(4)
    deficits=[width(A)+width(B)-width(A+s*B) for s in [-1,1]]
    assert min(deficits)>-1e-12 and (max(deficits)<1e-9)==(i%4==0)
    junk=lambda:hid(rng.normal(size=(2,3)))
    H=kron(Z,I,A)+kron(I,Z,B)+kron(Y,I,junk())+kron(I,Y,junk())
    H+=kron(X,I,junk())+kron(I,X,junk())+kron(I,I,Y,X)
    rho=random_state()
    # The naive unsigned preparation leaves the unwanted Y commutator.
    assert np.linalg.norm(probe(H,rho,False,False)-(A@rho+rho@A))>1e-6
    for l,r in [(1,0),(0,1),(1,1),(1,-1)]:
        T=l*A+r*B
        s=rho
        for n in range(1,8):
            z=(l*probe(H,s,False,True)+r*probe(H,s,True,True))/2
            assert np.allclose(z,(T@s+s@T)/2,atol=1e-9)
            assert abs(np.trace(z)-np.trace(rho@np.linalg.matrix_power(T,n)))<2e-8
            s=z

for i in range(48):run(i)
print('48 width and fourth-moment cases including parallel, opposite and disjoint couplings.')
print('1344 signed moment checks passed. Omitting the preparation sign failed in 48 controls.')

def pauli(w):return kron(*(dict(I=I,X=X,Y=Y,Z=Z)[c] for c in w))
u=sum(map(pauli,['XZIII','IZIII','IXIII','IZYII','IIXXI','IIIZI','IIIXY']))
v=sum(map(pauli,['XZIII','IZIII','IXIXI','IZYII','IIXXI','IZIZI','IIIXY']))
z=(I+Z)/2
w=pauli('IIIII')-kron(I,I-z,I,I-X,I)
for eps in [0,.125,.5,.875,1]:
    state=(1-eps)*kron(z,z,z)+eps*np.eye(8)/8
    delta=kron(X,state,z)
    assert np.array_equal(w@delta@w,delta)
    for h in (u,v):
        o=pauli('IIIIX')
        for _ in range(8):o=1j*(h@o-o@h)
        assert np.trace(o@delta)==1024*(1-eps)
print('Distance 4 vs 3. Five mixture weights including three full-rank signalling inputs.')

chain=pauli('ZXIII')+pauli('IZXII')+pauli('IIZXI')
c=chain+pauli('ZIIIZ')+pauli('IIIZZ')
d=chain+pauli('ZIIIZ')+pauli('IIIZI')
assert np.array_equal(c[::2,::2],d[::2,::2]) and not np.array_equal(c,d)
assert not c[1::2,::2].any() and not d[1::2,::2].any()
print('Distance 2 vs 3. Occupied-sector equality exact in the frozen-neighbour control.')
