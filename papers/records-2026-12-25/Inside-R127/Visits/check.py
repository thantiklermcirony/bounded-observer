"""R127. First-letter retention under reversible and open updates.
Python 3 with NumPy. Exact permutations, numerical channel tests, spectral example.
"""
from itertools import product
from fractions import Fraction as F
import numpy as np

if not __debug__:
    raise RuntimeError("Assertions required")

def slot(a, n, N):
    return 1 + a*N + n - 1

def step(K, N, x):
    out = [slot(x, 1, N)]
    for a in range(K):
        out.extend(slot(a, t+1, N) for t in range(1, N))
        out.append(0 if a == x else slot(a, 1, N))
    assert sorted(out) == list(range(1+K*N))
    return np.array(out)

cases = 0
for K, N in [(1, 29), (2, 12), (3, 8), (4, 7), (17, 3)]:
    updates = [step(K, N, x) for x in range(K)]
    for n in range(1, N+1):
        for w in product(range(K), repeat=n):
            j = 0
            for a in w:
                j = updates[a][j]
            assert j == slot(w[0], n, N)
            cases += 1
    for i in range(K):
        assert updates[i][slot(i, N, N)] == 0
print(cases, 'exact histories and all matching wraparounds checked')
assert 1000*(2*F(9, 10)-1)**2 == 640
assert 1 + 17*1000 == 17001

# A channel is represented by Kraus matrices. Evaluate the adjoint on
# the tuple of all effects. Score the first letter after random later hits.
def adjoint(channel, effects):
    return sum(V.conj().T @ effects @ V for V in channel)

def defect(channel, d):
    H = sum(V @ V.conj().T for V in channel) - np.eye(d)
    return np.linalg.eigvalsh(H).clip(min=0.).sum()

def norm2(x):
    return float(np.vdot(x,x).real)

def verify(channels, effects, r, horizon, exact=False):
    K, d = len(channels), effects.shape[1]
    I = np.eye(d)
    blank = np.diag([1]*r+[0]*(d-r))
    for c in channels:
        assert np.linalg.norm(sum(V.conj().T @ V for V in c) - I) < 1e-10
    assert np.linalg.norm(effects.sum(0)-I) < 1e-10
    assert np.linalg.norm(effects @ blank - blank/K) < 1e-10
    defect_avg = defect([V/np.sqrt(K) for c in channels for V in c],d)
    assert defect_avg <= sum(defect(c,d) for c in channels)/K + 1e-10
    A = effects - I/K
    assert K*norm2(A) <= (K-1)*(d-r)+1e-10
    contrasts = []
    for n in range(1, horizon+1):
        X = np.stack([adjoint(c,A) for c in channels])
        avg = X.mean(0)
        c = sum(np.trace(blank @ X[j,j]).real for j in range(K))/(r*(K-1))
        contrasts.append(c)
        if exact:
            assert abs(c-1) < 1e-10
        assert abs(norm2(X-avg)-(norm2(X)-K*norm2(avg))) < 1e-9
        assert r*(K-1)*c**2 <= norm2(X-avg) + 1e-9
        assert norm2(X) <= K*norm2(A)+(K-1)*defect_avg+1e-9
        assert r*norm2(contrasts) <= d-r + n*defect_avg+1e-9
        A = avg
    return defect_avg, contrasts

def sharp(K, n, r):
    return np.array([np.diag([1/K]*r+list(np.repeat(np.eye(K)[a],n))) for a in range(K)])

# Reversible optimum. Independent check via pullback of the effects.
for K,N in [(2,3),(3,7),(5,4)]:
    channels = [[np.eye(1+K*N)[:,step(K,N,a)]] for a in range(K)]
    delta, _ = verify(channels,sharp(K,N,1),1,N,True)
    assert abs(delta)<1e-12

# Read-once absorbing reset. Nonunitality r saturates the indefinite bound.
for K in [2,3,17]:
    for r in [1,3]:
        d = K+r
        eye = np.eye(d)
        kept = np.diag([0]*r+[1]*K)
        channels = [[kept]+[np.outer(eye[r+j], eye[i]) for i in range(r)] for j in range(K)]
        delta, _ = verify(channels,sharp(K,1,r),r,18,True)
        assert abs(delta-r)<1e-10
