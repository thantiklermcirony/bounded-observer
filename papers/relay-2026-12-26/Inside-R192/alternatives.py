"""R192. Hidden labels, affine sources and repeated returns. Synthetic inputs."""
from fractions import Fraction as F
from math import exp, pi, sin, sqrt
from itertools import permutations
import numpy as np


def root(s):
    return s*s/(2*(1+sqrt(1-s*s)))


def matrix(V,left,right):
    z=V(0)
    return [[((V(x)-z)/x-(V(y)-z)/y)/(x-y) for y in right] for x in left]


def exactdet(K):
    d=len(K)
    out=F(0)
    for p in permutations(range(d)):
        term=F(1)
        for i,j in enumerate(p):
            term*=K[i][j]*(-1)**sum(x>j for x in p[:i])
        out+=term
    return out


# Exact rationals. A sum of k quadratic-over-linear sources has rank at most k.
for k in range(1,6):
    def member(s):
        return sum((j+(j+1)*s)**2/(11+F(j)*s) for j in range(1,k+1))
    a=[F(j,10) for j in range(-k-1,0)]
    b=[F(j,10) for j in range(1,k+2)]
    assert exactdet(matrix(member,a,b))==0
    assert exactdet(matrix(member,a[:-1],b[:-1]))>0
print("Exact hidden-source rank checks through five branches")


rng=np.random.default_rng(14159)
count=0
for n in range(2,7):
    for j in range(24):
        def herm():
            x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            x=(x+x.conj().T)/2
            return x/np.linalg.norm(x,2)
        A=np.eye(n)+.2*herm()
        B=.9*herm()
        assert np.linalg.norm(A@B-B@A)>1e-8
        # Include nonzero source trace as well as oblique eigenvectors.
        def target(s):
            e=np.linalg.eigvalsh(A+s*B)
            assert min(e)>0
            return np.var(np.sqrt(e))
        J=matrix(target,[-.7,-.35],[.35,.7])
        assert np.linalg.det(J)>1e-10
        a=np.array([-.76,-.5,-.28])
        assert np.linalg.det(matrix(target,a,-a[::-1]))>1e-19
        count+=1
print(count,"noncommuting source checks, minors of sizes 2 and 3")

h,H=.4,.8
K=matrix(root,[-H,-h],[h,H])
d=np.linalg.det(K)
assert d>.00567
print(f"Qubit five-setting determinant {d:.10f}")
# Let each curvature reading have error at most e. Each entry shifts by <=2e/h^2.
e=.00025
w=2*e/h**2
assert 4*.3125*w+2*w*w<d
print("At 0.00025 error per coefficient a positive determinant remains obligatory for the target")

# A two-flag model with a hidden two-state controller. Mean baseline and gain both one.
R=lambda s:4*root(s)/s**2
x,y=R(H),R(h)
delta=1-y/x
c=delta/(H**2-h*h+h*h*delta)
r=sqrt(c)
gamma=sqrt(x*(1-H*H*c))
g=sqrt(c+gamma**2)
assert H*g<1
print(f"Two labels, slope magnitude {r:.10f}, transverse {gamma:.10f}, norm {g:.10f}")
print(f"At norm 1 the required resource is at least {gamma**2/(1-c):.10f}")
Z=np.diag([1.,-1.])
X=np.array([[0.,1.],[1.,0.]])
I=np.eye(2)
bell=np.array([1.,0.,0.,1.])/sqrt(2)
q=np.eye(8)-np.kron(np.outer(bell,bell),I)
psi=np.kron(bell,[1.,0.])
def hidden(s,t,flag,mixlaw):
    B=flag*r*np.kron(np.eye(4),Z)+gamma*np.kron(np.kron(Z,I),X)
    M=np.eye(8)+s*B
    m=float(psi@M@psi) if mixlaw else 1.
    w,J=np.linalg.eigh(M)
    assert min(w)>0
    Hm=M/(2*sqrt(m))
    final=J@(np.exp(-1j*t*w/(2*sqrt(m)))*(J.conj().T@psi))
    p=float(np.linalg.norm(q@final)**2)
    assert abs(p-(gamma/g)**2*sin(t*s*g/(2*sqrt(m)))**2)<1e-11
    return np.linalg.norm(q@Hm@psi)**2,p
for s in (-H,-h,0,h,H):
    for u in (0,.5,4,10*pi):
        v,p=np.mean([hidden(s,u,j,True) for j in (-1,1)],axis=0)
        v0,p0=np.mean([hidden(s,u,j,False) for j in (-1,1)],axis=0)
        assert abs(v-root(s))<1e-12 and abs(v0-gamma**2*s*s/4)<1e-12
    print(f"s={s:4.1f} V conditional {v:.9f}, global {v0:.9f}, finite conditional p(10pi) {p:.9f}")
# Arcsine substitution needed for the all-load alternative.
N=256
angles=np.pi*(np.arange(N)+.5)/N
b=np.cos(angles)
q2=4/3-b*b
weights=2*np.sin(angles)**2/(q2*N)
assert abs(weights.sum()-1)<1e-12
for s in np.linspace(-.85,.85,171):
    v=s*s/4*sum(weights*q2/(1+s*b))
    assert abs(v-root(s))<1e-12
