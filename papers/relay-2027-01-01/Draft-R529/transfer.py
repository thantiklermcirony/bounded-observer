"""Deterministic synthetic checks of Transfer.md. Requires NumPy."""
from itertools import product
import numpy as np

rng = np.random.default_rng(52927)
signs = (1,-1)


def basis_matrix(size, angle):
    z = rng.normal(size=(size,size))+1j*rng.normal(size=(size,size))
    a = np.eye(size)+angle*(z-z.conj().T)/np.sqrt(2*size)
    return np.linalg.qr(a)[0]


def on(v,M,j):
    return np.moveaxis(np.tensordot(M,v,axes=(1,j)),0,j)


def local(v,projs,idx,s):
    for j in idx:
        v = on(v,projs[j][s],j)
    return v


def norm2(v):
    return np.vdot(v,v).real


def equal_test(k,m,size):
    psi=np.zeros((2,)*k,complex)
    psi[(0,)*k]=np.sqrt(.6)
    psi[(1,)*k]=np.sqrt(.4)
    pi=[]
    for _ in range(m):
        row=[]
        for __ in range(k):
            u=basis_matrix(2,size)
            row.append({s:np.outer(u[:,i],u[:,i].conj()) for i,s in enumerate(signs)})
        pi.append(row)
    allsites=list(range(k))
    def agree(v,i,idx):
        return sum(local(v,pi[i],idx,s) for s in signs)

    eps=[max(0.,1-norm2(agree(psi,i,allsites))) for i in range(m)]
    v=psi.copy()
    for i in range(m):
        v=agree(v,i,allsites)
    coarse=norm2(v)
    assert 1-coarse<=4*sum(eps)+1e-10
    def success(idx):
        frac=0.
        for x in product(signs,repeat=m):
            v=psi.copy()
            for i,s in enumerate(x):
                v=local(v,pi[i],idx,s)
            frac+=norm2(v)
        return frac
    fine=success(allsites)
    missing=[]
    for c in allsites:
        val=success([j for j in allsites if j!=c])
        assert val>=coarse-1e-10
        missing.append(val)
    assert (k-1)*(1-fine)<=sum(1-x for x in missing)+1e-10
    assert 1-fine<=4*k/(k-1)*sum(eps)+1e-10
    return 1-fine,sum(eps)


def parity_test(m,angle,fair):
    d=2**m
    letters=list(product(signs,repeat=m))
    bits=np.array(letters)
    law=np.ones(d) if fair else rng.uniform(.01,1.,d)
    law/=law.sum()
    state=np.zeros((d,d,d),complex)
    for i,p in enumerate(law):
        state[i,i,i]=np.sqrt(p)
    eye=np.eye(d)
    def rotated(lab):
        v=basis_matrix(d,angle)
        return (v*lab)@v.conj().T
    def parity(idx):
        return np.prod(bits[:,idx],axis=1) if idx else np.ones(d)

    A=[rotated(bits[:,j]) for j in range(m)]
    # A fixed Lüders readout for every mask.
    word_states=[]
    for x in letters:
        v=state.copy()
        for j,s in enumerate(x):
            v=on(v,(eye+s*A[j])/2,0)
        word_states.append(v)
    px=np.array([norm2(v) for v in word_states])
    assert abs(px.sum()-1)<1e-10
    if angle==0:
        assert np.max(abs(px-law))<1e-12
    measured=[]
    bound=[]
    errs=[]
    exact=[]
    for mask in product([0,1],repeat=m):
        idx=[i for i,b in enumerate(mask) if b]
        p=parity(idx)
        beta=px@p
        t=rotated(p) if idx else eye
        first=t
        M=np.vdot(state,on(state,t,1)).real
        bad=0.
        cur=1
        for i,u in enumerate(mask):
            other=3-cur
            Av=on(state,A[i],0)
            if u:
                rest=[j for j in idx if j>i]
                nxt=rotated(parity(rest)) if rest else eye
                Dv=on(on(state,t,cur),nxt,other)
                cur,t=other,nxt
            else:
                Dv=on(state,rotated(bits[:,i]),other)
            bad+=norm2(Av-Dv)/4
        if not idx:
            bad=0.
        # Actual agreement between A's full transcript and B's original parity.
        fail=sum(norm2(on(v,(eye-p[i]*first)/2,1)) for i,v in enumerate(word_states))
        assert fail<=4*bad+1e-10
        assert abs(beta-M)<=2*fail+1e-10
        bound.append(min(1.,abs(M)+8*bad)**2)
        measured.append(M**2)
        errs.append(bad)
        exact.append(beta**2)
    purity=px@px
    assert abs(np.mean(exact)-purity)<1e-10
    assert purity<=np.mean(bound)+1e-10
    assert purity<=np.mean(measured)+16*np.mean(errs)+1e-10
    return purity,np.mean(bound)

