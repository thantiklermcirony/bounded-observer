"""Reversible read/use/reuse of the prior four contrast gates.
Python 3.12 + NumPy. No random draws. Arithmetic certificates use Fraction.
"""
from contextlib import redirect_stdout
from fractions import Fraction as Q
from io import StringIO
from itertools import product
from pathlib import Path
from runpy import run_path
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")
with redirect_stdout(StringIO()):
    src=run_path(str(Path(__file__).resolve().parents[1]/"Inside-Returns"/"selection.py"))
J,A,R,U,s,d=(src[n] for n in ("J","A","R","U","s","d"))
models=(src["W"],src["four"],src["skew"],R@U@R)
names=("reference","four phases","skew","repeat")
words=("VV","VVVV","VRVRVRV","VVRVRVRV","VVVRVVV","VVVRVRVRV","VVRVVRVV","VVRVRVRVRV")
I5=np.eye(5)
X=np.array([[0.,1.],[1.,0.]])


def check(a,b):
    assert np.max(np.abs(a-b))<2e-11


def plane(q):
    z=[Q(1),q]
    for _ in range(5):
        z.append(2*q*z[-1]-z[-2])
    return z


# All five components of the spectral moments are rational. For the skew
# pair update the two real coordinates directly by multiplication by i
# and (4-3i)/5, respectively.
r=plane(Q(1,2))
c0,c1=plane(Q(0)),plane(Q(2,3))
m=[(x+3*y)/4 for x,y in zip(c0,c1)]
u=[(Q(3)+(-1)**k)/4 for k in range(7)]
cr,ci=[],[]
x,y,h,t=Q(1),Q(0),Q(1),Q(0)
for _ in range(7):
    cr.append((3*x+5*h)/8)
    ci.append((3*y+5*t)/8)
    x,y=-y,x
    h,t=(4*h+3*t)/5,(4*t-3*h)/5


def coordinate(word,real,imag):
    # Insert R=2Pi-I once, factor the projected term, and recurse.
    if "R" not in word:
        return real[len(word)],imag[len(word)]
    left,right=word.split("R",1)
    a,b=coordinate(left,real,imag)
    c,e=coordinate(right,real,imag)
    f,g=coordinate(left+right,real,imag)
    return 2*(a*c-b*e)-f,2*(a*e+b*c)-g


def row(word):
    zero=[Q(0)]*7
    return (coordinate(word,r,zero)[0],coordinate(word,m,zero)[0],
            *coordinate(word,cr,ci),coordinate(word,u,zero)[0])


def exact_words():
    rows=[row(w) for w in words]
    assert all(sum(c)==0 for c in zip(*rows))
    normal=(10640,-2430,4573,-9786,1565)
    short=[""]+["V"+"".join(w) for k in range(5) for w in product(("V","RV"),repeat=k)]
    scores=[sum(z*y for z,y in zip(normal,row(w))) for w in short]
    assert len(short)==32 and min(scores)==4
    print("Eight forward words: exact sum zero on each contrast.")
    print("Separating functional minimum on 32 words with 0..5 calls:",min(scores))


def selector(V,paths):
    if paths==3:
        # Chronological gates. Path 0 uses V V, path 1 V R V, path 2 V R V*.
        layers=[[V]*3,[I5,R,R],[V,V,I5],[I5,I5,V.conj().T]]
    else:
        layers=[]
        pieces=[w.split("V") for w in words]
        for j in range(1,7):
            layers.append([V if j<len(p) else I5 for p in pieces])
            if j<6:
                layers.append([R if j<len(p) and p[j]=="R" else I5 for p in pieces])
    # Householder preparation of the uniform path state from path 0.
    label=np.eye(paths)[:,0]-1/np.sqrt(paths)
    F=np.kron(np.eye(paths)-2*np.outer(label,label)/(label@label),I5)
    op=F.copy()
    for layer in layers:
        op=np.vstack([z@op[5*i:5*i+5] for i,z in enumerate(layer)])
    op=F@op
    check(op.conj().T@op,np.eye(len(op)))
    return op,2+len(layers)

def circuit(V,paths,expected=True):
    # Order: incoming bit, path, five-level device, local memory, action bit.
    G,depth=selector(V,paths)
    clean=np.eye(paths)[:,0]
    J0=np.kron(clean[:,None],J)
    K=J0.conj().T@G@J0
    check(K,np.outer(s,s) if expected else np.eye(2))
    P=J0@J0.conj().T
    H=5*paths
    # Swap external |1> and device contrast excitation, leaving path alone.
    swap=np.eye(10)
    swap[[1,5]]=swap[[5,1]]
    load=np.einsum('iabj,kl->ikablj',swap.reshape(2,5,2,5),np.eye(paths))
    load=np.kron(load.reshape(2*H,2*H),np.eye(4))
    lift=np.kron(np.eye(2),np.kron(G,np.eye(4)))
    copy=np.kron(np.eye(2),np.kron(P,np.eye(4))+np.kron(np.eye(H)-P,np.kron(X,np.eye(2))))
    write=load@lift.conj().T@copy@lift@load
    check(write.conj().T@write,np.eye(len(write)))
    bits=np.arange(4)
    use=np.kron(np.eye(2*H),np.eye(4)[:,bits^(bits>>1)])
    clear=np.kron(np.eye(2*H),np.eye(4)[:,bits^((bits&1)<<1)])
    # All 8 clean input columns. M and output need not start at zero.
    seed=np.kron(np.eye(2),np.kron((J0@s)[:,None],np.eye(4)))
    j=np.arange(8)
    check(write@seed,seed[:,j^((j>>2)<<1)] if expected else seed)
    tick=clear@use@write
    check(tick.conj().T@tick,np.eye(len(tick)))
    assert 2*depth+5==(17 if paths==3 else 31)
    return tick


def tape(tick,paths,N=3):
    # D=d(work)*4^N. Each tick touches work plus one (target,output) pair.
    dim=5*paths*2
    state=np.zeros([dim]+[4]*N+[2**N],dtype=complex)
    for n in range(2**N):
        state[(0,*(2*(n>>j&1) for j in range(N)),n)]=1
    local=tick.reshape([2,paths,5,2,2]*2).transpose(1,2,3,0,4,6,7,8,5,9)
    local=local.reshape(4*dim,4*dim)
    for j in range(N):
        x=state.swapaxes(1,j+1)
        state=(local@x.reshape(4*dim,-1)).reshape(x.shape).swapaxes(1,j+1)
        ideal=np.zeros_like(state)
        for n in range(2**N):
            pair=tuple((3 if h<=j else 2)*(n>>h&1) for h in range(N))
            ideal[(0,*pair,n)]=1
        check(state,ideal)


exact_words()
print("Same input J, same VJ. Plus = real two-step interferometer on Jd.")
print("model          gap         plus        3-path / 8-path read + action")
for name,V in zip(names,models):
    check(V@J,models[0]@J)
    plus=(1+np.vdot(J@d,V@V@J@d).real)/2
    gap=np.linalg.norm((V+V.conj().T)@J-2*J@A)**2
    for paths in (3,8):
        tape(circuit(V,paths),paths)
    print(f"{name:12s}  {gap:.8f}  {plus:.8f}  PASS / PASS")
for k in (3,8):
    circuit(I5,k,False)
print("No coupling: identity step writes no bit for either target.")
print("PASS: full unitaries, all clean inputs, 3 successive cells and 8 target strings, tolerance 2e-11.")
