"""Geometric and exchange checks on a sphere. No input data."""
import numpy as np
from scipy.linalg import expm
pi = np.pi
I = np.eye(2)
X,Y,Z = np.array([[0,1],[1,0]]), np.array([[0,-1j],[1j,0]]), np.diag([1,-1])
K = np.kron

def frame(th,ph):
    c,s = np.cos(th/2),np.sin(th/2)
    a = np.exp(1j*ph)
    north = np.array([c,a*s]),np.array([-s/a,c])
    south = north[0]/a,north[1]*a
    n = np.array([np.sin(th)*a.real,np.sin(th)*a.imag,np.cos(th)])
    N = n[0]*X+n[1]*Y+n[2]*Z
    H = K(N,I)-K(I,N)
    P = (np.eye(4)+K(N,N))/2
    return north,south,n,H,P

def amplitude(pair,V):
    a,b=pair
    return np.vdot(K(b,b),V@K(a,a))

def winding(loop):
    assert min(abs(loop)) > .99
    x = np.angle(np.roll(loop,-1)/loop)
    assert max(abs(x)) < .1
    return sum(x)/(2*pi)

loops = []
for ph in np.linspace(0,2*pi,512,endpoint=False):
    a,b,n,H,P=frame(pi/2,ph)
    V=P@K(Z,Z)@P
    f,g=amplitude(a,V),amplitude(b,V)
    assert abs(g-np.exp(-4j*ph)*f)<1e-12
    loops.append((f,g))
w = [winding(loop) for loop in np.array(loops).T]
assert np.allclose(w,[2,-2])
print("Equator, 512 samples. Northern and southern windings %+.0f, %+.0f."%tuple(w))
t=.67
low=1.
num=0
for th in np.linspace(0,pi,21):
    for ph in np.linspace(0,2*pi,40,endpoint=False):
        a,b,n,H,P=frame(th,ph)
        assert np.linalg.norm(H@P)<1e-12
        prob=[]
        for j,M in enumerate([X,Y,Z]):
            V=P@K(M,M)@P
            assert np.linalg.norm(H@V-V@H)<1e-12
            assert abs(abs(amplitude(a,V))-(1-n[j]**2))<1e-12
            val=abs(amplitude(a,expm(-1j*t*V)))
            assert abs(val-np.sin(t*(1-n[j]**2)))<1e-12
            prob.append(val**2)
        V=P@K(Z,X)@P
        assert abs(abs(amplitude(a,V))**2-(1-n[2]**2)*(1-n[0]**2))<1e-12
        low=min(low,np.mean(prob))
        num+=1
bound=4*np.sin(t)**2/9
assert low>=bound-1e-12
print("Grid including repeated poles. %d settings, %d unitary transitions."%(num,num*3))
print("Equal incoherent mixture. Smallest sampled probability %.7f, guaranteed %.7f."%(low,bound))
print("All projected contacts commute with the sum. Matrix tolerances 1e-12.")
