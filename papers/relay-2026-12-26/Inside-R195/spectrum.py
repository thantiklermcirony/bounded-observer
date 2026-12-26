"""R195. Test a finite Hermitian pencil by the shape of its frequency spectrum."""
from fractions import Fraction as F
import math
import numpy as np

rng = np.random.default_rng(1951226)
D = np.diag([1., -1.])
X = np.array([[0.,1.],[1.,0.]])
Y = np.array([[0.,-1j],[1j,0.]])
G = np.array([np.kron(X,m) for m in (X,Y,D)])
beta = np.kron(D,np.eye(2))
def herm(n):
    v = rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    return (v + v.conj().T)/2

def close(x,y):
    assert np.allclose(x,y,rtol=1e-10,atol=1e-10), (x,y)

def block(*m):
    q = sum(len(v) for v in m)
    r = np.zeros((q,q),complex)
    i = 0
    for v in m:
        r[i:i+len(v),i:i+len(v)] = v
        i += len(v)
    return r

def tr(m):
    assert abs(np.trace(m).imag)<1e-8
    return float(np.trace(m).real)

def ray(B,A,t):
    H = np.eye(len(B))+t*A
    s,V = np.linalg.eigh(H)
    assert min(s)>0
    T = (V * s**(-.5)) @ V.conj().T
    f = np.linalg.eigvalsh(T@B@T)
    # Independent readout with one arbitrary nonzero gain per spectrum
    return f * math.exp(rng.uniform(-4,4))

def log_shape(f):
    z = np.asarray(f)**(-2.)
    return np.log(z).mean()-math.log(z.mean())

def compare(B,A,l,h):
    R = np.linalg.inv(B)
    assert 0<l<h
    close(tr(R@R@A),0)
    q = -tr(R@A@R@A)/tr(R@R)
    u = np.linalg.eigvalsh(A)**2
    assert h*max(u)<1 and h*q<1
    def L(s):
        a = log_shape(ray(B,A,math.sqrt(s)))
        b = log_shape(ray(B,A,-math.sqrt(s)))
        c = log_shape(ray(B,A,0))
        y = (a+b-2*c)/2
        close(y,np.log(1-s*u).mean()-math.log(1-s*q))
        return y
    small,large = L(l),L(h)
    w = (l*(1-h*q))/(h*(1-l*q))
    gap = small-w*large
    assert 0<w<1 and gap>=-1e-11
    bound = max(1.,1-h*q)/h*math.sqrt(2*max(gap,0)/(w*(1-w)))
    assert np.linalg.norm(u-q)/np.sqrt(len(B))<=bound+1e-10
    anti = np.linalg.norm(A@R+R@A)**2/np.linalg.norm(R)**2
    assert anti <= 2*max(abs(u-q))+1e-9
    return q,small,large,gap

for r in range(2,11):
    for _ in range(50):
        U = np.linalg.qr(herm(r))[0]
        b = rng.uniform(.2,4,r)*rng.choice([-1,1],r)
        B = (U*b)@U.conj().T
        R = np.linalg.inv(B)
        A = herm(r)
        A -= np.eye(r)*(tr(R@R@A)/tr(R@R))
        A *= rng.uniform(.2,.975)/np.linalg.norm(A,2)
        q,small,large,gap = compare(B,A,.24,1)
        assert gap>1e-11
print("450 random centered pencils passed the determinant identity and finite-error bounds.")

rays = list(np.eye(3))+[np.eye(3)[i]+np.eye(3)[j] for i,j in [(0,1),(1,2),(2,0)]]
for _ in range(30):
    T = rng.normal(size=(3,3))
    T /= np.linalg.norm(T)*1.6
    gram = T.T@T
    U = np.linalg.qr(herm(8))[0]
    B = U@block(beta,2*beta)@U.conj().T
    for v in rays:
        a = np.tensordot(T@v,G,axes=1)
        A = U@block(a,a)@U.conj().T
        close(compare(B,A,.25,1),(v@gram@v,0,0,0))
print("30 oblique three-dimensional models passed all six directional tests with changing gains.")

# Exact one-radius imitation. Squared slopes and two rest magnitudes.
u,v = F(24,25),F(9,25)
q = (4*u+v)/5
assert q==F(21,25)
assert (1-u)*(1-v)==(1-q)**2
assert 1/(1-u)==F(25,4)*4 and 4/(1-v)==F(25,4)
s = F(1,4)
assert (1-s*u)*(1-s*v)>(1-s*q)**2
A,B = block(math.sqrt(u)*X,math.sqrt(v)*X), block(D,2*D)
q,L1,L2,gap = compare(B,A,.25,1.)
close((q,L2),(.84,0))
P = np.kron(X,np.eye(2))
for sign in [-1,1]:
    H = 2.5*(np.eye(4)+sign*A)
    d,V = np.linalg.eigh(H)
    S = P@((V*np.sqrt(d))@V.conj().T)
    close(S.conj().T@S,H)
    close(S.conj().T@B@S,B)
    for t in [0.,.5,1.]:
        f = ray(B,A,sign*t)
        for part in (f[[0,-1]],f[[1,-2]]):
            close(log_shape(part),0)
print("Two speeds. Opposite outer tilts pass, including exact rest-preserving transformations.")
print("Outer shape 0.800000. Inner shape %.6f, log change %.6f."%(0.8*math.exp(L1),L1))
print("Retaining just one opposite-frequency pair hides the mismatch at both radii.")
# Good diagonal tests, wrong angle between two directions in one sector.
dirs = [block(.5*G[0],.5*G[0]),block(.5*G[1],(G[0]+math.sqrt(3)*G[1])*.25),
        block(.5*G[2],.5*G[2])]
B = block(beta,2*beta)
miss = []
for v in rays:
    A = np.tensordot(v,dirs,axes=1)
    q,l,h,gap = compare(B,A,.25,1.)
    miss.append(gap>1e-10)
assert miss==[False,False,False,True,False,False]
print("Angle control passed five directions, failed only the mixed direction 1+2.")
# H(p)=B+A(p)+gamma(p)I. On p=-t Ehat, E=(1-t gamma)Ehat
for _ in range(90):
    A = dirs[0]
    gamma = rng.uniform(-.35,.35)
    t = rng.uniform(-1.,1.)
    def freqs(M,s):
        R = np.linalg.cholesky(np.eye(len(B))+s*M)
        P = np.linalg.inv(R)
        return np.linalg.eigvalsh(P@B@P.conj().T)
    close(freqs(A+gamma*np.eye(len(B)),t/(1-t*gamma)),(1-t*gamma)*freqs(A,t))
print("90 changes of drift convention preserved the spectral ratio on the remapped rays.")
