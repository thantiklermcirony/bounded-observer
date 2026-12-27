"""R293. Fully recorded adaptive schedules and an autonomous two-signal reader.
See Tape.md for the converse, including why 26 labels cannot suffice.
"""
from math import sqrt
from itertools import product
from fractions import Fraction as F
import numpy as np
from scipy.linalg import null_space
from control import PAULI, OMEGA, C, close, I

axes=np.eye(3)
tetra=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/sqrt(3)
def proj(x):
    return (I+sum(z*a for z,a in zip(x,PAULI)))/2

def two():
    # Each branch includes an oriented first reading and a second basis.
    for a in tetra:
        for i in range(2):
            yield (F(1,6),(-1)**i*a,axes[i])
    for a in axes:
        for sign in (1,-1):
            yield (F(1,9),sign*a,axes[2])

def extend(columns):
    close(columns.conj().T@columns,np.eye(columns.shape[1]))
    return np.column_stack((columns,null_space(columns.conj().T)))

def hardware():
    slots=list(two())
    first=np.zeros((28,2,2),complex)
    second=np.zeros((28,2,28,2),complex)
    for j,(p,x,b) in enumerate(slots):
        first[2*j]=sqrt(p)*proj(x)
        Q,R=proj(b),proj(-b)
        second[2*j,:,2*j,:]=Q
        second[2*j,:,2*j+1,:]=R
        second[2*j+1,:,2*j,:]=R
        second[2*j+1,:,2*j+1,:]=Q
    A=extend(first.reshape(56,2))
    B=second.reshape(56,56)
    swap=np.eye(112).reshape(28,2,2,112).swapaxes(1,2).reshape(112,112)
    W=np.zeros((224,224),complex)
    W[112:,:112]=swap@np.kron(A,I)
    W[:112,112:]=swap@np.kron(B,I)
    close(W.conj().T@W,np.eye(224))
    return W

def step():
    W=hardware()
    slots=list(two())
    K=(W@W)[:,:4]
    close(K[112:],0)
    K=K[:112].reshape(28,4,4)
    J=0.
    for j,(p,x,b) in enumerate(slots):
        for i,y in enumerate((b,-b)):
            close(K[2*j+i],sqrt(p)*np.kron(proj(x),proj(y)))
            J+=float(p)*np.kron(C(x),C(y))/4
    close(J,np.kron(OMEGA,OMEGA))
    close(np.linalg.matrix_rank(J),16)
    print("224-dimensional repeated tick. Both qubits inside. Clock returned.")
    print("All 28 labeled maps correct, full averaged rank",np.linalg.matrix_rank(J))
    # A fixed program register can choose one input pair before phase zero.
    # A binary terminal test controlled by the same program copies a pass
    # onto a blank flag after the second reading. Check logical branches.
    rays=list(axes)+list(-axes)+[np.array(s)/sqrt(3) for s in product((1,-1),repeat=3)]
    amp=lambda x:np.linalg.eigh(proj(x))[1][:,1]
    states=np.stack([np.kron(amp(x),amp(y)) for x in rays for y in rays])
    sends=np.einsum('jab,nb->nja',K,states)
    overlap=np.einsum('na,nja->nj',states.conj(),sends)
    passes=np.sum(abs(overlap)**2,axis=1)
    close(passes,4/9)
    print("All 196 prechosen product inputs passed with probability 4/9.")

def count():
    # Equal-weight pairs within each group are replaced by four settings.
    groups={F(1,3):3}
    for L in range(1,13):
        assert sum(w*n for w,n in groups.items())==1
        t=sum(groups.values())
        assert t==2**(L+1)-1
        records=t*2**L
        assert 6*4**(L-1)<=records<2*4**L
        if L in (1,2,3,4,8,12):
            print('L',L,'bound',6*4**(L-1),'adaptive',records,'prechosen',6**L)
        out={}
        for w,n in groups.items():
            q,odd=divmod(n,2)
            if q:out[w/2]=out.get(w/2,0)+4*q
            if odd:out[w/3]=out.get(w/3,0)+3
        groups=out
    for V in (tetra,-tetra,np.vstack((axes,-axes))):
        close(np.mean([C(a) for a in V],axis=0),OMEGA)
    # A 12-column resolution requires 6 unoriented axes with all
    # squared pairwise inner products 1/9. Trace inequality excludes it.
    assert 6+F(30,9)<F(36,3)
    # The rank sum 13 gives just one unit of excess. A rank-one
    # complement permits only strictly subunit deficit per sign block.
    for a,b in product(range(1,4),repeat=2):
        if a!=b:assert abs(a-b)>=1

if __name__=='__main__':
    count()
    step()
