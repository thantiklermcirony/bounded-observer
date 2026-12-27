"""Two-component walk. Remove and archive all amplitudes at a receding cut."""
import numpy as np
from math import log,sqrt
def bound(L):return min(1.,4.*16.**(-L))

def trial(L,T,width=1,phased=False,record=True,speed=.4):
    K=2*width
    x=np.arange(-T-width,T+2)
    N=len(x)
    y=np.zeros((2,N,K),complex)
    start=np.where(x==0)[0][0]
    for j in range(K):
        y[j%2,start-j//2,j]=1.
    old=np.eye(K)
    M=np.zeros_like(old,dtype=complex)
    first=None
    rng=np.random.default_rng(8407+L+T+width)
    prev=None
    for t in range(1,T+1):
        # SU(2) coin then conditional translation. No wrap-around.
        if phased:
            a=speed*rng.random((N,1))*np.exp(2j*np.pi*rng.random((N,1)))
            b=np.sqrt(1-abs(a)**2)*np.exp(2j*np.pi*rng.random((N,1)))
        else:a,b=complex(speed),complex(sqrt(1-speed**2))
        u,v=y
        w=a*u+b*v
        z=-b.conjugate()*u+a.conjugate()*v
        assert not w[-1].any() and not z[0].any()
        y[0,1:]=w[:-1]
        y[0,0]=0.
        y[1,:-1]=z[1:]
        y[1,-1]=0.
        cut=x>=L+(t+1)//2
        hit=y[:,cut].reshape(-1,K)
        H=hit.conj().T@hit
        if first is None and np.trace(H).real>0:first=t
        if t==2*L and speed==.4 and not phased:
            assert abs(np.trace(H).real/speed**(4*L-2)-1)<1e-11
        if record:
            M+=H
            y[:,cut]=0.
        else:
            M=H
        if speed<=.4:
            # At t=1 the weighted cost is <=1 for any initial coin.
            d=np.exp2(4.*x-2*t)
            W=sum(k*(f.conj().T@(d[:,None]*f)) for f,k in zip(y,(.25,4.)))
            if record:W+=M*(16.**L/4)
            assert np.linalg.eigvalsh(old-W)[0]>-4e-11
            old=W
            assert np.linalg.eigvalsh(M)[-1]<=bound(L)*(1+1.e-10)
        if prev is not None and record:
            assert np.linalg.eigvalsh(M-prev)[0]>-1e-13
        prev=M.copy()
    R=y.reshape(-1,K)
    assert np.max(abs(R.conj().T@R+(M if record else 0)-np.eye(K)))<3.e-12
    if T>=2*L and not phased:assert first==2*L
    if T<2*L:assert first is None
    return np.linalg.eigvalsh(M)
if __name__=='__main__':
    print('One source site, two input directions. Horizon x >= L+ceil(t/2).')
    print('depth  first tick  first best    recorded worst   recorded best   end only best    lifetime bound')
    for L in (1,2,3,4,6,8,12,16,24,32):
        T=192
        values=trial(L,T)
        end=trial(L,T,record=False)
        print('%5d %8d   %.6e  %.6e     %.6e    %.6e     %.6e'%(
            L,2*L,.4**(4*L-2),values[0],values[-1],end[-1],bound(L)))
    for L in range(1,9):
        for w in (1,2,4):
            for phases in (False,True):
                trial(L,64,width=w,phased=phases)
        trial(L,2*L-1)
    print('48 further runs with 2, 4 or 8 input directions and 8 tests before first arrival passed.')
    V=trial(4,192,speed=.8)
    assert V[-1]>bound(4)
    print('Broken hypothesis, 0.8 coin at depth 4. Best probability %.6g exceeds %.6g.'%(V[-1],bound(4)))
    # Exact small instance. Use c=2/5 and scale left component by sqrt(21).
    # Start after coin 1 with unit right amplitude. Denominator 5**(t-1).
    for L in (2,4,8):
        state={(1,0):1}
        numer=0
        for t in range(2,97):
            tmp={}
            for (x,j),u in state.items():
                for key,k in [((x+1,0),2 if j==0 else 21),((x-1,1),-1 if j==0 else 2)]:
                    tmp[key]=tmp.get(key,0)+k*u
            numer*=25
            boundary=L+(t+1)//2
            state={key:u for key,u in tmp.items() if key[0]<boundary}
            numer+=sum((1 if j==0 else 21)*u*u for (x,j),u in tmp.items() if x>=boundary)
            denom=25**(t-1)
            assert numer+sum((1 if j==0 else 21)*u*u for (x,j),u in state.items())==denom
            assert numer*16**L<=4*denom
            if t==2*L: assert numer==4**(t-1)
        print('Integer recurrence, depth %d at t=96. First coin aimed right. Recorded %.9e.'%(L,numer/denom))