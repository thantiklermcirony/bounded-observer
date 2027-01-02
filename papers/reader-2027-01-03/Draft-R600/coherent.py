"""R600. Noncommuting pointer and register checks. NumPy only."""
import itertools as it
import numpy as np
from pathlib import Path
here=Path(__file__).resolve().parent

def filter_check():
    from fractions import Fraction as Q
    step=Q(1756406,100000*3200000)
    assert step*40000/Q('3.142')>Q(1,16)>step*10000
    for L in [4,8,16,64,128]:
        x=np.tile([1.,1.,-1.,-1.],L//4)
        k=np.fft.fftfreq(L)
        f=np.fft.fft(x)*np.sinc(k)*(abs(k)<.5)
        sharp=np.fft.ifft(f*np.exp(1j*np.pi*k)).real
        assert abs(sharp.max()-4/np.pi)<1e-12 and abs(sharp.min()+4/np.pi)<1e-12
        pair=1+np.exp(2j*np.pi*k)
        assert (abs(pair)<=np.pi*(1-2*abs(k))+1e-14).all()
        word=(np.arange(L)%5)-2
        tt=word+np.roll(word,-1)
        assert tt.sum()==2*word.sum() and np.max(abs(np.fft.fft(tt)-np.fft.fft(word)*pair))<1e-11
        for d in np.linspace(0,1,33):
            row=np.fft.ifft(np.sinc(k)*(1-2*abs(k))*np.exp(2j*np.pi*k*d))
            assert np.max(abs(row.imag))<1e-13 and row.real.min()>-1e-13
            assert abs(row.sum()-1)<1e-13
    print('Sharp cutoff trough %.8f. Positive normalized kernel on 165 shifted grids. Five cyclic pair tests.'%(1/16-float(step)*40000/np.pi))

def angular():
    q=[list(map(int,s.split()[1:])) for s in (here/'angles.txt').read_text().splitlines()[1:]]
    assert len(q)==6
    for l,h,a,b in q:assert -91252250000-4500000<l<h<-91252250000+4500000
    print('250 odd lines per gas. Sharp baseline center -91.25225, residual below 0.0045.')
    for l,h,a,b in q:assert 27707826000<a<b<27711602000
    print('Positive Fejer center 27.709714, residual below 0.001888.')
    p=500;M=6
    t=np.array([1,-1,-1,1,1,-1])/2
    delta=np.zeros(p);delta[:3]=[-4,9,-4]
    c=np.zeros(p);c[:3]=[6624,1224.5,6624]
    carrier=np.kron((-1.)**np.arange(M),c)
    bits=np.kron(t,delta)
    f=np.fft.fftfreq(M*p)*1000
    W=np.sinc(f/1000)*(1-abs(f)/500)
    for j in range(1,7):
        L=1+.01*j*f**2/1e5+np.cos(j*f/421)
        phi=lambda z:np.sum(abs(np.fft.fft(z))**2*W**2*L)/(M*p)
        idx=np.arange(1,p,2)*M//2
        v=np.cos(2*np.pi*f[idx]/1000)
        q=4/p*np.sum(W[idx]**2*L[idx]*(9-8*v)*(13248*v+1224.5))
        obs=(phi(carrier+bits)-phi(carrier-bits))/2
        assert np.isclose(obs,q*np.sum(t*(-1.)**np.arange(M)),rtol=2e-10,atol=1e-6)
    print('Direct real FFT normalization agrees on six synthetic response profiles.')

def harmonic(L):
    k=2*np.pi*np.fft.fftfreq(L)
    a,b,c=np.meshgrid(k,k,k,indexing='ij',sparse=True)
    D=2*(3-np.cos(a)-np.cos(b)-np.cos(c))
    D[0,0,0]=1
    G=.15+.35/D+.10*np.sin(a)*np.sin(b)*np.sin(c)
    assert G.min()>.04
    g=np.fft.ifftn(G)
    assert abs(g.imag).max()>.01
    m=g+np.roll(g,1,axis=2);h=m+np.roll(m,-1,axis=2)
    T=lambda z:np.real(np.sum(z**3))
    A=T(g);B=T(h);X=T(m)
    diff=64*A+B-16*X
    assert 0<diff<10
    if L<=8:
        phi=1+np.exp(1j*k)
        s=np.array(list(np.ndindex(G.shape)));p=s[:,None,:];q=s[None,:,:]
        r=(-p-q)%L
        at=lambda x:G[tuple(np.moveaxis(x,2,0))]
        mag=abs(phi[p[:,:,2]]*phi[q[:,:,2]]*phi[r[:,:,2]]-8)**2
        t=np.sum(at(p)*at(q)*at(r)*mag)/G.size**2
        assert abs(t-diff)<5e-12
    print(L,'%.8f %.8f %.8f'%(A,diff/36,abs(g.imag).max()))
def polar(A):
    a,s,b=np.linalg.svd(A,full_matrices=False)
    return a@b
def finite():
    # Small ring for the operator identities only. Positive Hermitian complex Gram matrix.
    N=8;ind=np.arange(N)
    words={k:np.array([np.isin(ind,S).astype(float)-.5 for S in it.combinations(range(N),k)]) for k in range(N+1)}
    D=len(words[4]);idx=(ind[:,None]-ind[None,:])%N
    def raise_to(k,r):
        z=words[k+r];t=words[k]
        P=np.zeros((D,D))
        for j in range(N):
            d=np.isin(ind,[(j+i)%N for i in range(r)]).astype(float)
            P[:len(z),:len(t)]+=np.all(z[:,None,:]-t[None,:,:]==d,axis=-1)/N
        return P
    S={k:polar(raise_to(k,1)) for k in range(2,7)}
    T={k:polar(raise_to(k,2)) for k in range(2,6)}
    U={k:polar(7*S[k]-S[k+1].T@T[k]) for k in range(2,6)}
    W={4:np.eye(D)}
    for k in (3,2):W[k]=W[k+1]@U[k]
    for k in (4,5):W[k+1]=W[k]@U[k].T
    for u in W.values():assert np.linalg.norm(u.T@u-np.eye(D))<1e-12
    w=np.concatenate([words[k] for k in W])
    V=np.column_stack([W[k][:,:len(words[k])] for k in W])
    amps=np.concatenate([np.full(len(words[k]),.2/len(words[k])**.5) for k in W])
    R=V.T@V
    ci=(-1.)**ind
    for j in range(6):
        A=np.zeros(N);A[0]=.25+j/40;A[1]=A[7]=.025
        G=A[idx].astype(complex)+1j*(.035+.004*j)*((idx==1).astype(int)-(idx==7).astype(int))
        B=.06*((idx==2).astype(int)+(idx==6).astype(int))
        assert np.linalg.eigvalsh(G).min()>.1
        f=np.sum(w*(w@B),axis=-1)+.004*(j-2)/3*(w@ci)
        J=w@G@w.T
        d=J.diagonal().real/2
        K=np.exp(J-d[:,None]-d[None,:]+1j*(f[None,:]-f[:,None]))
        assert np.max(abs(K-K.conj().T))<1e-14 and np.linalg.eigvalsh(K).min()>-1e-12
        score=(amps@(R*K)@amps).real
        eig,E=np.linalg.eigh(K)
        F=np.sqrt(eig.clip(0))[:,None]*E.conj().T
        assert abs(np.linalg.norm((V*amps)@F.T)**2-score)<1e-12
        assert .5<score<1
        for r in (1,2):
            for site in range(N):
                d0=np.roll((ind<r).astype(float),site)
                for t in w[np.all(w[:,d0>0]==.5,axis=1)]:
                    s=t-d0
                    q=.004*(j-2)/3
                    v=B@d0+G.imag@d0/2
                    z=t*2*(1-d0)
                    ft=lambda a:a@B@a+q*(a@ci)
                    assert abs((ft(s)-ft(t))+(t@G@s).imag+v@z+q*(ci@d0))<1e-12
                    assert abs((ft(t)-ft(s))+(s@G@t).imag-v@(2*s*(1-d0))-q*(ci@d0))<1e-12
        print(j,'%.8f'%score)
    print('Common polar decoder on 238 words. Direct Gram, Kraus and all translated forward/adjoint skew checks passed.')
def main():
    filter_check()
    angular()
    print('Side, rescaled cubic power for one flip and corrected pair, peak imaginary Gram entry')
    for L in (4,8,16,32,64,96):harmonic(L)
    print('Eight-bit algebra diagnostic, synthetic channel and reference fidelity')
    finite()
if __name__=='__main__':main()
