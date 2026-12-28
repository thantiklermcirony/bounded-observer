"""R357. Hidden memory and independent ticks. Exact counts and unitary checks."""
from fractions import Fraction as F
from itertools import product
from math import comb, sqrt
import numpy as np


def equal(x,y):
    np.testing.assert_allclose(x,y,atol=2e-11,rtol=2e-11)


def G(m,k):
    return sum(comb(m,j) for j in range(min(k,m)+1))


def needed(m,a,b):
    # Bernoulli parameter a/b, allowed error 1/100.
    rem=(99*b**m+99)//100
    for k in range(m+1):
        atom=a**k*(b-a)**(m-k)
        if rem<=atom*comb(m,k):
            N=G(m,k-1)+(rem+atom-1)//atom
            assert (N-G(m,k-1)-1)*atom<rem<=(N-G(m,k-1))*atom
            size=min(1<<m,G(m+1,k+2)-1)
            assert N<=size
            return k,N,size
        rem-=atom*comb(m,k)
    raise AssertionError("tail")


def finish(A,B):
    # Extend an isometry sending column frame A to B.
    equal(A.conj().T@A,np.eye(A.shape[1]))
    equal(B.conj().T@B,np.eye(B.shape[1]))
    k=A.shape[1]
    X=np.linalg.qr(A,mode='complete')[0][:,k:]
    Y=np.linalg.qr(B,mode='complete')[0][:,k:]
    U=B@A.conj().T+Y@X.conj().T
    equal(U@A,B)
    equal(U.conj().T@U,np.eye(len(U)))
    return U


def ternary_tick():
    # The third phase lies strictly inside the shortest spectral arc.
    z=(sqrt(5)+2j)/3
    U=np.diag([z,z.conjugate(),1])
    K=(sqrt(2/3)*U,sqrt(1/3)*U@U)
    probe=np.array([1.,1.,0.])/sqrt(2)
    M=np.column_stack([k@probe for k in K])
    e,V=np.linalg.eigh((M.conj().T@M).real)
    equal(e,[1/9,8/9])
    A,B=[sum(c*x for c,x in zip(w,K)) for w in V.T[::-1]]
    equal(A.conj().T@A+B.conj().T@B,np.eye(3))
    equal(max(np.linalg.eigvalsh(B.conj().T@B)),1/9)
    assert np.linalg.norm(B@np.array([0.,0.,1.]))**2<1/9
    return U,K,(A,B)


def tree(m,k,K):
    # 'x' after the first overflow is a padding symbol. Stop making choices.
    levels=[['']]
    edges=[]
    for _ in range(m):
        new=[]
        for word in levels[-1]:
            if word.count('1')>k:
                edges.append((word,word+'x',np.eye(3)))
                new.append(word+'x')
            else:
                for j in (0,1):
                    edges.append((word,word+str(j),K[j]))
                    new.append(word+str(j))
        levels.append(new)
    labels=sum(levels,[])
    size=len(labels)
    assert size==G(m+1,k+2)-1
    where={w:j for j,w in enumerate(labels)}
    width=3*(size-len(levels[-1]))
    A=np.eye(3*size,dtype=complex)[:,:width]
    B=np.zeros_like(A)
    for u,v,op in edges:
        j,i=3*where[u],3*where[v]
        B[i:i+3,j:j+3]=op
    return finish(A,B),[i for i,w in enumerate(labels) if w.count('1')>k]


def controls(rng,m):
    for _ in range(m):
        z=rng.normal(size=(6,6))+1j*rng.normal(size=(6,6))
        yield np.linalg.qr(z)[0]


def simulation(trials=24):
    _,K,rotated=ternary_tick()
    m,k=4,1
    W,bad=tree(m,k,rotated)
    d=len(W)//3
    tail=sum(comb(m,j)*8**(m-j) for j in range(k+1,m+1))/9**m
    rng=np.random.default_rng(357)
    for sequence in range(trials+1):
        initial=np.zeros((3,2),complex)
        initial[0,0]=1
        state=np.zeros((d,3,2),complex)
        state[0]=initial
        rho=np.outer(initial.ravel(),initial.ravel())
        for V in controls(rng,m):
            if not sequence:
                V=np.eye(6)
            state=(state.reshape(d,6)@V.T).reshape(d*3,2)
            state=(W@state).reshape(d,3,2)
            rho=V@rho@V.conj().T
            ops=[np.kron(op,np.eye(2)) for op in K]
            rho=sum(op@rho@op.conj().T for op in ops)
        out=state.reshape(d,6)
        sigma=out.T@out.conj()
        delta=np.sum(abs(np.linalg.eigvalsh(sigma-rho)))/2
        fail=np.linalg.norm(state[bad])**2
        assert delta<=fail+1e-11 and fail<=tail+1e-11
        if not sequence:
            equal(fail,tail)
    print(f"Three phases, m=4, k=1: tree dimension {d}, tail {tail:.8f}.")
    print(f"One completed unitary, {trials} coherent feedback circuits and one tail witness.")


