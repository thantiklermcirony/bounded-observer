"""Recover a free distribution from two first-contact experiments. No speed filters."""
import numpy as np
from meet import coin

def direct(a,b,L,D,xi,reverse):
    x = xi.reshape(2,2)
    if reverse:
        a,b,x = b,a,x.T
    C = np.kron(coin(a),coin(b))
    w = x.reshape(4,1,1)
    val = np.zeros(5)
    for t in range(1,D*L+1):
        mix = np.einsum('ij,jxy->ixy',C,w)
        w = np.zeros((4,t+1,t+1),complex)
        for h,(i,j) in enumerate(((1,1),(1,0),(0,1),(0,0))):
            w[h,i:i+t,j:j+t] = mix[h]
        if t<L:
            continue
        j = np.arange(t-L+1)
        m = L-t+2*j
        p = abs(w[1,j+L,j])**2
        w[1,j+L,j] = 0.
        u,v = (m+L)/t,(m-L)/t
        if reverse:
            u,v = v,u
        f = ((t+L)**2-m**2)/(4*L*t)
        assert f.min()>=1-1e-14 and f.max()<=(D+1)**2/(4*D)+1e-14
        val += np.array([np.sum(p),np.sum(p*f),p@(f*u),p@(f*v),p@(f*u*v)])
    assert abs(val[0]+np.sum(abs(w)**2)-1)<1e-11
    return val

def free(a,b,xi,D,n):
    # Free velocities and projectors, integrated along v for each u.
    # Bands and opposite momenta folded to the velocity measure.
    I = np.eye(2)
    A,B = coin(a),coin(b)
    coeff = [np.vdot(xi,M@xi).real for M in (np.kron(A,I),np.kron(I,B),np.kron(A,B))]
    def speeds(c):
        k = np.pi*(np.arange(n)+.5)/n
        return -c*np.cos(k)/np.sqrt(1-(c*np.sin(k))**2)
    u,v = speeds(a),speeds(b)
    i = np.searchsorted(v,u-2/D,'right')
    j = np.searchsorted(v,u+2/D,'left')
    def outside(w):
        s = np.r_[0,np.cumsum(w)]
        return (s[i]+s[-1]-s[j])/n
    def integral(r,t):
        return np.mean(u**r*((1+coeff[0]*u/a)*outside(v**t)+
                              (coeff[1]+coeff[2]*u/a)*outside(v**(t+1))/b))
    return np.array([integral(r,t) for r,t in ((0,0),(1,0),(0,1),(1,1))])

if __name__=="__main__":
    xi = np.array([2,1j,-1,1-1j])/np.sqrt(8)
    assert abs(np.linalg.det(xi.reshape(2,2))) > .1
    a,b,D = .6,.8,6
    target = free(a,b,xi,D,240000)
    assert np.max(abs(target-free(a,b,xi,D,120000)))<1e-6
    print("Coins .6 and .8, entangled state (2,i,-1,1-i)/sqrt(8), T=6L")
    print("Combined experiments, totals per one launch of each order")
    print(" L       raw        corrected mass      first u     first v      product    max error")
    for L in (4,8,16,32,48):
        y = sum(direct(a,b,L,D,xi,r) for r in (False,True))
        err = np.max(abs(y[1:]-target))
        print("%2i"%L,("%12.7f %16.7f %12.7f %12.7f %12.7f %12.7f"%(*y,err)))
    print("Free target      ",("%16.7f %12.7f %12.7f %12.7f"%tuple(target)))
    print("Weight upper bound %.7f"%((D+1)**2/(4*D)))
    assert err<.02
