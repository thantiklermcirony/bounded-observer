"""Cyclic recovery in finite models. Python 3.12 and NumPy 2.3.5, no external data."""
import math
import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

w = complex(-0.5, math.sqrt(3)/2)
j = np.arange(3)
M = w**np.outer(j,j)/math.sqrt(3)  # columns are the three Fourier kets
X = np.roll(np.eye(3),1,axis=0)
I3 = np.eye(3)
def close(a,b):
    np.testing.assert_allclose(a,b,rtol=1e-12,atol=1e-12)
def power(U,n):
    return np.linalg.matrix_power(U,int(n))
def joint(E,U,K,phase=(0.,0.,0.)):
    # Rows are branch kets after extracting the ideal phases.
    D = len(U)
    I = np.eye(D)
    close(E @ E.conj().T * I3, I3)
    close(U.conj().T @ U,I)
    close(power(U,3),I)
    projections = [sum(w**(-r*l)*power(U,l) for l in range(3))/3 for r in range(3)]
    close(sum(projections),I)
    for r,P in enumerate(projections):
        close(U@P,w**r*P)
        close(P@P,P)
        close(P,P.conj().T)
    F = np.exp(1j*np.array(phase))[:,None]*E
    state = M[:,K%3,None]*F
    amp = M.conj().T @ state
    # Independent full projectors in memory x environment.
    pr = np.array([[np.linalg.norm(P @ a)**2 for P in projections] for a in amp])
    close(pr.sum(axis=1),np.sum(abs(amp)**2,axis=1))
    close(pr.sum(),1)
    totals = np.array([sum(pr[(k+r)%3,r] for r in j) for k in j])
    v = np.array([power(U,(-l)%3)@F[l] for l in j])
    gap = sum(np.linalg.norm(v[u]-v[l])**2 for u in j for l in range(u))/9
    close(1-totals[K%3],gap)
    return pr.sum(axis=1),totals

def orbit(U,v):
    return np.array([power(U,l)@v for l in j])
for K in [-1,0,1]:
    vec = I3[:,0]
    mem, fixed = joint(orbit(X,vec),X,K)
    close(mem,np.ones(3)/3)
    close(fixed,I3[K%3])
    # A nonsymmetric common late unitary shifts the apparent charge by one.
    Z = np.diag(w**j)
    shifted = orbit(X,vec) @ Z.T
    close(joint(shifted,X,K)[1], I3[(K+1)%3])
    close(joint(shifted,Z@X@Z.conj().T,K)[1],I3[K%3])
    # Initial eigencharge r is a physical offset if not recorded.
    for r in j:
        v=M[:,(-r)%3]
        close(X@v,w**r*v)
        H = np.diag([1,1j,-1])
        branches = np.array([power(X,l)@H@power(X,(-l)%3)@v for l in j])
        close(joint(branches,X,K)[1],I3[(K-r)%3])
print("Orthogonal records: memory success 1/3, charge correction 1. Late unitary and initial offsets verified.")

rng = np.random.default_rng(6501)
def unit():
    v=rng.normal(size=9)+1j*rng.normal(size=9)
    return v/np.linalg.norm(v)
U=np.kron(X,X)
for t in range(36):
    v=unit()
    E=orbit(U,v)
    G=np.array([unit() for _ in j])
    offsets=rng.normal(size=3)
    for K in [-1,0,1]:
        close(joint(E,U,K)[1],I3[K%3])
        joint(G,U,K,offsets)
        # Independent r1,r2 labels yield the same coarse probabilities.
        amp=np.kron(M.conj().T,np.kron(M.T,M.T))@(M[:,K%3,None]*E).reshape(-1)
        probs=abs(amp.reshape((3,3,3)))**2
        close(sum(probs[(K+s+r)%3,s,r] for s in j for r in j),1)
print("108 arbitrary orbits and 108 broken ones: full joint probabilities, norm-loss identity and sum of charges passed.")

def code(A,B,b):
    return np.array([M[:,k%3]*np.exp(1j*(k*A+b*B)) for k in [-1,0,1]])
for sign in (-1,1):
    A=(sign-1)*2*math.pi*j/3+.329
    B=.17*np.ones(3)
    C=code(A,B,0)
    for b in [-1,-.1,0,.3,1]:
        D=code(A,B,b)
        close(abs(C.conj()@D.T),I3)
        close(abs(M.conj().T@D.T)**2,I3[:,(sign*np.array([-1,0,1]))%3])
bad=code(0*j,.17*j,0)
assert abs((bad.conj()@code(0*j,.17*j,1).T)[0,1])>.01
erased=code(-2*math.pi*j/3,0*j,0)
close(abs(erased.conj()@erased.T),np.ones((3,3)))
print("Response phase tests: correct, reversed, nuisance-dependent and fully erased codes passed.")

print("Illustrative product law with Lambda=sqrt(epsilon). No fitted material coefficients.")
print("p    mode count       log |overlap|     charge failure")
for p in (1,2,3,4,6,8,10):
    lam=2.**(-p)
    eps=lam**2
    N=2**(5*p)
    phase=N*lam*eps**4
    close(phase,lam**4)
    g=math.cos(lam)**2+w*math.sin(lam)**2
    logov=N*math.log1p(-3*math.sin(lam)**2*math.cos(lam)**2)/2
    assert logov < -1.4*2**(3*p)
    y=math.sin(phase/2)**2
    failure=8*y*(1-2*y/3)/3
    assert 0.65*lam**8 < failure < .67*lam**8
    if p<=3:
        # Binomial convolution sums the number of excitations modulo 3.
        v=np.array([1.,0.,0.])
        for _ in range(N):
            v=math.cos(lam)**2*v+math.sin(lam)**2*np.roll(v,1)
        np.testing.assert_allclose(v@w**j,g**N,rtol=1e-10,atol=1e-10)
        np.testing.assert_allclose(v.sum(),1,rtol=1e-10)
        e=np.sqrt(v/v.sum())
        W=np.diag(w**j)
        close(joint(orbit(W,e),W,0,j*phase)[1][0],1-failure)
    print(f"{p:2} {N:16} {logov:16.6f} {failure:17.6e}")
print("Product overlap and residual phase checked against a finite charge convolution for p=1,2,3.")

def reverse(line):
    # At each round the swaps act on disjoint neighbors.
    for h in range(len(line)):
        for i in range(h%2,len(line)-1,2):
            line[i],line[i+1]=line[i+1],line[i]

def reflect(line,c):
    end=(c%len(line))+1
    reverse(line[:end])
    reverse(line[end:])

def transpose(A):
    for y in range(len(A)):
        reflect(A[:,y],-1)
        reflect(A[:,y],y-1)
    for x in range(len(A)):
        reflect(A[x,:],x)
    for y in range(len(A)):
        reflect(A[:,y],-1)
        reflect(A[:,y],-y-1)
for n in range(2,14):
    grid=np.arange(n**3).reshape((n,n,n))
    A=grid.copy()
    for _ in range(3):
        before=A.copy()
        for z in range(n):
            transpose(A[:,:,z])
        for x in range(n):
            transpose(A[x,:,:])
        close(A,before.transpose((1,2,0)))
    close(A,grid)
print("Controlled routing template: all sites on cubic grids of side 2 through 13, three successive cycles passed.")