def two_blocks():
    # Initial four mixed labels, then a coherent four-label program.
    words=list(product((1,2),repeat=2))
    p=[F(2**w.count(1),9) for w in words]
    R=len(words)
    cells=[]
    lo=F(0)
    for j,t in enumerate(p):
        for z in range(R):
            u=max(lo,F(z,R))
            v=min(lo+t,F(z+1,R))
            if u<v:
                cells.append((z,j,v-u))
        lo+=t
    d=len(cells)
    assert d<=2*R-1
    B=np.array([[sqrt(w)*np.exp(2j*np.pi*z*x/R) for x in range(R)]
                for z,j,w in cells])
    A=np.eye(d,dtype=complex)[:,:R]
    change=finish(A,B)
    U,K,_=ternary_tick()
    rng=np.random.default_rng(358)
    for _ in range(12):
        V=list(controls(rng,4))
        out=np.zeros((6,6),complex)
        psi=np.eye(6,dtype=complex)[0]
        exact=np.outer(psi,psi.conj())
        for v in V:
            exact=v@exact@v.conj().T
            operators=[np.kron(op,np.eye(2)) for op in K]
            exact=sum(op@exact@op.conj().T for op in operators)
        for x in range(R):
            state=np.outer(A[:,x],psi)
            for j,v in enumerate(V):
                if j==2:
                    state=change@state
                state=state@v.T
                for i,(_,y,_) in enumerate(cells):
                    t=(words[i%R][j] if j<2 else words[y][j-2])
                    state[i]=np.kron(np.linalg.matrix_power(U,t),np.eye(2))@state[i]
            out+=float(p[x])*state.T@state.conj()
        equal(exact,out)
    print(f"Mixed launch: {d} labels, initial rank {R}, four exact calls, 12 circuits.")


def two_calls():
    # One fixed 3-state mixed source. The middle row of the Fourier rotation
    # has squared entries 1/3, as required for the extra step.
    U,K,_=ternary_tick()
    R=np.exp(2j*np.pi*np.outer(np.arange(3),np.arange(3))/3)/sqrt(3)
    equal(R.conj().T@R,np.eye(3))
    D=np.array([np.diag(np.kron(T,np.eye(2))) for T in (U,U@U,U)])
    rng=np.random.default_rng(359)
    for _ in range(12):
        V=list(controls(rng,2))
        initial=np.eye(6,dtype=complex)[0]
        rho=np.outer(initial,initial.conj())
        for v in V:
            rho=v@rho@v.conj().T
            ops=[np.kron(op,np.eye(2)) for op in K]
            rho=sum(op@rho@op.conj().T for op in ops)
        out=np.zeros_like(rho)
        for j,p in enumerate((2/3,1/3)):
            state=np.outer(np.eye(3)[j],initial)
            for v in V:
                state=R@((state@v.T)*D)
            out+=p*(state.T@state.conj())
        equal(out,rho)
    print("Three-state mixed launch, same unitary twice, 12 coherent circuits.")


def port(m=20):
    # Swap versus identity from the first basis site. Diagonal signs can
    # only change a phase along each deterministic program.
    f=[(1+F(-1,3)**t)/2 for t in range(m+1)]
    cuts=sorted(set(f+[F(0)]))
    prob=[]
    words=[]
    for a,b in zip(cuts,cuts[1:]):
        x=[int((a+b)/2>=p) for p in f]
        words.append(tuple(x[j]!=x[j+1] for j in range(m)))
        prob.append(b-a)
    for t in range(m+1):
        assert sum(p for p,w in zip(prob,words) if sum(w[:t])%2==0)==f[t]
    assert len(words)<=m+1 and len(words)<2**m
    print(f"One port with signs: {len(words)} programs, {m*len(words)} labels with counter.")


def final_time_only(m=20):
    # U=Z. Realize every uninterrupted endpoint channel in a single unitary.
    d=2*m+1
    pieces=[]
    for t in range(m+1):
        V=np.zeros((2*d,2))
        if not t:
            V[:2]=np.eye(2)
        else:
            p=(1+(-1/3)**t)/2
            i=2*(2*t-1)
            V[i:i+2]=sqrt(p)*np.eye(2)
            V[i+2:i+4]=sqrt(1-p)*np.diag([1.,-1.])
        pieces.append(V)
    W=finish(np.hstack(pieces[:-1]),np.hstack(pieces[1:]))
    x=pieces[0]
    for v in pieces:
        equal(x,v)
        x=W@x
    print(f"No interventions: {d} labels reproduce all {m} endpoint channels.")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    print("Error 0.01. Ceil(log2 dimension), including any internal counter.")
    print(" m    lambda   k   lower   tree-or-exact   exact")
    for m in (16,64,256,1024):
        for b in (3,9):
            k,N,cap=needed(m,1,b)
            if m==1024 and b==3:
                assert (N-1).bit_length()==(N+m-2).bit_length()==968
            print(f"{m:4}   1/{b}   {k:3}   {(N-1).bit_length():4}       {(cap-1).bit_length():4}      {m:4}")
    simulation()
    two_blocks()
    two_calls()
    port()
    final_time_only()
    print("PASS")
