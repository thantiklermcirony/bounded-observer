"""R589. One unknown instrument, classical words only. Python 3.11 and NumPy."""
import numpy as np
from itertools import product
from fractions import Fraction as F

assert __debug__
tr = np.trace
kron = np.kron
def dag(a):
    return a.conj().T
def check(a,b):
    np.testing.assert_allclose(a,b,atol=2e-12,rtol=2e-12)

I = np.eye(4)
# Columns are 36 rays in nine product bases, grouped by basis.
small = [np.eye(2), np.array([[1,1],[1,-1]]),np.array([[1,1],[1j,-1j]])]
vectors = np.hstack([kron(x,y) for x,y in product(small,repeat=2)])
J = np.diag([5,5,5j,3+4j]) @ kron(small[1],small[1]) @ np.diag([5,-5j,3+4j,5])
check(dag(J)@J,2500*I)
V=J/50

# Exact over Z[i] by reduction into F_1009. Nonzero minor here proves
# nonzero Gaussian integer determinant. Never conjugate inside the field.
p = 1009
assert all(p%k for k in range(2,32)) # floor(sqrt(1009))=31
ii = next(k for k in range(p) if k*k%p==p-1)
def reduce(x):
    return (x.real.astype(np.int64) + ii*x.imag.astype(np.int64))%p
def rank(a):
    a=a.copy()%p
    t=0
    for c in range(a.shape[1]):
        sel=np.flatnonzero(a[t:,c])
        if sel.size==0: continue
        r=t+sel[0]
        a[[t,r]]=a[[r,t]]
        a[t]=a[t]*pow(int(a[t,c]),-1,p)%p
        a[t+1:]=(a[t+1:]-a[t+1:,c,None]*a[t])%p
        t+=1
    return t

# Unnormalized columns. Every displayed product basis is exactly
# distinguished by the suffix using inverse steps and the original basis.
def orbit(step, seed, power):
    U=step if power>=0 else dag(step)
    X=reduce(seed)
    for _ in range(abs(power)):
        X=reduce(U)@X%p
    return X
indices=[(i,j) for i in range(36) for j in range(i,36)]
rows=[]
history=[]
coords=[]
for k in [0,1,-1,2,-2]:
    z=orbit(J,vectors,k)
    y=orbit(J.conj(),vectors.conj(),k)
    r=(reduce(dag(vectors))@z%p)*(reduce(vectors.T)@y%p)%p
    # These are measured probability coordinates up to nonzero scalings.
    # Taking their symmetric products is classical arithmetic.
    rows.extend(np.array([r[i]*r[j]%p for i,j in indices]).T)
    history.append(rank(np.array(rows)))
    cols=np.linalg.matrix_power(V,k)@vectors
    cols/=np.linalg.norm(cols,axis=0)
    for j in range(0,36,4):
        check(dag(cols[:,j:j+4])@cols[:,j:j+4], I)
    coords.extend(cols.T)
assert history[-1]==100
print("Four-level calibration, 45 unambiguous quartets, 180 prefixes")
print("Quadratic ranks modulo 1009 with exponents 0,+1,-1,+2,-2 added in order",history)
print("Final minor attains exact ceiling 100")
# Count a sufficient calibration subset. Symbols 38 and 39 are V and V*.
words=set()
for u in range(36):
    for k in (0,1,-1,2,-2):
        path=(u,)+(38 if k>=0 else 39,)*abs(k)
        words.add(path)
        for v in range(36):
            words.add(path+(v,))
            if v//4==u//4:
                words.add(path+(39 if k>=0 else 38,)*abs(k)+(v,))
    for a,v in product(range(43),range(36)):
        words.add((u,a,v))
assert len(words)==60372 and max(map(len,words))==6
print("Sufficient calibration subset",len(words),"word probabilities through length 6")
A=np.array(coords[:36]).T
probes=np.array([np.outer(x,x.conj()) for x in A.T])
P=[np.diag([1,0,0,1]),np.diag([0,1,1,0])]
Z=[np.diag(x) for x in I]
D=np.diag([1,1,1,(3+4j)/5])
h=(2**.5*np.array([[0,1],[1,0]])+np.diag([1,-1]))/np.sqrt(3)
def free(s,t):
    def turn(w): return np.cos(w)*np.eye(2)-1j*np.sin(w)*h
    return kron(turn(t),turn(s*t))

