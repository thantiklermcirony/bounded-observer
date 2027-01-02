"""Integer certificate. Python 3.11, NumPy and SciPy. No floating point decisions."""
from fractions import Fraction as Q
from math import isqrt, factorial
import numpy as np
from scipy.sparse import coo_matrix

CAP, DEPTH, RATE, END, DEG = 48, 112, 12, 60, 12
S = 2**50
U = 2**22
CUT = S//U
TOL = Q(1,10**7)
LIMIT = CAP*(CAP-1)//2 + (CAP-1)*DEPTH
TAIL = Q(51,10*RATE)**(DEG+1)/factorial(DEG+1)


def graph(cap=CAP, depth=DEPTH):
    sites = [(x,y) for x in range(1,cap) for y in range(1,cap+1-x)]
    index = {s:i for i,s in enumerate(sites)}
    M = len(sites)
    D = M+(cap-1)*depth
    rows,cols,vals = [],[],[]
    def link(u,v,h):
        rows.extend([u,v])
        cols.extend([v,u])
        vals.extend([h,h])
    for i,(x,y) in enumerate(sites):
        if y>1:
            link(i,index[x+1,y-1],2)
        if y==1:
            base=M+(x-1)*depth
            link(i,base,2)
            for k in range(depth-1):
                link(base+k,base+k+1,2)
    A=coo_matrix((np.array(vals,np.int64),(rows,cols)),shape=(D,D)).tocsr()
    rows,cols,vals=[],[],[]
    for i,(x,y) in enumerate(sites):
        if x+y==cap:
            continue
        if x==1:
            link(i,index[x+1,y],1)
        if y==1:
            link(i,index[x,y+1],1)
    B=coo_matrix((np.array(vals,np.int64),(rows,cols)),shape=(D,D)).tocsr()
    assert (A-A.T).nnz==(B-B.T).nnz==0
    assert A.max()==2 and B.max()==1 and max(np.asarray(B.sum(axis=1)).ravel())<=2
    assert max(np.asarray(A.sum(axis=1)).ravel())<=4
    return A, B, index, M


def bound_norm(v):
    # For each initial state take a rigorous upper bound on the real+imag norm.
    z=(np.abs(v)+CUT-1)//CUT
    assert int(z.max())<4*U
    squares=np.sum(z*z,axis=0,dtype=np.int64)
    return tuple(1+isqrt(int(squares[i])+int(squares[i+2])) for i in (0,1))


def run(j,A,B,idx,M):
    H=(100*A+j*B).tocsr()
    assert H.dtype==np.int64 and H.shape==(LIMIT,LIMIT)
    assert max(np.asarray(abs(H).sum(axis=1)).ravel())<=510
    boundary=[idx[1,CAP-1],idx[CAP-1,1]]
    Bshort=B[np.flatnonzero(np.diff(B.indptr))]
    V=np.zeros((LIMIT,4),dtype=np.int64)
    V[idx[1,34],0]=S
    V[idx[1,35],1]=S
    leak=np.zeros(4,dtype=np.int64)
    integ=[0,0]
    largest=[0,0]
    for it in range(RATE*END+1):
        if it>=48*RATE:
            v=bound_norm(V[:M])
            largest=[max(x,y) for x,y in zip(largest,v)]
        wt=1 if it==0 or it==RATE*END else 2
        b=bound_norm(Bshort@V)
        for i in range(2):
            integ[i]+=wt*b[i]
        if it==RATE*END:
            break
        term = V
        even = V.copy()
        odd = np.zeros_like(V)
        incident=np.abs(V[boundary]).sum(axis=0)
        for k in range(1,DEG+1):
            term=(H@term)//(100*RATE*k)
            incident+=np.abs(term[boundary]).sum(axis=0)
            add = odd if k%2 else even
            if k%4<2:
                add += term
            else:
                add -= term
        # Scale before summing to protect against accumulated overflow.
        leak+=(incident+CUT-1)//CUT
        even[:,:2]+=odd[:,2:]
        even[:,2:]-=odd[:,:2]
        V=even
    for i in range(2):
        # Integral of norm(B psi) via linear interpolation, ||B psi''||<22.
        I=Q(integ[i],2*RATE*U)+END*(2*TOL+Q(22,12*RATE**2))
        # Boundary sum of absolute Taylor terms, real and imaginary.
        F=Q(int(leak[i])+int(leak[i+2]),U*RATE)+END*2*TOL
        root=Q(largest[i],U)+TOL+Q(11,8*RATE**2)
        total=root+I/200+Q(55,100)*F
        print(j,35+i,*(f"{float(x):.8f}" for x in (root,I,F,total,total*total)),flush=True)
        assert total**2<Q(1,20)


def main():
    assert isqrt(2*LIMIT)+1<=120
    # For each rounding step the factor propagating error to later terms is <=.425.
    one_step=2*TAIL+DEG*Q(120,S)*Q(40,23)
    assert (RATE*END+1)*one_step<TOL
    assert 2*S*510<2**63 and 4*U*4*U*LIMIT<2**63
    assert Q(51,10)**2*(4+Q(55,100)**2)<121
    A,B,index,M = graph()
    print("m*100 L | base norm, making integral, edge integral, uniform norm, failure")
    for j in range(45,56):
        run(j,A,B,index,M)
    print("All bounds passed for times 48 to 60, making 0.45 to 0.55.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    main()
