"""Two-read clock tests. Finite unitaries and synthetic comparisons only."""
import numpy as np
from scipy.linalg import expm, block_diag

rng = np.random.default_rng(503)
eye = np.eye

def adj(A):
    return A.conj().T

def check(a,b):
    np.testing.assert_allclose(a,b,rtol=0,atol=3e-10)

def law(n,k):
    # t = 1,...,n in the paper. Array indices begin at 0.
    P = np.zeros((n,n))
    for draws in np.ndindex(*([n]*k)):
        i,j = sorted(draws)[:2]
        P[i,j] += 1/n**k
    return P

def phase(n):
    return np.exp(2j*np.pi*rng.random(n))

def required(n,r,full):
    return (n*(n+1)*(n+2)//6 + r*n*(n+1)//2
            if full else n*n+r*(2*n-1))

def machine(P,r,full):
    n = len(P)
    i,j = np.nonzero(P)
    psi = np.sqrt(P[i,j])
    check(psi@psi,1)
    B = psi[:,None]
    dims = [1]
    tags = []
    for t in range(n):
        a,b = (i==t),(j==t)
        if full:
            # Histories split only when their next pair of flags differs.
            pair = np.where(i<=t,i+1,0)*(n+1)+np.where(j<=t,j+1,0)
            candidates = [psi*(pair==k) for k in np.unique(pair)]
        else:
            candidates = [psi*a,psi*b]
        for col in candidates:
            v = col-B@(B.T@col)
            if np.linalg.norm(v)>1e-9:
                B = np.column_stack([B,v/np.linalg.norm(v)])
        check(B.T@B,eye(B.shape[1]))
        def tag(mask):
            if full:
                return B.T@(mask[:,None]*B)
            x = B.T@(mask*psi)
            return np.outer(x,x)/(x@x)
        tags.append((tag(a),tag(b)))
        dims.append(B.shape[1])
    dims += [dims[-1]]*(r-1)
    offsets = np.cumsum([0]+dims)
    blocks = [np.arange(u,v) for u,v in zip(offsets,offsets[1:])]
    d = int(offsets[-1])
    assert d==required(n,r,full)
    U,Q,R = [np.zeros((d,d)) for _ in range(3)]
    loan = int(offsets[-2])
    for h in range(1,len(blocks)):
        take = dims[h]-dims[h-1]
        src = np.r_[blocks[h-1],np.arange(loan,loan+take)]
        loan += take
        U[blocks[h],src] = 1
        if h<=n:
            Q[np.ix_(src,src)],R[np.ix_(src,src)] = tags[h-1]
    assert loan==d-1
    U[0,loan] = 1
    check(U.T@U,eye(d))
    for q in [Q,R]:
        check(q@q,q)
        check(q.T,q)
    return U,Q,R,blocks

def read(clock,x,y):
    U,Q,R,blocks = clock
    n = len(x)
    d = len(U)
    v = eye(d,dtype=complex)[:,0]
    for h,idx in enumerate(blocks):
        check(np.linalg.norm(v[idx]),1.)
        if h<n:
            v += (x[h]-1)*(Q@v)
            v += (y[h]-1)*(R@v)
        if h<len(blocks)-1:
            v = U@v
    return v

def checks():
    count = 0
    for n in range(2,7):
        for k in (2,3):
            P = law(n,k)
            for r in (1,3):
                for full in (False,True):
                    clock = machine(P,r,full)
                    ones = np.ones(n)
                    blank = read(clock,ones,ones)
                    for _ in range(4):
                        x,y,s,t = [phase(n) for _ in range(4)]
                        v = read(clock,x,y)
                        check(np.vdot(blank,v),x@P@y)
                        if full:
                            check(np.vdot(v,read(clock,s,t)),
                                  (x.conj()*s)@P@(y.conj()*t))
                        count += 1
                    if k==2:
                        x = (-1.)**np.arange(n)
                        c = np.vdot(read(clock,x,ones),read(clock,x,-ones))
                        predicted = -1 if full else 1-2*sum(1/(2*i+1) for i in range(n))/n**2
                        check(c,predicted)
    print(count,"complex reference comparisons passed, including exact flag windows.")
    print("i.i.d. ordered pair. Shared alternating first tags, second arm flipped.")
    print(" N   thin size  full size  thin minus chance   full minus chance")
    for n in [2,3,8,32]:
        p = sum(1/(2*i+1) for i in range(n))/n**2
        print("%2d %10d %10d %18.9f %19d"%(n,required(n,1,False),required(n,1,True),p,1))

def block_tick(clock,W,X,Y):
    U,Q,R,blocks = clock
    d = len(U)*len(W)
    O = (eye(d)+np.kron(R,Y-eye(len(Y))))@(eye(d)+np.kron(Q,X-eye(len(X))))
    T = np.kron(U,eye(len(W)))@O@np.kron(eye(len(U)),W)
    check(T@adj(T),eye(d))
    return T

def internal():
    # A qubit with an unknown turn per slot, two incompatible signs,
    # and a pure test input outside the fixed axis of the turn.
    n,r = 3,2
    X = np.array([[0,1],[1,0]],complex)
    Y = np.diag([1.,-1.])
    W = expm(-1j*(.32*X+.23*Y))
    a = np.array([1.,2j])/np.sqrt(5.)
    for k in (2,3):
        P = law(n,k)
        expected = 0j
        signed = 0.
        for i,j in zip(*np.nonzero(P)):
            V = np.linalg.matrix_power(W,i+1)
            L = np.linalg.matrix_power(W,j-i)
            b = V@a
            expected += P[i,j]*np.vdot(L@b,Y@L@X@b)
            for u,v in np.ndindex(2,2):
                s,t = (-1.)**u,(-1.)**v
                vec = ((eye(2)+t*Y)@L@(eye(2)+s*X)@b)/4
                signed += P[i,j]*s*t*np.linalg.norm(vec)**2
        check(expected.real,signed)
        for full in [False,True]:
            clock = machine(P,r,full)
            U,Q,R,blocks = clock
            T = block_tick(clock,W,X,Y)
            C = block_tick(clock,W,eye(2),eye(2))
            blank = np.kron(eye(len(U))[:,0],a)
            signal = blank.copy()
            for step in range(1,n+r):
                signal = T@signal
                blank = C@blank
                if step>=n:
                    check(np.vdot(blank,signal),expected)
            # Close the reader with a single static Hamiltonian acting
            # on both arms. Remove only the wrapping inputs of each tick.
            cut = np.ones(len(U))
            cut[blocks[-1]] = 0.
            cut = np.kron(np.diag(cut),eye(2))
            A = block_diag(C@cut,T@cut)
            H = A+adj(A)
            w,L = np.linalg.eigh(H)
            v0 = np.kron(np.ones(2)/np.sqrt(2),np.kron(eye(len(U))[:,0],a))
            ready = np.concatenate(blocks[n:])
            record = np.ravel(np.column_stack([2*ready,2*ready+1]))
            path = np.diag(np.ones(n+r-1),1)
            path = path+path.T
            tested = 0
            for time in np.linspace(.3,8,29):
                state = L@(np.exp(-1j*w*time)*(adj(L)@v0))
                b,c = state.reshape(2,-1)[:,record]
                p = np.linalg.norm(b)**2+np.linalg.norm(c)**2
                check(p,np.linalg.norm(expm(-1j*path*time)[n:,0])**2)
                assert p>1.e-8
                check(2*np.vdot(b,c)/p,expected)
                tested += 1
            print("%d marks, full=%s, %d inspections, conditional sign % .8f"%
                  (k,full,tested,signed))
if __name__=="__main__":
    checks()
    internal()