def finite_summary(m,d,angle):
    # Each local state encodes a sequence. Genuine overlapping measurements
    # result by separately rotating each question's local projectors.
    words=list(product(signs,repeat=m))
    n=len(words)
    word_out=np.zeros((n,m+1),dtype=int)
    functions=np.empty((m,2,d),dtype=int)
    for i in reversed(range(m)):
        functions[i,0]=rng.integers(0,d,d)
        functions[i,1]=(functions[i,0]+rng.integers(1,d,d))%d
        for h,x in enumerate(words):
            word_out[h,i]=functions[i,signs.index(x[i]),word_out[h,i+1]]
    psi=np.zeros((n,n,n),complex)
    for h in range(n):
        psi[h,h,h]=1/np.sqrt(n)
    def pvm(y,alphabet,angle=angle):
        U=basis_matrix(n,angle)
        return {k:(U*(y==k))@U.conj().T for k in alphabet}
    A=[pvm(np.array(words)[:,i],signs) for i in range(m)]
    Q=[pvm(word_out[:,i],range(d)) for i in range(m)]
    Q.append(pvm(word_out[:,m],range(d),0.))
    good=0.
    for x in words:
        v=psi.copy()
        y=0
        for i,s in enumerate(x):
            v=on(v,A[i][s],0)
        for i in reversed(range(m)):
            y=functions[i,signs.index(x[i]),y]
        good+=norm2(on(v,Q[0][y],1))
    loss=0.
    for i in range(m):
        pass_i=0.
        for s,y in product(signs, range(d)):
            old=functions[i,signs.index(s),y]
            v=on(on(on(psi,A[i][s],0),Q[i][old],1+i%2),Q[i+1][y],2-i%2)
            pass_i+=norm2(v)
        loss+=max(0.,1-pass_i)
    assert 1-good<=4*loss+1e-10
    return 1-good,4*loss

def dim_test(a,b):
    state=rng.normal(size=(a,b))+1j*rng.normal(size=(a,b))
    state/=np.linalg.norm(state)
    out=11
    def measurement(d):
        z=rng.normal(size=(out,d))+1j*rng.normal(size=(out,d))
        return np.linalg.qr(z)[0]
    # Matching labels, rank-one effects on original dimensions.
    table=abs(measurement(a)@state@measurement(b).T)**2
    ok=np.trace(table)
    purity=np.sum(table.sum(axis=1)**2)
    assert ok**2<=purity*b+1e-12 and ok**3<=purity*a+1e-12


def main():
    for k in (3,4,7):
        for size in (0.,.0003,.01,.5):
            vals=[equal_test(k,4,size) for _ in range(3)]
            assert np.all(np.isfinite(vals))
        print(k,'sites, 12 complex schedules, coarse and fine probabilities checked')
    print('three-bit word, actual collision and inferred upper bound')
    for size in (0.,.0001,.001,.01,.1):
        a,b=parity_test(3,size,True)
        print(f'angle scale {size:.4f}   {a:.7f}   {b:.7f}')
        for _ in range(8):
            parity_test(3,size,False)
    print('45 complex three-lab examples, 360 mask comparisons passed')
    for a in range(1,11):
        for b in range(1,11):
            dim_test(a,b)
    print('100 rectangular joint measurements passed dimension estimates')
    # A site in |0> is measured in bases rotating alternately by +/- theta.
    # The other sites always report +. Local PVM update gives exact probability.
    for m in (4,100,10000):
        theta=1.e-5
        eps=np.sin(theta)**2
        failure=-np.expm1(np.log1p(-eps)+(m-1)*np.log1p(-np.sin(2*theta)**2))
        print(f'{m:5d} signs, mismatch / sum of single errors {failure/(m*eps):.6f}')
        assert 4-3/m-1e-4<failure/(m*eps)<4
    for theta in [0.,.001,.1]:
        for _ in range(12): finite_summary(3,3,theta)
    print('36 finite-state summary checks passed')
    print('All examples synthetic. No measured data.')

if __name__=='__main__':
    main()
