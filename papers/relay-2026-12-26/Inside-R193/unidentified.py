"""R193. Synthetic matched scalar energies, realization and delayed failures."""
from itertools import product
import numpy as np


def boost(n,t):
    n=n/np.linalg.norm(n)
    h=np.sinh(t)
    c=np.cosh(t)
    M=np.eye(len(n)+1)
    M[0,0]=c
    M[1:,0]=M[0,1:]=h*n
    M[1:,1:]+=(c-1)*np.outer(n,n)
    return M


def alphabet(F):
    return {j:M for i,T in enumerate(F,1)
            for j,M in ((i,T),(-i,np.linalg.inv(T)))}


def tree(F,q):
    """Breadth first. Word products act on columns from right to left."""
    words=[()]
    X=q[:,None]
    edges={}
    layer=[0]
    for _ in range(2):
        nxt=[]
        for j in layer:
            for i,A in F.items():
                Z=np.column_stack([X,A@X[:,j]])
                if np.linalg.matrix_rank(Z,1e-9)==Z.shape[1]:
                    k=len(words)
                    words.append((i,)+words[j])
                    source,target=(j,k) if i>0 else (k,j)
                    assert (abs(i),source) not in edges
                    edges[abs(i),source]=target
                    nxt.append(k)
                    X=Z
                    if len(words)==len(q):
                        return words,edges,X
        layer=nxt
    raise AssertionError("short words did not span")


def read(F,q,l,w):
    z=q
    for i in reversed(w):
        z=F[i]@z
    return l@z


def sample(F,q,l,V,edges):
    """Only query the independent scalar words. Copy forced table entries."""
    n=len(V)
    U=[()]+[(i,) for i in range(1,n)]
    H=np.zeros((n,n))
    seen=set()
    def ask(w):
        assert w not in seen
        seen.add(w)
        return read(F,q,l,w)
    for i,u in enumerate(U):
        for j,v in enumerate(V):
            H[i,j]=H[0,edges[i,j]] if (i,j) in edges else ask(u+v)
    K=[]
    for i in range(1,n):
        J=np.zeros_like(H)
        J[0,:]=H[i,:]
        for j,v in enumerate(V):
            if (i,j) in edges:
                J[:,j]=H[:,edges[i,j]]
            else:
                for a in range(1,n):
                    J[a,j]=ask((a,i)+v)
        K.append(J)
    assert len(seen)==n*n+(n-1)**3-(n-1)
    assert max(map(len,seen))<=max(map(len,V))+2
    return H,K


def norm(M):
    return np.linalg.norm(M,2)


def check(a,b):
    assert np.allclose(a,b,atol=2e-8,rtol=1e-9)


def delay_family(F,T):
    """Account for all shorter words by exact reachability over rational matrices."""
    # t=log(2) gives cosh(t)=5/4 and sinh(t)=3/4.
    # After multiplying all maps by 4 the products are integral.
    for h in range(9):
        dim=4+h
        N=[np.eye(dim,dtype=np.int64)*4 for _ in range(3)]
        for i,M in enumerate(F):
            N[i][:4,:4]=np.rint(4*M).astype(np.int64)
        R={}
        path=[2]+list(range(4,dim))+[3]
        added=[np.zeros_like(N[0]) for _ in N]
        for j,(source,dest) in enumerate(zip(path,path[1:])):
            added[j%2][dest,source]=4
        for i,M in enumerate(N):
            inv=M.copy()
            inv[0,i+1]=inv[i+1,0]=-3
            R[i+1]=M+added[i]
            R[-(i+1)]=inv-added[i]
            assert np.array_equal(R[i+1]@R[-(i+1)],16*np.eye(dim))
        base={i:np.rint(4*A).astype(np.int64) for i,A in T.items()}
        # Track each possible monomial contribution to the difference by
        # summing its absolute weight. No cancellations are needed for zeros.
        # A diagonal join over the two models uses the 4 shared coordinates,
        # h intermediates and 4 additional coordinates for paths using the chain.
        W={}
        for i,G in R.items():
            P=np.zeros((dim+4,dim+4),dtype=np.int64)
            P[:4,:4]=base[i]
            P[4:,4:]=G
            P[4:,:4]=np.sign(i)*added[abs(i)-1][:,:4]
            W[i]=abs(P)
        total=sum(W.values())
        for q in (1,0):
            depth=h+3+q
            # Boolean reachability to avoid overflow in summed path counts.
            reached=np.eye(dim+4,dtype=np.int64)[:,q]
            for _ in range(depth):
                assert reached[4]==0
                reached=(total@reached>0).astype(np.int64)
            assert reached[4]==1
            steps=([1] if q==1 else [])+[2]+[1+j%2 for j in range(h+1)]+[3]
            a=np.eye(4,dtype=np.int64)[:,q]
            b=np.eye(dim,dtype=np.int64)[:,q]
            for i in steps:
                a,b=base[i]@a,R[i]@b
            assert b[0]-a[0]==4**depth*3**(2+q)//4**(2+q)
    print("Integer chain controls with 0 through 8 extra components passed at both initial energies.")


