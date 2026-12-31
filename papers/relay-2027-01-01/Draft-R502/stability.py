"""Joint phase stability on known references. Quadrature split at every gap."""
import numpy as np
from forecast import grid,planar

def verify(a,T,skip,warp):
    k = a*T
    error = score = wrapped = 0.
    integral = 0j
    for start,stop,delay in [(0.,.37,0.),(.37,1.,skip)]:
        u,w = grid(start,stop,64)
        s = start+(u[:,None]-start)*grid()[0]
        phase = lambda x: a*(delay+T*x+warp*x*x)
        z = np.exp(1j*phase(u))
        partial = integral + (u-start)*(np.exp(1j*phase(s))@grid()[1])
        r = z-1-1j*k*partial
        score += w@(abs(r)**2)
        error += w@(abs(z-np.exp(1j*k*u))**2)
        wrapped += w@(np.angle(np.exp(1j*(phase(u)-k*u)))**2)
        integral += w@z
    if skip==0:
        target = planar(a,k,lambda t:T*t+warp*t*t)[0]
        np.testing.assert_allclose(score,target,atol=1e-11,rtol=0)
    assert error <= (1+abs(k)/np.sqrt(2))**2*score+1e-10
    assert wrapped <= (np.pi/2)**2*error+1e-10
    return score

if __name__=="__main__":
    count = 0
    for a in [-3.,-1.,.5,1.,np.sqrt(2),2.7]:
        for T in [.2,1.,2.]:
            for warp in [0.,.3,.9]:
                for skip in [0.,.3,2.,10.]:
                    verify(a,T,skip,warp)
                    count += 1
    print(count,"phase and wrapped-clock estimates passed.")
    print("Whole cycles skipped after quantile 0.37. Rates 1 and sqrt(2).")
    print("  cycles   first score   second score")
    last = np.inf
    for m in [2,5,12,29,70,169]:
        a = verify(1.,1.,2*np.pi*m,0.)
        b = verify(np.sqrt(2),1.,2*np.pi*m,0.)
        assert a<1e-18 and 0<b<last
        print("%7d      %.6f     %.8f"%(m,a,b))
        last = b