print('Reversible saturation of exact dimension and six absorbing channels passed')

# Each letter resets the whole register to its own state. The mean
# channel preserves the identity despite large individual defects.
for K in [2,3,5]:
    eye = np.eye(K)
    updates = [[np.outer(eye[a], eye[j]) for j in range(K)] for a in range(K)]
    assert all(abs(defect(c,K)-(K-1))<1e-12 for c in updates)
    assert defect([V/np.sqrt(K) for c in updates for V in c],K)<1e-10
    rho = eye/K
    first = [sum(V@rho@V.conj().T for V in c) for c in updates]
    for f in first:
        assert np.linalg.norm(sum(V@f@V.conj().T for c in updates for V in c)/K-rho)<1e-12
print('Three unital means of individually nonunital channels checked')

# Sharp heterogeneous bounds for opened devices. Memory states are
# ('b',i) for an initially mixed blank or (answer,age,slot) for a record.
from collections import Counter
def test_open(r, budgets, N):
    K = len(budgets)
    c = [max(0,r-m) for m in budgets]
    blank = [('b',i) for i in range(r)]
    records = [(a,t,j) for a in range(K) for t in range(1,1+(N if c[a] else 1))
               for j in range(max(c[a],1))]
    basis = blank+records
    assert len(basis) == r+sum(max(1,N*v) for v in c)
    def move(s,x):
        if s[0]=='b':
            return (x,1,s[1]%max(1,c[x]))
        a,t,j = s
        if not c[a]:
            return s
        if t<N:
            return (a,t+1,j)
        if a==x:
            return ('b',j)
        return (a,1,j)
    for x in range(K):
        counts=Counter(move(s,x) for s in basis)
        assert set(counts)<=set(basis)
        assert sum(v-1 for v in counts.values())==min(budgets[x],r)
    total=0
    for s in blank:
        for w in product(range(K),repeat=N):
            z=s
            for x in w:
                z=move(z,x)
                assert z[0]==w[0]
                total+=1
    return total
print(sum(test_open(r, budgets, N) for r,budgets,N in
          [(1,[0,1],8),(3,[0,1,2,3],5),(5,[1,4,5],6),(2,[0,0,0],6)]),
      'mixed-budget prefixes plus all direct channel defects checked')

rng = np.random.default_rng(127)
for i in range(120):
    K=2+i%4
    r=1+i%2
    n=1+i%3
    d=K*n+r
    channels=[]
    for _ in range(K):
        count=1+i%3
        Q,_=np.linalg.qr(rng.normal(size=(d*count,d))+1j*rng.normal(size=(d*count,d)))
        channels.append(list(Q.reshape(count,d,d)))
    _, cs = verify(channels,sharp(K,n,r),r,10)
    # Explicit enumeration without the backward recursion on 3 visits.
    P=np.diag([1/r]*r+[0]*(d-r))
    R=sharp(K,n,r)
    prob=0
    for w in product(range(K),repeat=3):
        rho=P
        for letter in w:
            rho=sum(U @ rho @ U.conj().T for U in channels[letter])
        prob+=np.trace(R[w[0]] @ rho).real/K**3
    assert abs(cs[2]-(K*prob-1)/(K-1))<1e-10
print('120 random channel families through ten visits, including direct 3-visit tests')

# One unchanged input. A uniform superposition of d clean levels with
# phases exp(-2 pi i k/M). Its return amplitude is a discrete Fourier sum.
M=65537
d=1024
freq=np.random.default_rng(127).integers(M,size=d)
mass=np.bincount(freq,minlength=M)/d
prob=np.abs(np.fft.fft(mass))**2
assert abs(prob[0]-1)<1e-10
assert prob[1:].max()<.06
assert abs(prob.mean()-(mass@mass))<1e-12
print('One-input design. Levels',d,'occupied phases',np.count_nonzero(mass))
print('Maximum blank probability at visits 1..65536  %.7f'%prob[1:].max())
print('Blank probability at visit 65537  1')
print('Full-period mean blank probability  %.7f'%prob.mean())
print('PASS')