print("171 additional settings matched by quadrature of the continuous countermodel")

# Time curvature bound for coarse measurements. Direct quartic coefficient from U(t)
# compared to its two positive terms. Prepare a uniform state in a subspace.
for n in range(3,9):
    for rank in range(1,n):
        G=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        G=(G+G.conj().T)/2
        A=G[:rank,:rank]; B=G[rank:,:rank]; D=G[rank:,rank:]
        L=(G@G)[rank:,:rank]; J=(G@G@G)[rank:,:rank]
        v=np.linalg.norm(B)**2/rank
        w=(np.vdot(B,J).real-.75*np.linalg.norm(L)**2)/rank
        w0=(np.linalg.norm(B.conj().T@B)**2+.25*np.linalg.norm(D@B-B@A)**2)/rank
        assert abs(w-w0)<1e-10 and w+1e-10>=v*v
def err(s):
    target=root(s)
    u=0
    for flag in (-1,1):
        z=1+flag*r*s
        v=s*s*gamma**2/(4*z)
        w=v*s*s*g**2/(4*z)
        u+=(w-2*target*v+target**2)/(2*s**4)
    return u
margin=((x-y)/4)**2/2
residual=sum(map(err,(-H,h,H)))
assert residual>margin>.00133
print(f"Fourth-time witness floor {margin:.10f}, two-flag model {residual:.10f}")

# A bounded test using two trials per random duration, with no hidden frequency ceiling.
O=lambda s:2*sqrt(root(s))
freq_gap=(sqrt(x)-sqrt(y))/(1/h+1/H)
assert freq_gap>.025
eta=.01
raw=1-eta**2/(eta**2+.025**2)-eta**2/(eta**2+.4**2)
a=(raw/3-4*exp(-5))/(1-exp(-5))
assert a>.26
bound=exp(-2*4096*.13**2/25)
print(f"Finite duration witness margin {a:.10f}, ideal 4096-pair error bound {bound:.9f}")
def L(z):
    # Mean of cosine on [0,500] with truncated exponential weight.
    a=eta-1j*z
    return float((eta*(1-np.exp(-a*500))/a/(1-exp(-5))).real)
def residual_at(f,y):
    return 1+.5*(L(2*f)+L(2*y))-L(f-y)-L(f+y)
def expected(b,k,c):
    return sum(c*residual_at(k*abs(s)/sqrt(1+b*s),O(s))+
               (1-c)*residual_at(0,O(s)) for s in (-H,h,H))/3
for k in range(700):
    assert expected(rng.uniform(-1.249,1.249),10**rng.uniform(-4,5),rng.uniform())>a
for s in (-H,h,H):
    assert abs(residual_at(O(s),O(s)))<1e-12
print("700 nuisance sweeps passed. Zero target residual checked.")

# Moving from exact matching of one finite list to a longer list of evenly spaced nodes.
# Gaussian rule for d(s) = prod_i(1+s_i b) uses positive Lanczos quadrature
# on the high-resolution semicircle measure to independently check the existence proof.
for m in range(1,8):
    levels=np.r_[np.linspace(-.81,-.12,m),np.linspace(.13,.8,m)]
    poly=np.prod(1+levels[:,None]*b,axis=0)
    measure=2*np.sin(angles)**2/(N*poly)
    a=np.zeros((m,m))
    prev=np.zeros(N)
    curr=np.sqrt(measure/sum(measure))
    for j in range(m):
        nxt=b*curr
        a[j,j]=np.dot(nxt,curr)
        nxt-=a[j,j]*curr
        if j>0:nxt-=a[j,j-1]*prev
        if j+1<m:
            a[j+1,j]=a[j,j+1]=np.linalg.norm(nxt)
            prev,curr=curr,nxt/a[j+1,j]
    nodes,shape=np.linalg.eigh(a)
    mass=sum(measure)*shape[0]**2*np.prod(1+levels[:,None]*nodes,axis=0)
    assert all(mass>0)
    assert all(abs(sum(mass/(1+s*nodes))-R(s))<1e-11 for s in levels)
print("Gaussian copies of two through fourteen nonzero settings verified.")

# One extra nonzero load separates k slopes by a weighted moment matrix.
for m in range(1,6):
    levels=np.r_[np.linspace(-.81,-.12,m),np.linspace(.13,.8,m+1)]
    poles=-1/levels
    den=np.prod(1+levels[None,:]*poles[:,None]+np.eye(2*m+1),axis=1)
    # The diagonal terms in the uncorrected product vanish. Replace them by one.
    theta=np.arange(m+1)[:,None]
    powers=poles**theta
    def moments(samples):
        return (powers*(samples/den))@powers.T
    wanted=moments(np.array([R(s) for s in levels]))
    poly=np.prod(1+levels[:,None]*b,axis=0)
    exact=((b**theta)*(2*np.sin(angles)**2/(N*poly)))@(b**theta).T
    assert np.max(np.abs(wanted-exact))<1e-7 and np.linalg.eigvalsh(wanted)[0]>1e-6
    fake=moments(sum(1/(1+levels*y) for y in np.linspace(-.7,.55,m))/m)
    assert abs(np.linalg.eigvalsh(fake)[0])<1e-7
print("One-extra-load moment test verified through five slopes.")
