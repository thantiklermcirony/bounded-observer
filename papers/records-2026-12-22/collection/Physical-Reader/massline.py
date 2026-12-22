"""Three inequivalent incoming probe masses, common records, separate free evolution test."""
import numpy as np
from scipy.fft import dst
from numpy.polynomial.legendre import leggauss
from receiver import B,evaluate,ball,pi
v=B*.5**2/(16*pi)
L=2*1.23*.83
den=v-L*.275
assert .73/den<.275 and .73*L/den**2<.2 and .275/(.5*np.sqrt(2))<.39
print("Uniform v0, map norm, contraction, energy margin %.6f %.6f %.6f %.6f"%
      (v,.73/den,.73*L/den**2,.275/(.5*np.sqrt(2))))
def free_test(env,N,steps):
    dt,t,wm,S,L=map(env.get,('dt','t','wm','source','L'))
    # Outgoing r*chi in a sine series (same standing-wave test input, two species).
    alpha=dt*np.sum(S*np.exp(-1j*t[:,None]*wm),axis=1)/wm
    # Independently integrate the analytic radial Laplacian, without using mass.
    dr=1/N
    r=dr*np.arange(1,N//4)
    x=(r*4)**2
    h=ball(r)
    h=h/(4*pi*dr*(h@r**2))
    lap=16*h*(-6/(1-x)**2-8*x/(1-x)**3+4*x/(1-x)**4)
    def packet(y):
        return dst(np.pad(y*r,(0,N*L-1-r.size)),type=1)[:wm.size]*dr
    # DST on the source grid is unnormalised. The output series uses 1/(L*n).
    def y(z):return -B*4*pi*packet(z)/(2*L*env['n'])
    u,w=leggauss(steps)
    d=.2
    phi=(1-u*u)**4
    ddphi=(-8*(1-u*u)**3+48*u*u*(1-u*u)**2)/d**2
    waves=np.imag(np.exp(1j*(3+d*u[:,None])*wm)*alpha[:,None,:])
    vals=waves@y(h)
    space=waves@y(lap)
    denom=(vals@(w*phi))/(w@phi)
    numer=(space@(w*phi)-vals@(w*ddphi))/(w@phi)
    assert np.all(abs(denom)>.1)
    return denom,numer/denom
def row(m):
    env=evaluate(108,216,True,True,mass=m)
    _,coarse=free_test(env,480,60)
    den,ms=free_test(env,720,72)
    den2,ms2=free_test(env,1440,108)
    print("m=%.8f  mean outputs %.9f %.9f  time averages %.9f %.9f"%(m,*env['out'],*den2))
    print("   recovered squared mass %.10f %.10f   max change %.3e"%(ms2[0],ms2[1],max(abs(ms2-ms))))
    print("   480-step change vs final %.3e"%max(abs(ms2-coarse)))
    assert max(abs(ms2-m*m))<2.e-7 and max(abs(ms-ms2))<2.e-6
    return np.r_[env['out'],env['c']]
rows=np.stack([row(mu) for mu in [.5,7/12,2/3]])
assert np.max(np.ptp(rows,axis=0))<1.e-7
print("Two means and calibrated variance agree to 1e-7 on this grid.")
