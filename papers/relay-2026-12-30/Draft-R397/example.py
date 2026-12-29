"""Synthetic autonomous clock, with independent X sectors of the two records."""
import os
for var in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[var] = "1"

from math import pi, sqrt, cos, sin, sinh, ceil
import numpy as np
from scipy.fft import fft, ifft, fftfreq
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import jv, ndtr

tau = pi/(2*sqrt(2))
L = 8*tau
stop = 6*tau
window = tau    # full width
clock_width = .16*tau
X = np.array([[0.,1.],[1.,0.]])
Z = np.diag([1.,-1.])
I = np.eye(2)
Qa,Qb = np.kron(Z,I),np.kron(I,Z)
H0 = np.kron(X,I)+np.kron(Z,X)
H1 = np.kron(X+Z,I)+np.kron(I,X+Z)


def normal(x):
    return np.exp(-x*x/2)/sqrt(2*pi)


def sine_area(a):
    return 2*quad(lambda u: sin(pi*(ndtr(u)+a*u*normal(u))),0.,12.,epsabs=1.e-13)[0]


alpha = brentq(sine_area,.75,1.,xtol=1.e-14)


class Device:
    def __init__(self,n,width,shape):
        self.n = n
        self.x = np.arange(n)*(L/n)
        self.p = 2*pi*fftfreq(n,d=L/n)
        distance = lambda centre: (self.x-centre+L/2)%L-L/2
        clock = np.exp(-.25*(distance(0.)/clock_width)**2)
        clock /= np.linalg.norm(clock)
        # Last but one index is a purification of the tracial source.
        self.start = np.eye(4)[:,:,None]*clock[None,None,:]/2
        sigma = width*tau

        def pulse(centre):
            u = distance(centre*tau)/sigma
            return pi*normal(u)*(1+shape*(1-u*u))/sigma

        first,last = pulse(2),pulse(4)
        self.a,self.b = first+last,pulse(3)
        # Ordered record sectors (parity,middle)=(1,0),(0,1),(1,1).
        # 1 means X=-1. The (0,0) sector evolves freely.
        za = .5*(1.-Qa.diagonal())[:,None]*self.a
        zb = .5*(1.-Qb.diagonal())[:,None]*self.b
        self.port = np.stack([za,zb,za+zb])[:,:,None,:]
        self.peak = np.max(abs(self.port))
        self.radius = np.max(abs(self.p))+2*sqrt(2)+self.peak
        # Laurent generating function on the circle of radius exp(1/2).
        z = self.radius*stop
        self.K = ceil(2*(z*sinh(.5)+44))
        k = np.arange(self.K+1)
        self.coeff = 2*((-1j)**(k%4))*jv(k,z)
        self.coeff[0] *= .5

    def evolve(self,H):
        def step(x):
            drift = ifft(fft(x)*self.p)
            return (drift + (H @ x.reshape(3,4,-1)).reshape(x.shape)
                    + self.port*x)/self.radius

        # Forward Chebyshev recurrence, no time discretization.
        prev = np.broadcast_to(self.start,(3,4,4,self.n)).astype(complex)
        cur = step(prev)
        out = self.coeff[0]*prev+self.coeff[1]*cur
        for coeff in self.coeff[2:]:
            prev,cur = cur,2*step(cur)-prev
            out += coeff*cur
        energies,vecs = np.linalg.eigh(H)
        U = (vecs*np.exp(-1j*stop*energies)) @ vecs.conj().T
        free = ifft(fft(self.start)*np.exp(-1j*stop*self.p))
        free = (U @ free.reshape(4,-1)).reshape(4,4,self.n)
        states = np.concatenate([free[None],out])
        assert np.max(abs(np.sum(abs(states)**2,axis=(1,2,3))-1.))<2.e-10
        return states

    def window_bound(self,states):
        # Nonnegative trigonometric majorant over the entire read window.
        # The tracial norm bound here doubles for an arbitrary source.
        n = self.n
        degree = min(104,n-1)
        ell = np.arange(2*n)
        weight = (np.cos(pi*ell/(2*n))/cos(pi*window/(2*L)))**(2*degree)
        assert degree+n-1<2*n
        half = ifft(fft(states)*np.exp(-1j*self.p*L/(2*n)))
        mass = np.stack([np.sum(abs(x)**2,axis=(1,2)) for x in (states,half)])
        envelope2 = np.max(abs(self.port)**2,axis=(1,2))
        bounds = [0.]
        for i in range(3):
            sample = np.array([envelope2[i] @ np.roll(mass[l%2,i+1],l//2) for l in ell])
            bounds.append(window/2*L/(2*n)*np.dot(weight,sample))
        return np.sqrt(.5*(np.array(bounds[::2])+np.array(bounds[1::2])))

    def read(self,H):
        states = self.evolve(H)
        # Compare coherent X branches. A classical mixture would lose the XOR.
        score = np.sum(abs(states[::2]-states[1::2])**2,axis=(1,2,3))/4
        # Recombine both memories into their Z bases in recording mode.
        record = np.zeros((2,2))
        for x in range(2):
            for z in range(2):
                v = (states[0]+(-1)**x*states[1]+(-1)**z*states[2]+(-1)**(x+z)*states[3])/4
                record[x,z] = np.sum(abs(v)**2)
        assert abs(record.sum()-1.) < 2.e-10
        assert abs(record[1].sum()-score.mean()) < 2.e-10
        bound = self.window_bound(states)
        # Columns are images of source basis inputs. Their 1/2 preparation
        # weight cancels the 1/2 from preparing and reading the parity bit.
        effects = []
        for sign in [1,-1]:
            columns = (states[2]+sign*states[3]).transpose(0,2,1).reshape(-1,4)
            effects.append(columns.conj().T @ columns)
        assert np.max(abs(effects[0]+effects[1]-np.eye(4))) < 2.e-10
        assert abs(effects[1].trace().real/4-score[1])<2.e-10
        return score,bound,record,effects


def dense_check():
    # Independent direct propagation on clock x source x parity x middle.
    n = 17
    dev = Device(n,.24,alpha)
    P = ifft(dev.p[:,None]*fft(np.eye(n),axis=0),axis=0)
    minus = (I-X)/2
    record_a = np.kron((np.eye(4)-Qa)/2,np.kron(minus,I))
    record_b = np.kron((np.eye(4)-Qb)/2,np.kron(I,minus))
    for H in [H0,H1]:
        total = (np.kron(P,np.eye(16))+np.kron(np.eye(n),np.kron(H,np.eye(4)))
                 +np.kron(np.diag(dev.a),record_a)+np.kron(np.diag(dev.b),record_b))
        energies,V = np.linalg.eigh(total)
        score,b,record,effects = dev.read(H)
        for setting,middle in enumerate([np.array([1.,1.])/sqrt(2),
                                         np.array([1.,-1.])/sqrt(2),np.array([1.,0.])]):
            start = np.zeros((n,4,2,2,4),complex)
            start[:,:,0,:,:] = dev.start.transpose(2,0,1)[:,:,None,:]*middle[None,None,:,None]
            coeff = V.conj().T @ start.reshape(-1,4)
            evolved = V @ (np.exp(-1j*stop*energies[:,None])*coeff)
            hist = np.sum(abs(evolved.reshape(start.shape))**2,axis=(0,1,4))
            if setting==2:
                assert np.max(abs(hist-record)) < 2.e-10
            else:
                assert abs(hist[1].sum()-score[setting]) < 2.e-10
            if setting==1:
                col = 2*evolved.reshape(start.shape)[:,:,1,:,:].reshape(-1,4)
                assert np.max(abs(col.conj().T @ col-effects[1]))<2.e-10
    print("Direct dimension 272: both sources and three middle preparations agree within 2e-10.")


def run(n,width,a,detail=False):
    clock = Device(n,width,a)
    record_bounds = []
    worst,tracial = [],[]
    cases = [("link",H0),("++",H1)]
    if detail:
        for s,t in [(-1,1),(1,-1),(-1,-1)]:
            cases.append((("+" if s>0 else "-")+("+" if t>0 else "-"),
                          np.kron(X+s*Z,I)+np.kron(I,X+t*Z)))
    for case,H in cases:
        score,b,record,effects = clock.read(H)
        print(f"{case:4} {n:3d} {width:.3f} {a:.4f} {score[0]:.8f} {score[1]:.8f} "
              f"{score.mean():.8f} {b[0]:.2e} {b[1]:.2e}")
        if detail:
            print("  P00 P01 P10 P11", " ".join(f"{x:.8f}" for x in record.ravel()))
            wrong = effects[0 if case=="link" else 1]
            hi = np.linalg.eigvalsh(wrong)[-1]
            worst.append((sqrt(hi)+2*b[1])**2)
            tracial.append((sqrt(wrong.trace().real/4)+b[1])**2)
            print(f"  phase error, worst input: centre {hi:.9f} window {worst[-1]:.9f}")
            record_bounds.append((score.mean()-b.mean(),score.mean()+b.mean()))
    if detail:
        contrast = record_bounds[0][0]-max(up for _,up in record_bounds[1:])
        print(f"  radius {clock.radius:.5f} coupling {clock.peak:.5f} degree {clock.K}")
        print(f"  window phase errors: tracial {max(tracial):.9f} any source {max(worst):.9f}")
        print(f"  window tracial recording contrast at least {contrast:.7f}")
        assert max(worst)<.00009 and max(tracial)<.00009 and contrast>.4998


if __name__=="__main__":
    assert abs(sine_area(alpha))<1.e-10
    print(f"tau={tau:.9f} shape={alpha:.10f} window=[{stop-window/2:.7f},{stop+window/2:.7f}]")
    dense_check()
    print("case N width/tau shape | odd at centre: idle phase record | window drift: idle phase")
    run(33,.08,alpha)
    run(125,.13,alpha)
    run(225,.10,alpha)
    run(405,.055,0.)
    run(405,.055,alpha,True)
    run(495,.055,alpha)
