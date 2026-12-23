"""A matched pair of strictly pairwise five-qubit Hamiltonians and their two-pulse readouts."""
from motion import x,y,z,X,Y,Z,I,ev,width,trial,exact,pi,np,block,W
from math import sqrt

def device(active,n=1,angle=0):
    S=np.kron(Z,I)
    T=np.kron(np.cos(angle)*X+np.sin(angle)*Z,I) if active else np.kron(I,Z)
    D=np.diag((1+x+y*z)/4)
    return np.kron(D,np.eye(4))+n*(np.kron(np.diag(x+z),S)+np.kron(np.diag(x-z),T))/4

def channel(F,t):
    # Matrix of the complete data channel in the matrix-unit basis.
    V=ev(F,t).reshape(8,4,8,4)
    return np.einsum('ahbi,chdi->acbd',V,V.conj()).reshape(64,64)/4

def expected(t,n=1):
    d=(1+x+y*z)/4
    phase=np.exp(2j*pi*t*(d[:,None]-d[None,:]))
    c=phase*(np.cos(pi*n*t)**2+np.sin(pi*n*t)**2*(np.outer(x,x)+np.outer(z,z))/2)
    return np.diag(c.ravel())

def message(F,t):
    a,b=np.eye(8)[0:2]
    plus=np.kron(((a+b)/sqrt(2))[:,None],np.eye(4))
    minus=np.kron(((a-b)/sqrt(2))[:,None],np.eye(4))
    swap=np.kron(np.kron(np.eye(4),X),np.eye(4))
    V=ev(F,t)
    # One deterministic, unconditional gate between the two waits.
    for Vin in (plus,minus):
        assert np.max(abs(Vin.conj().T@Vin-np.eye(4)))<1e-12
    amp=minus.conj().T@V@swap@V@plus
    return np.linalg.eigvalsh(amp.conj().T@amp)

def checks():
    h=sqrt(2)/8
    k=.5-2*h
    Fs=[device(False),device(True)]
    for F in Fs:
        exact(F,2)
        assert abs(width(F)-2)<1e-11
    assert np.max(abs(np.sort(np.linalg.eigvalsh(Fs[0]))-np.sort(np.linalg.eigvalsh(Fs[1]))))<1e-12
    print("Spectrum for both",np.unique(np.round(np.linalg.eigvalsh(Fs[0]),5),return_counts=True)[1].tolist(),"at -.75, -.25, .25, .75, 1.25")
    for t in [*np.linspace(0,2,81),h,k,.5]:
        for a,F in enumerate(Fs):
            assert abs(channel(F,t)-expected(t)).max()<1e-11
            assert abs(message(F,t)-a*np.sin(pi*t)**4).max()<1e-11
            assert abs(trial(F,t=t)-message(F,t)).max()<1e-11
    print("84 test points per model. All 4096 matrix entries, both implementations of the repeated test.")
    print("t        commuting     shared     fresh helper between halves")
    for t in [0,h,k,.375,.5]:
        C=channel(Fs[0],t)
        a,b=np.eye(8)[0:2]
        plus=(a+b)/sqrt(2); minus=(a-b)/sqrt(2)
        swap=np.kron(np.eye(4),X)
        out=C@np.kron(swap,swap)@C@np.outer(plus,plus).ravel()
        r=np.real(minus@out.reshape(8,8)@minus)
        assert abs(r-(1-np.cos(pi*t)**4)/2)<1e-11
        print("%.5f %.9f  %.9f  %.9f"%(t,message(Fs[0],t).mean(),message(Fs[1],t).mean(),r))
    for angle in np.linspace(-pi/2,pi/2,41):
        F=device(True,angle=angle)
        assert abs(message(F,.5)-np.cos(angle)**2).max()<1e-12
    print("41 misalignment checks at half time.")
    # Matching both .5 and h with a positive mixture of odd frequencies.
    freq=np.arange(3,32,2)
    c=np.cos(2*pi*h)
    v=np.cos(2*pi*freq*h)
    i,j=np.argmin(v),np.argmax(v)
    a,b=freq[i],freq[j]
    w=(v[j]-c)/(v[j]-v[i])
    assert 0<w<1
    err=lambda t:np.max(abs(w*expected(t,a)+(1-w)*expected(t,b)-expected(t)))
    assert max(err(.5),err(h))<1e-12 and err(k)>.5
    print("Two-stop match. Frequencies %d and %d, first weight %.8f. Third error %.8f."%(a,b,w,err(k)))
    # A high-frequency model fakes an entire rational sampling grid, and passes
    # the three designated stops approximately, while differing between them.
    n=121
    for t in np.arange(13)/12:
        assert abs(expected(t)-expected(t,n)).max()<1e-11
    assert abs(expected(.5/n)-expected(.5/n,n)).max()>1.99
    N=np.arange(3,2000001,2)
    score=np.max(np.abs(np.cos(2*pi*N[:,None]*[h,k,.5])-np.cos(2*pi*np.array([h,k,.5]))),axis=1)
    best=N[score.argmin()]
    print("Rational grid alias n=121. Three-stop near-alias n=%d, largest entry error %.8f."%(best,score.min()))
    assert score.min()<.01
    assert abs(expected(.5/best)-expected(.5/best,best)).max()>1.99
if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions")
    checks()
