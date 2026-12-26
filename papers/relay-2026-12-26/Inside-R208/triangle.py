"""Two complete devices, target plus ancillas. Nothing depends on a fitted amplitude."""
import itertools,math
from functools import reduce
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import expm_multiply
from scipy.special import jv
def unit(d,i):
    x=np.zeros(d)
    x[i]=1
    return x
def mat(d,i,j):
    return np.outer(unit(d,i),unit(d,j))
def tensor(*v):return reduce(np.kron,v)
def eq(a,b,t=2.e-10):assert np.max(np.abs(np.asarray(a)-b))<t
def target(s):return np.diag([0,2,2,2])+s*(mat(4,1,2)+mat(4,2,1))
I=np.eye(3)
P=mat(3,2,2)
F=mat(3,2,1)
G=mat(3,2,0)
A,B,C=ports=[mat(4,i,j) for i,j in [(1,0),(3,2),(0,3)]]
for mask in range(7):
    for signs in itertools.product([1,-1],repeat=3):
        U=np.diag([1,*signs])
        if np.array_equal(U@target(1)@U,target(-1)) and all(
          not(mask&(1<<j)) or np.array_equal(U@b@U,b) for j,b in enumerate(ports)):break
    else:raise AssertionError(mask)
print("All seven proper contact subsets have an exact diagonal sign equivalence.")
def reg(j,M):
    return tensor(*(M if a==j else I for a in range(3)))
def device(s,detune=0):
    H=tensor(target(s),np.eye(27))
    for j,(p,e,r) in enumerate(zip(ports,[-2,detune,2],[2/np.sqrt(6),1,2/np.sqrt(6)])):
        H+=e*tensor(np.eye(4),reg(j,P))
        z=tensor(p,reg(j,F))
        H+=r*(z+z.T)
    return H
def evolve(H,x,t):
    e,V=np.linalg.eigh(H)
    return (V@((V.T@x)[:,None]*np.exp(-1j*np.outer(e,t)))).T
o,i,f=np.eye(3)
x=tensor(unit(4,0),(o+i)/np.sqrt(2),i,i)
Y=tensor(np.eye(4),G+G.T,F+F.T,F+F.T)
u=np.linspace(0,np.pi,201)
for s in [1,-1]:
    y=evolve(device(s),x,u*np.sqrt(6))
    eq(np.sum((y@Y)*y.conj(),axis=1),s*np.sin(u)**4)
    eq(np.linalg.norm(y,axis=1),1.)
    eq(np.abs(y@tensor(unit(4,0),f,f,f))**2,.5*np.sin(u)**8)
print("402 full 108-state time samples match the sign and sign-blind predictions.")
for detuning in [0,.2,1.]:
    y=evolve(device(1,detuning),x,[np.pi*np.sqrt(6)/2])[0]
    print("Middle gap error %.2f, nominal transfer-time success %.8f"%(detuning,(1+(y.conj()@Y@y).real)/2))

def link(n,x,y):return sp.csr_matrix(([1.],([x],[y])),shape=(n,n))
def junction(s,N,active):
    # Position-major basis, 4 target states at each physical site.
    D=2*np.ones(N)
    L=np.ones(N-1)
    if active:D[1:3]=0;L[:4]=0
    H=sp.kron(sp.diags([L,D,L],[-1,0,1]),sp.eye(4))+sp.kron(sp.eye(N),target(s))
    if active:
        for a,b,M in [(1,0,A),(2,1,B),(4,2,C)]:
            T=sp.kron(link(N,a,b),M)
            H=H+T+T.T
    return H.tocsr()
def path(s,N,active,T,n):
    H=junction(s,N,active)
    return expm_multiply(-1j*H,unit(H.shape[0],0),start=0,stop=T,num=n)
def tail(t):
    if t==0:return 1.,0.
    k=np.arange(1,5)
    p=(k*jv(k,2*t)/t)**2
    return p[0],1-p.sum()
def run(N,T,n):
    u=np.linspace(0,T,n)
    expected=np.array([tail(t) for t in u])
    rows=[]
    for s in [1,-1]:
        w=path(s,N,True,T,n);v=path(s,N,False,T,n)
        m=np.sum(v.conj()*w,axis=1).real
        eq(np.linalg.norm(w,axis=1),1)
        if N==512:eq(m,expected[:,0]+s*expected[:,1])
        rows.append(m)
    return u,.5+.25*(rows[0]-rows[1])
t,p=run(512,80,321)
print("642 full spin-branch comparisons on 512 sites agree with the half-line.")
for j in [0,1,2,3,4,5,10,40,80]:
    print("t=%2d  equal-prior success %.10f"%(j,p[j*4]))
assert np.min(p[t>=40])>.99
fac=2*160**512/math.factorial(512)/(1-160/513)
print("Finite-exit error bound until t=80: %.4e"%fac)
assert fac<1.e-30
t8,p8=run(8,80,321)
print("Eight-site exit minimum at sampled late times %.6f"%p8[t8>=40].min())
assert p8[t8>=40].min()<.8
