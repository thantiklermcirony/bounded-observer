"""Numerical checks of four binary effects. No laboratory data."""
import numpy as np
rng=np.random.default_rng(205)
def four(u,z,L):
    probs=[np.linalg.norm(u+c*z)**2/L**2 for c in (1,-1,-1j,1j)]
    assert min(probs)>=0 and max(probs)<=1+1e-11
    p,q,a,b=probs
    val=L**2*(p-q+1j*(a-b))/4
    assert abs(val-np.vdot(u,z))<1e-11
    return probs,val

def unit():
    x=rng.normal(size=9)+1j*rng.normal(size=9)
    return x/np.linalg.norm(x)

for k in range(4096):
    a,b=10.**rng.uniform(-4,0,size=2)
    L=4*10**rng.uniform(0,3)
    x,y=unit(),unit()
    u,z=x+a*unit(),y+b*unit()
    p,c=four(u,z,L)
    assert abs(c-np.vdot(x,y))<=a+b+a*b+1e-11
    assert abs(np.linalg.norm(x-y)-np.linalg.norm(u-z))<=a+b+1e-11
    assert max(p)<=16/L**2+1e-11
    e=0.002/L**2
    d=rng.uniform(-e,e,size=4)
    assert abs(L**2/4*(d[0]-d[1]+1j*(d[2]-d[3])))<=L**2*e/np.sqrt(2)
print('4096 paired random vectors, phases, endpoint and probability errors checked.')
# Smooth probability weights in opposite rapidity intervals.
def compute(n):
    r=(np.arange(n)+.5)*2/n-1
    w=np.exp(-1/(1-r*r))
    w/=np.linalg.norm(w)
    u=np.outer(w,w)
    t=.3+.1*r
    s=np.sinh(t[:,None]+t[None,:])
    v=u*(s-1j)/(s+1j)
    assert np.max(abs(abs(v)**2-abs(u)**2))<1e-11
    # Normalized ideal amplitudes, not finite-time field operations.
    pc,c=four(u,v,2)
    assert abs(np.linalg.norm(u-v)-1.68683593)<1e-8
    return np.array(pc),c
p,c=compute(256)
q,d=compute(512)
assert max(abs(p-q))<1e-12 and abs(c-d)<1e-12
print('Normalized asymptotic example, L=2, order +1,-1,-i,+i')
print('Free        1.00000000 0.00000000 0.50000000 0.50000000')
print('Interacting',' '.join('%.8f'%u for u in q))
print('Interacting overlap %.9f %+.9fi'%(d.real,d.imag))