# Orthonormal Pauli coordinates. Columns are projectors.
pauli=[np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
B=np.array([kron(x,y)/2 for x,y in product(pauli,repeat=2)])
Fmat=np.array([[tr(x@y).real for y in probes] for x in B])
check(np.linalg.eigvalsh(Fmat@Fmat.T),[1]*9+[3]*6+[9])
L=np.linalg.pinv(Fmat)
def table(kraus):
    post=sum(k@probes@dag(k) for k in kraus)
    return np.einsum('aij,bji->ba',post,probes).real/18
base=table([I])
W=18*L.T@base@L
check(W,np.eye(16))
def infer(G):
    data=table(G)
    return np.linalg.solve(W,18*L.T@data@L)
def stats(G):
    T=infer(G)
    radius=np.max(np.abs(np.linalg.eigvals(T)))
    return np.array([tr(T),radius,tr(T)/radius])
for s in [1,-1]:
    t=np.pi/3
    U=free(s,t)
    R=free(s,np.sqrt(2)*t)
    ops=[*[x/np.sqrt(18) for x in probes],*[x/2 for x in P],
         *[x/np.sqrt(20) for x in (V,dag(V),D,U,R)]]
    check(sum(dag(x)@x for x in ops),I)
    assert len(ops)==43
    # The completely mixed starting state is inferred in the same frame.
    first=np.array([tr(x@I/4).real/18 for x in probes])
    check(first,np.full(36,1/72))
    recovered=np.einsum('a,aij->ij',18*L.T@first,B)
    check(recovered,I/4)
    for op in ops:
        # Reconstruct from prep, letter, read. Compare on all matrix units.
        T=infer([op])
        for x in [np.outer(v,w) for v in I for w in I]:
            y=np.einsum('a,aij->ij',T@np.einsum('aij,ji->a',B,x),B)
            check(y,op@x@dag(op))
    # Check all 45 witness quartets with explicit branch probabilities.
    for k in [0,1,-1,2,-2]:
        step=ops[38 if k>=0 else 39]
        scaled=np.linalg.matrix_power(step,abs(k))
        for j in range(0,36,4):
            qproj=probes[j:j+4]
            p_after=scaled@qproj@dag(scaled)
            p_rev=dag(scaled)@p_after@scaled
            values=np.einsum('aij,bji->ab',qproj,p_rev).real/18/72
            check(values*(72*18*20**(2*abs(k))),I)
    def flip(mid):
        out=np.array([[tr(b@U@m@U@Z[0]@dag(U)@m@dag(U)).real
            for b in P] for m in mid])
        check(out.sum(),1)
        if len(mid)==4:
            return out[0,1]+out[1,0]+out[2,0]+out[3,1]
        return out[0,1]+out[1,0]
    check([flip(P),flip(Z)],[(s+1)/2,.5])
    print("Sign %+d, 43 inferred maps, parity change %.1f, resolved control %.1f"%(s,flip(P),flip(Z)))


for name,ms,expected in [('coherent',P,[2,.25,8]),('resolved',Z,[1,.25,4])]:
    values=stats([m/2 for m in ms])
    check(values,expected)
    print(name+" grouped flag, trace %.3f, radius %.3f, ratio %.1f"%tuple(values))
e=F(1,20000)
b=18*36*e
delta=F(5,4)*b/(1-b)
lower=(2-16*delta)/(F(1,4)+delta)
assert lower>4
print("Entry tolerance 1/20000, trace/radius lower bound %.6f"%float(lower))

# Conditional survival and joint suffix probability from explicit matrices.
even=P[0]
x=A[:,16]     # X+ X+
check(x,[.5]*4)
y=even@x/np.linalg.norm(even@x)
a,b=1,0
for n in range(65):
    alpha=F(a,5**n)
    check(abs(x.conj()@y)**2/18,float((1+alpha)/72))
    step=even@D@y/np.sqrt(80)
    check(np.vdot(step,step),1/80)
    y=step/np.linalg.norm(step)
    a,b=3*a-4*b,4*a+3*b
print("Conditional irrational cosine and survival checked for n=0..64")

# Both endpoints untrusted. Same full predictive rank and maximal quadratic
# rank, inequivalent output preparations when unambiguous tests are dropped.
dirs=np.vstack([np.eye(3),-np.eye(3),np.array(list(product([-1,1],repeat=3)))/np.sqrt(3)])
def counterfeit(r,f):
    mats=[sum(a*b for a,b in zip(p,pauli[1:])) for p in dirs]
    states=np.array([(np.eye(2)+r*m)/2 for m in mats])
    effects=np.array([(np.eye(2)+f*m)/14 for m in mats])
    check(effects.sum(axis=0),np.eye(2))
    cond=np.einsum('aij,bji->ab',states,effects).real
    sq=np.einsum('ab,ac->abc',cond,cond).reshape(14,-1)
    assert np.linalg.matrix_rank(cond)==4 and np.linalg.matrix_rank(sq)==9
    return cond, tr(states[0]@states[0]).real
first,u=counterfeit(1,.5)
second,v=counterfeit(.5,1)
check(first,second)
check([u,v],[1,.625])
print("Counterexample ranks 4 and 9, identical record law, output purities %.3f and %.3f"%(u,v))