def run():
    rng=np.random.default_rng(19301)
    count=0
    for d in (2,3,4):
        n=d+1
        energy=np.eye(n)[0]
        for _ in range(10):
            N=np.eye(d)+.12*rng.normal(size=(d,d))
            A=alphabet([boost(w,rng.uniform(.4,.85)) for w in N])
            S=np.linalg.qr(rng.normal(size=(n,n)))[0]@np.diag(np.arange(1,n+1))
            B={i:S@M@np.linalg.inv(S) for i,M in A.items()}
            b=energy@np.linalg.inv(S)
            x=rng.normal(size=d)
            x/=np.linalg.norm(x)
            for q in (np.r_[0.,x],energy,np.r_[1.,x],np.r_[1.,.5*x]):
                count+=1
                V,edges,X=tree(A,q)
                if q[0]!=0:
                    assert max(map(len,V))==1
                H,K=sample(A,q,energy,V,edges)
                # q_B is the signed transfer. The samples take minus the B reading.
                qB=-S@q
                Hp,Kp=sample(B,qB,-b,V,edges)
                check(H,Hp)
                check(K,Kp)
                assert np.linalg.matrix_rank(H)==n
                M=[np.linalg.solve(H,J) for J in K]
                for i,T in enumerate(M,1):
                    check(X@T,A[i]@X)
                word=tuple(rng.choice(list(A),size=9))
                check(read(A,q,energy,word),read(alphabet(M),energy,H[0],word))
                # True nearby realizations in the same short-word coordinate chart.
                B2=alphabet([B[i]+1e-8*rng.normal(size=(n,n)) for i in range(1,n)])
                H2,K2=sample(B2,qB,-b,V,edges)
                s=np.linalg.svd(H,compute_uv=False)[-1]
                delta=norm(H2-H)
                assert s>delta
                for T,J,J2 in zip(M,K,K2):
                    bound=(norm(J2-J)+delta*norm(T))/(s-delta)
                    assert norm(np.linalg.solve(H2,J2)-T)<=bound+1e-11
    print(f"{count} oblique, changed-basis systems. Held-out length-nine energies and perturbation bounds passed.")
    # Three canonical directions. Inverse letters are included in every depth check.
    t=np.log(2.)
    F=[boost(n,t) for n in np.eye(3)]
    T=alphabet(F)
    e,x,y,z=np.eye(4)
    P=F[0]+np.outer(z,y)
    rival=alphabet([P,*F[1:]])
    for q,depth,witness in [(x,4,(3,1,2,1)),(e,3,(3,1,2))]:
        V,edges,X=tree(T,q)
        H,K=sample(T,q,e,V,edges)
        H2,K2=sample(rival,q,e,V,edges)
        check(H,H2)
        assert norm(K[0]-K2[0])>.1
        for j in range(depth):
            for w in product(T,repeat=j):
                check(read(T,q,e,w),read(rival,q,e,w))
        diff=read(rival,q,e,witness)-read(T,q,e,witness)
        check(diff,.75**(depth-1))
        print(f"40 scalar settings. All shorter words agree. Length {depth} energy difference {diff:.6f}.")
    larger=[]
    for j,A in enumerate(F):
        R=np.eye(5)
        R[:4,:4]=A
        if j==0:
            R[4,:4]=y
        if j==1:
            R[:4,4]=z
        larger.append(R)
    higher=alphabet(larger)
    def gap(w):
        return read(higher,np.r_[x,0],np.r_[e,0],w)-read(T,x,e,w)
    total=0
    for j in range(5):
        for w in product(T,repeat=j):
            assert abs(gap(w))<1e-11
            total+=1
    miss=gap((3,2,1,2,1))
    check(miss,.75**3)
    print(f"One extra dimension passes all {total} words through length four. Length five gap {miss:.6f}.")
    delay_family(F,T)
    print("PASS")


if __name__=="__main__":
    run()
