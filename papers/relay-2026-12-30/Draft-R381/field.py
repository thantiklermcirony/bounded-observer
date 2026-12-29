"""A finite amplitude response on a three-period network. NumPy, no data."""
import numpy as np

q=(1.0,1.5,.8)
axes=range(3)

def plus(a,d):
    return np.roll(a,-1,axis=d)

def minus(a,d):
    return np.roll(a,1,axis=d)

def experiment(L,mu,a,b,m=.6,sep=None):
    shape=(L,)*3
    grid=np.ogrid[:L,:L,:L]
    freq=[x*(2*np.pi/L) for x in grid]
    lam=sum(4*q[d]*np.sin(freq[d]/2)**2 for d in axes)
    inv=lam.copy()
    inv[0,0,0]=1
    inv=1/inv
    inv[0,0,0]=0
    shift=lam+mu
    shift[0,0,0]=1
    phi=m/shift
    phi[0,0,0]=0
    strength=m
    if sep is not None:
        phi=phi*(1-np.exp(-1j*freq[0]*sep))
        strength=m*(1-np.exp(-2j*np.pi*sep/L))
    psi=np.fft.ifftn(phi).real
    target=np.full(shape,-m/L**3)
    target[0,0,0]+=m
    if sep is not None:
        target.fill(0)
        target[0,0,0]=m
        target[sep,0,0]=-m
    residual=mu*psi+sum(q[d]*(2*psi-plus(psi,d)-minus(psi,d)) for d in axes)
    assert np.max(abs(residual-target))<1.e-12
    vol=np.exp(a*psi)
    dq=[q[d]*np.expm1(b*(psi+plus(psi,d))/2) for d in axes]
    assert max(abs(dq[d]).max()/q[d] for d in axes)<.5
    # Solve harmonic coordinates for a probe k via scalar phase correction.
    res=[]
    for mode in [(1,0,0),(1,1,0)]:
        k=2*np.pi*np.array(mode)/L
        pitch=sum(q[d]*k[d]**2 for d in axes)
        phase=sum(k[d]*grid[d] for d in axes)
        u=np.zeros(shape)
        for _ in range(60):
            source=np.zeros(shape)
            for d in axes:
                flux=dq[d]*(k[d]+plus(u,d)-u)
                source+=flux-minus(flux,d)
            new=np.fft.ifftn(np.fft.fftn(source)*inv).real
            change=np.max(abs(new-u))
            u=new
            if change<1e-14:
                break
        assert change<1.e-14
        bal=np.zeros(shape)
        for d in axes:
            flux=(q[d]+dq[d])*(k[d]+plus(u,d)-u)
            bal+=flux-minus(flux,d)
        assert np.max(abs(bal))<2.e-12
        value=(np.exp(-1j*phase)*np.expm1(a*psi-1j*u)).sum()
        if sep is None: assert abs(value.imag)<1.e-9
        # Independent linear response via real-space difference and FFT.
        rhs=np.zeros(shape)
        for d in axes:
            rhs+=q[d]*k[d]*b*(plus(psi,d)-minus(psi,d))/2
        lin_u=np.fft.ifftn(np.fft.fftn(rhs)*inv).real
        lin=(np.exp(-1j*phase)*(a*psi-1j*lin_u)).sum()
        sine=sum(q[d]*k[d]*np.sin(k[d]) for d in axes)
        predicted=strength*(a+b*sine/lam[mode])/(lam[mode]+mu)
        assert abs(lin-predicted)<1e-8
        show=lambda z: z.real if sep is None else abs(z)
        res.append((show(pitch*value/8),show(pitch*lin/8),
                    show((a+b)*strength*pitch/(8*(pitch+mu)))))
    return res

if __name__=='__main__':
    assert __debug__
    print("Source 0.6. Full nonlinear response / exact derivative / long-wave formula")
    print("size  setting       (100)                             (110)")
    for scale in ['open','gap','crossover','cancel']:
        errors=[]
        for L in (8,16,32,64):
            mu={'open':0.,'gap':.5,'crossover':20/L**2,'cancel':0.}[scale]
            a,b=(2,-2) if scale=='cancel' else (6,2)
            res=experiment(L,mu,a,b)
            errors.append(max(abs(x-z) for x,y,z in res))
            print("%2d    %-10s   "%(L,scale)+"  ".join("% .6f % .6f % .6f"%v for v in res))
        assert errors[-1]<errors[0] and errors[-1]<.02,errors
    print("Opposite sources. Magnitude on (100). Local pair / half-period pair")
    for L in (8,16,32,64):
        near=experiment(L,0.,6.,2.,sep=1)[0]
        far=experiment(L,0.,6.,2.,sep=L//2)[0]
        print("%2d    "%L+"% .6f % .6f % .6f    % .6f % .6f % .6f"%(*near,*far))
    assert near[0]<.08 and abs(far[0]-1.2)<.03
    print("Scalar and coordinate residuals, exact linear response and finite comparisons passed.")
    print("An assumed field on a periodic model. No experimental readings.")
