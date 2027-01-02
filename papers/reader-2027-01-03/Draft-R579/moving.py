"""Independent finite matrix checks of the moving-reference theorem."""
import numpy as np
from numpy.linalg import norm, eigh, qr

if not __debug__:
    raise RuntimeError("Use assertions")
rng = np.random.default_rng(438579)
I = np.eye(2)
X = np.array([[0., 1.], [1., 0.]])
Y = np.array([[0., -1j], [1j, 0.]])
Z = np.diag([1., -1.])
k = np.kron
gamma = [k(Z,I)] + [k(X,P) for P in [X,Y,Z]]
eye4 = np.eye(4)
def adj(A):
    return A.conj().T
def check(A,B=0):
    assert norm(A-B) <= 2e-9*max(1.,norm(A),norm(B))
def pair(A,B):
    return k(A,np.eye(len(B)))+k(np.eye(len(A)),B)
def br(A,B):
    return A@B-B@A
def test(A,B,t):
    return br(B,br(B,A))-4*t*A
def op(V,v):
    return sum(c*G for c,G in zip(V@v,gamma[1:]))
def randh(n):
    A = rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    return (A+adj(A))/2
for i in range(120):
    L = qr(rng.normal(size=(3,3)))[0] @ np.diag(rng.uniform(.6,1.4,3)) @ qr(rng.normal(size=(3,3)))[0]
    R = qr(rng.normal(size=(3,3)))[0] @ np.diag(rng.uniform(.5,1.5,3)) @ qr(rng.normal(size=(3,3)))[0]
    C = np.linalg.inv(L)
    t,O = eigh(C.T@R.T@R@C)
    V = C@O
    check(V.T@L.T@L@V,np.eye(3))
    check(V.T@R.T@R@V,np.diag(t))
    i1,i2 = rng.choice(3,size=2,replace=False)
    vi,vj = V[:,i1],V[:,i2]
    for T,p,q in [(L,1.,1.),(R,t[i1],t[i2])]:
        A,B = op(T,vi),op(T,vj)
        check(br(B,br(B,A)),4*q*A)
        check(br(B,br(A,br(A,br(B,A)))),16*p*q*A)
        D,E = randh(3),randh(3)
        W = test(A,B,t[i2])
        check(W@W,16*(q-t[i2])**2*p*eye4)
        check(test(pair(A,D),pair(B,E),t[i2]),pair(W,test(D,E,t[i2])))
print("120 metric pairs, 240 sector and additive-charge checks passed")

# Sector a or b, four spin components, and a 17-dimensional reference.
a,b = 1.,2.
J = k(X,1j*Y)/2
check(J@adj(J),eye4/4)
eye8,eye17 = np.eye(8),np.eye(17)
def empty(offset):
    return k(eye8[:,offset:offset+4],eye17[:,0,None])
def paired(offset):
    # Every column v is a free spinor, the remaining two spinors form the pair.
    A = np.zeros((8,17,4),complex)
    cols = np.einsum('ia,bj->iabj',J,eye4) if offset==0 else np.einsum('ib,aj->iabj',J,eye4)
    A[offset:offset+4,1:,:] = cols.reshape(4,16,4)
    return A.reshape(136,4)
src = np.column_stack([empty(0),paired(0)])
dst = np.column_stack([paired(4),empty(4)])
S = np.column_stack([src,dst])
Id = np.eye(136)
check(adj(S)@S,np.eye(16))
U = Id-(src-dst)@adj(src-dst)
check(adj(U),U)
check(U@U,Id)
check(U@src,dst)
rho = src@adj(src)/8
sigma = dst@adj(dst)/8
check(U@rho@adj(U),sigma)
tau = np.diag([.5]+[1/32]*16)
pm = [np.diag([.25]*4+[0]*4),np.diag([0]*4+[.25]*4)]
for joint,msg in zip([rho,sigma],pm):
    F = joint.reshape(8,17,8,17)
    check(np.trace(F,axis1=0,axis2=2),tau)
    check(np.trace(F,axis1=1,axis2=3),msg)
    assert norm(joint-k(msg,tau))>.1
rec,ref = [],[]
for g in gamma:
    check(g@J+J@g.T)
    A = k(np.diag([a,b]),g)
    D = np.zeros((17,17),complex)
    D[1:,1:] = pair(a*g,b*g)
    check(br(U,pair(A,D)))
    rec.append(A)
    ref.append(D)
for j in [1,2,3]:
    check(np.trace(pm[0]@rec[j]@rec[j]),a*a)
    check(np.trace(pm[1]@rec[j]@rec[j]),b*b)
    for M in pm:
        check(np.trace(M@rec[j]))
for v in rng.normal(size=(20,4)):
    E = sum(c*pair(A,D) for c,A,D in zip(v,rec,ref))
    check(adj(U)@E@U,E)
print("136D correlated exchange commutes with all four generators, 20 combinations checked")
print("Record speed squares 1 and 4. Both directions return the identical 17-state marginal.")
# The ideal product input would have a nonzero second-moment defect.
W = test(rec[1],rec[2],4.)
V = test(ref[1],ref[2],4.)
H = pair(W,V)
check(br(U,H))
for state in [rho,sigma]:
    check(np.trace(state@H@H),np.trace(tau@V@V))
cross = np.trace(rho@k(W,V)).real
defect = np.trace((k(pm[0],tau)-sigma)@H@H).real
check(cross,-72.)
check(defect,144.)
print("Input cross moment %.0f cancels sector square 144. Independent-input gap %.0f."%(cross,defect))
# Finite translation coefficient extraction along one direction via confluent Vandermonde.
for m in range(1,9):
    z = np.exp(2j*np.pi*(np.arange(m)+.25)/m)
    x = np.arange(2*m)
    S = z[None,:]**x[:,None]
    V = np.column_stack([S,x[:,None]*S])
    assert np.linalg.matrix_rank(V)==2*m
print("Eight finite frequency and first-degree interpolation checks passed")
