"""Single-flag replay. python -B flag.py PATH_TO_R341
No sampled noise. Direct two-arm calculation on the occupied subspace.
"""
from rewire import matrix_model,labels,q,h,whole,np,terms,S,d
from math import gcd

def near(u,v,tol=4e-11):
    assert np.max(np.abs(np.asarray(u)-v))<tol,np.max(np.abs(np.asarray(u)-v))

def observe(model,signal,ref,theta):
    rho,E,_=model
    theta=np.atleast_1d(theta)
    def response(G):
        i,k=np.nonzero(rho)
        D=np.exp(1j*np.outer(theta,G))
        W=E[k,i]*rho[i,k]
        def rate(branch):
            x=np.sum(branch[:,i]*branch[:,k].conj()*W,axis=1)
            near(x.imag,0)
            assert min(x.real)>-1e-12
            return x.real
        inv=D.conj()
        positive=rate(D)
        negative=rate(inv)
        def arm(z):
            p=rate((D+z*inv)/2)
            n=rate((D-z*inv)/2)
            near(p+n,(positive+negative)/2)
            return p-n
        f=arm(1)+1j*arm(1j)
        near(f,np.sum(D[:,i]*D[:,k]*W,axis=1))
        weights=rho.diagonal().real
        g=((np.abs(D+inv)**2-np.abs(D-inv)**2)+1j*
           (np.abs(D+1j*inv)**2-np.abs(D-1j*inv)**2))@weights/4
        near(g,(D**2)@weights)
        return positive,negative,g,f
    plus,minus,gD,fD=response(signal-ref)
    same,back,gT,fT=response(signal+ref)
    near(same,back)
    near(same,same[0])
    R=np.exp(2j*np.outer(theta,signal))
    near(plus,np.einsum('ij,jk,ik->i',R.conj(),E*rho.T,R))
    return np.array([plus,minus,gD,fD,gT,fT])

def wanted(model,signal,ref):
    rho,E,_=model
    k=max(signal)
    def at(a,b):
        i,=np.flatnonzero((signal==a)&(ref==b))
        v=rho[i,i].real
        return v,v*E[i,i].real
    o=at(0,0)[0]
    f=at(k,k)[0]
    a,u=at(k,0)
    b,v=at(0,k)
    return np.array([o,f,a,b,u,v])

def product(v):
    o,f,a,b,u,w=v
    return (o*f*u*w/(a*b)).real

def fft(samples,k):
    _,_,g,h,t,_=np.fft.fft(samples,axis=1)/samples.shape[1]
    return np.array([t[0],t[2*k%len(t)],g[k],g[-k],h[k],h[-k]])

def unknown(seq):
    # Numerical recurrence given signed readings, no stride or rank.
    radius=len(seq)//2
    H=np.lib.stride_tricks.sliding_window_view(seq,radius+1)
    n=np.sum(np.linalg.svd(H,compute_uv=False)>1e-8)
    B=np.lib.stride_tricks.sliding_window_view(seq,n+1)
    weights=np.linalg.lstsq(B[:,:n],-B[:,n],rcond=1e-12)[0]
    frequencies=np.roots(np.r_[1,weights[::-1]])
    mat=frequencies[None,:]**np.arange(-radius,radius+1)[:,None]
    values=np.linalg.lstsq(mat,seq,rcond=1e-12)[0]
    near(mat@values,seq,2e-7)
    def at(w):
        return sum(v for z,v in zip(frequencies,values) if abs(z-w)<1e-6)
    return at,[(z,w) for z,w in zip(frequencies,values)]

signal=np.repeat(q,h)
reference=np.tile(q,h)
L=121
N=60
grid=np.arange(L)*np.pi/L
assert .188<d<.189 and S<.167 and d-2*S+abs(complex(*terms[-1][1:]))*1e-9>0

def marker(table):
    k,=[i for i,u in enumerate(table) if i!=0 and u.real>.060 and u.imag<-.005]
    return k

def signed(x,negative=None):
    v=x.conj() if negative is None else negative
    return np.r_[v[:0:-1],x]

def infer(readings):
    plus,minus,gD,fD,gT,_=readings
    seq=signed(plus,minus)
    assert min(max(abs(seq[k:]-seq[:-k])) for k in range(1,L))>1e-5
    _,lines=unknown(seq)
    loc,=[z for z,w in lines if abs(z-1)>1e-6 and w.real>.06 and w.imag<-.005]
    g,h,t=[unknown(signed(x))[0] for x in (gD,fD,gT)]
    return np.array([t(1),t(loc**2),g(loc),g(1/loc),h(loc),h(1/loc)])

def test(model):
    results=wanted(model,signal,reference)
    samples=observe(model,signal,reference,grid)
    ctr=0
    for step in range(1,L):
        if gcd(step,L)!=1:continue
        perm=(np.arange(L)*step)%L
        table=samples[:,perm]
        loc=marker(np.fft.fft(table[0])/L)
        assert loc==N*step%L
        near(fft(table,loc),results)
        ctr+=1
    assert ctr==110
    for stride in (np.pi*31/121,.163,.0769211,.926):
        trial=observe(model,signal,reference,np.arange(L)*stride)
        near(infer(trial),results,5e-7)
    return results

def random_test():
    gen=np.random.default_rng(344)
    for n in range(1,4):
        u=np.array([i.bit_count() for i in range(2**n)])
        s,r=np.repeat(u,len(u)),np.tile(u,len(u))
        length=len(s)
        for _ in range(6):
            def gram():
                X=gen.normal(size=(length,length))+1j*gen.normal(size=(length,length))
                return X.conj().T@X
            state=gram()
            state/=np.trace(state)
            totals=s+r
            E=gram()*(totals[:,None]==totals[None,:])
            E/=max(np.linalg.eigvalsh(E))
            model=(state,E,0)
            raw=observe(model,s,r,np.arange(2*n+1)*np.pi/(2*n+1))
            near(fft(raw,n),wanted(model,s,r))
    print("18 dense cases with one to three spins per bank. Endpoint recovery passed.")

def main():
    for hybrid in (False,True):
        models=[matrix_model(side,hybrid) for side in (True,False)]
        for name,model in zip(("I","II"),models):
            values=test(model)
            tag="Hybrid" if hybrid else "Wiring"
            assert (product(values)>.004279 if name=="I" else product(values)<.001264)
            print(tag,name," ".join(f"{x:.8f}" for x in values),"P",f"{product(values):.8f}")
        if hybrid:
            def discrepancy(step):
                a,b=[observe(v,signal,reference,np.arange(L)*step) for v in models]
                return np.max(abs(a-b))
            near(discrepancy(np.pi/60),0)
            for eps in (1e-7,1e-10):
                delta=discrepancy(np.pi/60+eps)
                assert 0<delta<8*N*120*eps
            print("Resonance at pi/60. All flag records agree. Two nearby steps checked.")
    print("Each model. All 110 invertible strides modulo 121 and four unknown-angle replays.")
    random_test()

if __name__=='__main__':main()
