"""Illustrative two-mode instrument reconstruction and hidden spectral directions."""
import numpy as np
from math import pi,sqrt
def rows(n):
    dp=32/n
    dr=2*pi/32
    p=(np.arange(n)-n//2)*dp
    r=(np.arange(n)-n//2)*dr
    basis=np.array([np.where(abs(p-a)<d,np.cos(pi*(p-a)/(2*d))/sqrt(d),0.)
                   for a,d in [(.45,.35),(1.25,.4)]])
    assert np.max(abs(basis@basis.T*dp-np.eye(2)))<1e-7
    g=-1j*basis/(p-1j)
    def amplitudes(x):
        z=g*np.exp(-1j*np.hypot(p,2)*x)
        return np.fft.fftshift(np.fft.ifft(np.fft.ifftshift(z,axes=1),axis=1),axes=1)*n*dp/sqrt(2*pi)
    def measure(x,R):
        f=amplitudes(x)*(.5+.5*np.tanh(r-R))
        E=f.conj()@f.T*dr
        assert np.linalg.eigvalsh(E).min()>-1e-11 and np.linalg.eigvalsh(E).max()<1+1e-11
        return [E.trace().real/2,E[0,1].real,-E[0,1].imag,(E[0,0]-E[1,1]).real/2]
    return np.array([measure(x,.5*np.exp(.10*x)-.5) for x in (-5,0,4,8,12,16)])
def test():
    a=rows(2**14)
    b=rows(2**15)
    c=rows(2**16)
    assert abs(a-c).max()<3e-7 and abs(b-c).max()<1e-7
    t=c[[0,1,4]]
    print('Sweep calibration for x=-5,0,12. Offset and three Bloch coefficients.')
    for row in t:print(' '.join('% .7f'%v for v in row))
    print('Three singular values:',' '.join('%.7f'%v for v in np.linalg.svd(t[:,1:],compute_uv=False)))
    assert np.linalg.svd(t[:,1:],compute_uv=False)[-1]>.049
    rng=np.random.default_rng(120)
    for _ in range(360):
        z=rng.normal(size=3)
        z*=rng.random()/np.linalg.norm(z)
        w=t[:,0]+t[:,1:]@z
        assert min(w)>0 and max(w)<1
        noise=rng.uniform(-.001,.001,3)
        assert np.linalg.norm(np.linalg.solve(t[:,1:],w+noise-t[:,0])-z)<.036
    print('360 two-mode tests with errors bounded by .001 passed.')

def alternative(N,d=.33):
    # The test controls satisfy R=d*x. Build the null kernel in the (s,xi) chart.
    a=(np.arange(N)+.5)/N
    z=np.concatenate([.2+.8*a,1.25+.8*a])
    p,q=z[N:,None],z[None,:N]
    v=lambda t:t/np.sqrt(4+t*t)
    m=lambda t:-1j/(t-1j)
    J=v(p)-v(q)
    h=lambda t:(1-t*t)**10
    dh=lambda t:-20*t*(1-t*t)**9/.4
    u,w=(p-1.65)/.4,(q-.6)/.4
    diff=((d-v(q))*dh(u)*h(w)+(d-v(p))*h(u)*dh(w))/J
    s=p-q
    y=s/2
    K=(1+1j*y)*np.pi*y/np.sinh(np.pi*y)
    half=2*np.pi*s*J*diff/(K*m(p)*m(q).conj())
    delta=np.zeros([2*N,2*N],complex)
    delta[N:,:N]=half
    delta[:N,N:]=half.conj().T
    eig,U=np.linalg.eigh(delta)
    def state(t):
        weight=np.maximum(0,t*eig)
        return (U*weight)@U.conj().T/sum(weight)
    A,B=state(1),state(-1)
    assert abs(np.trace(A)-1)+abs(np.trace(B)-1)+np.linalg.norm(A@B)<1e-12
    D=(A-B)[N:,:N]*m(p)*m(q).conj()*K/(-2j*np.pi*s)*(.8/N)
    def difference(x,R):
        E=np.exp(1j*(s*R-(np.hypot(p,2)-np.hypot(q,2))*x))
        return 2*(D*E).sum().real
    small=max(abs(difference(x,x*d)) for x in np.linspace(-20,20,41))
    other=abs(difference(0,3))
    print('Nodes per lobe %3d, line residual below 2e-11, off-line difference %.8f'%(N,other))
    assert small<2e-11 and .00974<other<.00977
    return small,other
if __name__=='__main__':
    test()
    for n in (32,64,128):alternative(n)
