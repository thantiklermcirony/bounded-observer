"""A real connected edge invisible to every allowed Z-detector history."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"Draft-R367"))
from control import lower
import numpy as np
from scipy.linalg import expm
from itertools import product
I=np.eye(2)
X=np.array([[0,1],[1,0]])
Z=np.diag([1,-1])
Y=1j*X@Z
def box(*a):
    v=I[:1,:1]
    for b in a:v=np.kron(v,b)
    return v
# Exact integer Lie rank on the smaller two-qubit model.
g=np.zeros((4,16),dtype=np.int64)
for a,b in [(1,2),(5,3),(4,5),(2,7),(8,11),(12,13)]:
    g[(a&1)+2*((a>>2)&1),a]=b
assert lower(g,2)==15
H=2*box(X,I)+3*box(Y,I)+5*box(Z,I)+7*box(I,X)+11*box(I,Z)+13*box(Z,Z)
B=17*X+19*Z
T=np.diag([(-1)**(r*s) for r,k,s in product([0,1],repeat=3)])
G=T@(box(H,I)+box(I,I,B))@T
expected=(2*box(X,I,Z)+3*box(Y,I,Z)+5*box(Z,I,I)+7*box(I,X,I)
          +11*box(I,Z,I)+13*box(Z,Z,I)+17*box(Z,I,X)+19*box(I,I,Z))
assert np.array_equal(G,expected)
assert np.array_equal(T@box(X,I,I)@T,box(X,I,Z))
assert np.array_equal(T@box(Z,I,I)@T,box(Z,I,I))
for k in [np.diag([3,4]),np.diag([4,-3])]:
    assert np.array_equal(T@box(k,I,I)@T,box(k,I,I))
print("Small-model exact Lie rank 15. Controlled-Z conjugation and local labels agree.")
def elapsed(h,t):return expm(-1j*t*h)
def auto(h,t,q):
    u=elapsed(h,t)
    return np.trace(q@u@q@u.conj().T).real/len(h)
t=1/20
for p in [Z,X]:
    a=auto(H,t,box(p,I)); b=auto(G,t,box(p,I,I))
    if p is Z:
        assert abs(a-b)<2e-12
        print("Z autocorrelation %.8f in both networks"%a)
    else:
        assert abs(a*auto(B,t,Z)-b)<2e-12 and abs(a-b)>.1
        print("Adding X readout distinguishes %.8f from %.8f"%(a,b))
rng=np.random.default_rng(3689)
def outputs(h):
    eye=np.eye(len(h)//2)
    return [elapsed(h,t),elapsed(h,t*np.sqrt(2)),box(X,eye),box(Z,eye),
            box(np.diag([3,4])/5,eye),box(np.diag([4,-3])/5,eye)]
s,l=outputs(H),outputs(G)
for _ in range(100):
    a,b=np.eye(4),np.eye(8)
    for c in rng.integers(0,6,size=13):
        a,b=s[c]@a,l[c]@b
    assert abs(np.linalg.norm(a)**2/4-np.linalg.norm(b)**2/8)<2e-12
print("100 synthetic mixed histories also matched at tracial input.")
