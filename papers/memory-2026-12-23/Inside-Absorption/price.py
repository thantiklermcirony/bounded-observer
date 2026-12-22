"""Compare full reduced maps and the optimal bit price for a stationary hand."""
from apparatus import *
from scipy.optimize import brentq

def equal_channels():
    # Each column of the Fourier address unitary is uniform in modulus.
    # Compare conjugated Choi matrices for every possible initial cell basis word.
    shells=0
    maxdiff=0.
    for n in (2,3,4):
        for k in range(2*n+1):
            words=site_words(n,k)
            d=len(words)
            m=n*(n-1)
            C=cell(n,k).reshape(m,d,m,d)
            def choi(i):
                A=C[:,:,i,:].reshape(m,d*d)
                return adj(A)@A
            target=choi(0)
            for i in range(m):
                M=choi(i)
                maxdiff=max(maxdiff,np.max(abs(target-M)))
                check(target,M)
            S=snapshot(words).reshape(n,2,d,n,2,d)
            for b in (0,1):
                def snap(i):
                    A=S[:,:,:,i,b,:].reshape(n,2*d*d)
                    return adj(A)@A
                for i in range(n):check(snap(0),snap(i))
            shells+=1
    print('%d shells for n=2..4, every initial basis cell and sampling address: full reduced maps agree.'%shells)
    print('Largest absolute Choi discrepancy below 1e-12:',bool(maxdiff<1e-12))
    assert maxdiff<1e-12

def best(weights,g,alpha):
    # Joint probabilities of hand mode and input bit ordered 0,1.
    q=g[:,None]*np.array([[.5,.5]])
    score=weights[:,None]*(np.array([[1.,-1.]])-alpha)
    if alpha==1:return g[:,None]*np.array([[1.,0.]]),math.log(2)
    def tilted(s):return q*np.exp(s*score)
    s=0. if alpha==0 else brentq(lambda x:(tilted(x)*score).sum(),0.,150.,xtol=1.e-14)
    tab=tilted(s)
    r=tab/tab.sum()
    check((r*score).sum(),0.)
    div=(r*np.log(r/q)).sum()
    check(div,-math.log(tab.sum()))
    uniform=((1+alpha)*math.log1p(alpha)+(1-alpha)*math.log1p(-alpha))/2
    assert div<=uniform+1.e-12
    return r,div

def memory_test():
    n=2
    C=np.zeros((18,18),complex)
    words=list(it.product(range(3),repeat=n))
    for k in range(5):
        idx=[i+9*j for j in range(2) for i,w in enumerate(words) if sum(w)==k]
        C[np.ix_(idx,idx)]=cell(n,k)
    A=np.kron(np.eye(4),C)
    B=np.zeros_like(A)
    for c in range(2):
        inds=[a*18+c*9+i for a in range(4) for i in range(9)]
        B[np.ix_(inds,inds)]=snapshot(words)
    R=72
    D=sp.block_diag([np.eye(R),A,B@A]).toarray()
    N=np.diag([sum(w) for w in words])
    K=np.kron(np.eye(8),N)
    G=np.diag([1.,1.],1)/math.sqrt(2)
    G=G+G.T
    H=D@(np.kron(G,np.eye(R))+np.kron(np.eye(3),K))@adj(D)
    beta=math.log(5/4)
    labels=expm(-beta*N)
    tau=labels/labels.trace()
    ev,V=np.linalg.eigh(G)
    g=np.exp(-beta*ev)
    Z=g.sum()*labels.trace()*8
    g/=g.sum()
    for a in (0.,.5,.8,.98,.999,1.):
        r,div=best(V[0]**2,g,a)
        undressed=np.zeros_like(H)
        for j in range(3):
            # Sampling address, bit, contact flag, group. No blank address or flag.
            Bmem=np.kron(np.kron(np.eye(2)/2,np.diag(r[j])),np.eye(2)/2)
            undressed+=np.kron(pure(V[:,j]),np.kron(Bmem,tau))
        state=D@undressed@adj(D)
        check(H@state,state@H)
        check(state.trace(),1.)
        e=np.linalg.eigvalsh(state)
        e=e[e>1.e-12]
        cost=e@np.log(e)+beta*np.trace(state@H).real+math.log(Z)
        check(cost,div)
        def bit(t):
            probs=state.diagonal().real[t*R:(t+1)*R].reshape(2,2,2,9)
            return probs[:,1].sum()/probs.sum()
        check(bit(0),(1-a)/2)
        check(bit(2),(1-a)/2+a*20/61)
        print('216-state apparatus, contrast %.3f, optimum %.9f nats, bit %.9f -> %.9f'%(a,abs(cost),bit(0),bit(2)))

def capacity():
    for n in range(3,81):
        P=kernel(n,n)
        T=max(2,n//2)
        val=np.linalg.matrix_power(P,T)[:,-1]
        assert min(val)>0
        assert min(np.linalg.matrix_power(P,T-1)[:,-1])==0.
    # Isometric dilation of the final count for all input configurations.
    for n in range(3,7):
        words=site_words(n,n)
        W=len(words)
        J=layers(n,n)
        init=[J.index(x.count(1)) for x in words]
        P=np.linalg.matrix_power(kernel(n,n),max(2,n//2))
        tables=[np.diag(np.sqrt(P[init,j])) for j in range(len(J))]
        check(sum(adj(B)@B for B in tables),np.eye(W))
        assert all(np.diag(tables[-1])>0)
        print('At threshold, n=%d, required and sufficient pure environment dimension %d.'%(n,W))
    n=61
    print('Threshold n=61, pure dimension',sum(math.comb(n,j)*math.comb(n-j,(n-j)//2) for j in layers(n,n)))
    print('First all-positive last column checked at n=3..80.')
if __name__=='__main__':
    equal_channels()
    memory_test()
    capacity()
