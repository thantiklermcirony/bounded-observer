"""A family with identical ground states and kick energies but different clocks."""
from math import pi,cos,sin,comb
import numpy as np

def g(t,h):
    # Normalised odd primitive of (1-t*t)^(h-1).
    a=[(-1)**i*comb(h-1,i)/(2*i+1) for i in range(h)]
    return sum(c*t**(2*i+1) for i,c in enumerate(a))/sum(a)

def free(L):
    p=2*pi*(np.arange(L)-L//2+.5)/L
    V=np.exp(1j*np.outer(np.arange(L),p))/np.sqrt(L)
    P=V[:,p<0]@V[:,p<0].conj().T
    return p,V,P

def check(L,rng):
    p,V,P=free(L)
    i=np.arange(L)
    a=(i[:,None]-i)%L
    assert abs(P[(a%2==0)&(a!=0)]).max()<1e-13
    base=(V*np.sin(p))@V.conj().T
    # Energies of random site-by-site phase pulses for the baseline.
    pulses=np.exp(2j*pi*rng.random((32,L)))
    def costs(H):
        return (np.einsum('ab,ba,ia,ib->i',H,P,pulses.conj(),pulses,optimize=True)-np.trace(H@P)).real
    ref=costs(base)
    assert min(ref)>0
    x=pi/L
    for h in range(1,4):
        for lam in (0,.5,1):
            e=np.sin(p)*(1+lam*g(np.cos(p),h))
            assert np.all((e<0)==(p<0)) and min(abs(e))>0
            H=(V*e)@V.conj().T
            assert abs(H[np.minimum(a,L-a)>2*h]).max()<2e-13
            assert abs((H-base)[a%2==1]).max()<2e-13
            assert np.max(abs(costs(H)-ref))<1e-11
            plus=[];minus=[]
            for sign,bucket in [(1,plus),(-1,minus)]:
                for t in range(L//2):
                    k=(t+sign)%L
                    if k>=L//2:bucket.append(e[k]-e[t])
            assert len(plus)==len(minus)==1
            r,s=plus[0],minus[0]
            t=lam*g(cos(x),h)
            assert max(abs(r-2*sin(x)*(1+t)),abs(s-2*sin(x)*(1-t)))<5e-15
            assert abs(r+s-4*sin(x))<1e-14
            assert abs(1-4/((r+s)*(1/r+1/s))-t*t)<2e-13
            if L==64:
                print(f'{h:2} {lam:.1f}  {r/(2*x):.8f}  {s/(2*x):.10f}  {2*x*(1/r+1/s):.6g}  {t*t:.9f}')
    return 32*9

def tail(x,h):
    # 1-g(cos x) via a positive small interval. Avoid subtracting two close numbers.
    z=2*sin(x/2)**2
    I=sum((-1)**i*comb(h-1,i)/(2*i+1) for i in range(h))
    return sum((-1)**i*comb(h-1,i)*2**(h-1-i)*z**(h+i)/(h+i) for i in range(h))/I

if __name__=='__main__':
    print(' h lam     v+            v-            X        spread')
    rng=np.random.default_rng(251)
    n=sum(check(L,rng) for L in [16,24,32,64])
    print(n,'arbitrary charge twist comparisons passed.')
    for h in [1,2,3,4]:
        slow=lambda L:2*sin(pi/L)*tail(pi/L,h)
        ratio=slow(1024)/slow(2048)
        assert abs(ratio/2**(2*h+1)-1)<1e-4
        print(f'h={h}, gap ratio on doubling {ratio:.5f}, limit {2**(2*h+1)}')
    # Pure state at half flux. Degenerate ground partner carries the missing line.
    for L in (12,64,512):
        E=lambda j:-2*cos(2*pi*(j-.5)/L)
        assert E(0)==E(1) and E(-1)>E(0)
        assert abs(E(-1)-E(0)-4*sin(2*pi/L)*sin(pi/L))<1e-14
    print('Zero-line check. Positive-frequency imbalance -1, elastic imbalance +1.')
