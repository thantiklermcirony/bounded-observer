"""R222. Check the third-order cancellation by direct finite energy differences."""
import mpmath as mp
import numpy as np
from motion import odd_remainder,triad

def test_signed():
    mp.mp.dps=80
    g=1/(2-mp.root(2,3))
    weights=(g,g,1-2*g)
    assert abs(sum(w**3 for w in weights))<mp.mpf('1e-76')
    assert abs(sum(weights)-1)<mp.mpf('1e-76')
    E=lambda t:mp.sqrt(1+t*t)+mp.sqrt(4+t*t)
    def step(a):
        recoil=sum(E(1-w*a/2)-E(1+w*a/2) for w in weights)
        return abs(recoil+a*mp.diff(E,1))
    for p in (2,4,8):
        a=mp.mpf(10)**(-p)
        ratio=step(a)/step(a/2)
        print('step 1e-%d  error %.4g   halving ratio %.6f'%(p,float(step(a)),float(ratio)))
        assert abs(ratio-32)<.02

def test_visibility():
    g=1/(2-2**(1/3))
    # Centre at (1,0,0). Relativistic and failing models from Motion.
    for extra in (0,1):
        a11=2**(-1.5)+extra*4*5**(-1.5)
        a22=2**(-.5)
        k=triad(np.eye(3)[0]/np.sqrt(a11),np.eye(3)[1]/np.sqrt(a22))
        u=1+(np.arange(32768)+.5)/32768
        for delta in (.01,.0001,.000001):
            h=delta*u[:,None,None]*k
            def diff(r):
                return (odd_remainder(r,1)+extra*odd_remainder(r[...,:1],2))
            # For y=-x, a=-2h. Each recoil shifts from -gamma*h to +gamma*h.
            base=diff(h)
            one=base-diff(h)
            signed=base-2*diff(g*h)-diff((1-2*g)*h)
            half=base-2*diff(h/2)
            positive=base-3*diff(h/3)
            def mean(q):
                return np.exp(1j*delta**(-3.5)*q.sum(axis=1)).mean()
            original,swap,corrected,halves,thirds=map(mean,(base,one,signed,half,positive))
            assert abs(swap-1)<1e-13
            if delta<=1.01e-4: assert abs(corrected-original)<1e-4
            if delta<1e-5: assert (abs(corrected)>.999 if not extra else abs(corrected)<.01)
            print('extra %d  delta %g   original %.7f   swap %.7f   halves %.7f   thirds %.7f   signed %.7f'%
                  (extra,delta,abs(original),abs(swap),abs(halves),abs(thirds),abs(corrected)))

if __name__=='__main__':
    test_signed()
    test_visibility()
