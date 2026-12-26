"""R207. A Fourier model of a fast reference, a slow one and a fixed cutoff."""
import numpy as np
from math import pi
rng=np.random.default_rng(20726)
N=4096
x=2*pi*np.arange(N)/N
m=np.fft.fftfreq(N)*N
# The first two sectors are recorded by the same rule. The third is unobserved.
def state(k,u):
    v=np.zeros((3,N),complex)
    v[k]=u/np.linalg.norm(u)
    return v
G=state(0,np.ones(N))
def d(J):
    v=sum(4.**(-j)*np.cos((2**j)*x) for j in range(1,J+1))
    assert np.max(abs(v))<=1/3
    return np.stack([v,v,np.zeros(N)])
def law(seed,kind):
    if kind=='free':return lambda v:v
    a=seed+seed.T.conj()
    e,Q=np.linalg.eigh(a/4)
    beta=np.exp(-(m/9)**2) if kind=='fast' else 1/(1+abs(m))
    R=np.exp(1j*e[:,None]*beta)
    def evolve(v):
        w=np.fft.fft(v,axis=1)
        return np.fft.ifft(Q@(R*(Q.T.conj()@w)),axis=1)
    return evolve
def check(U,F,k,M):
    L=2**k
    H=G*np.exp(1j*L*x)
    v=U(F)
    w=U(H)
    q=[]
    for a in [1,-1,-1j,1j]:
        z=F+a*H
        norm=np.vdot(z,z).real
        y=U(z)
        assert abs(np.vdot(y,y).real-norm)<2e-13
        prob=np.vdot(y,(.5+M)*y).real/norm
        assert 0<=prob<=1
        q.append(norm*(prob-.5))
    Z=(q[0]-q[1]+1j*(q[2]-q[3]))/4
    assert abs(Z-np.vdot(v,M*w))<3e-14
    free=np.vdot(F,M*H)
    a=np.vdot(F,G)
    truth=np.vdot(v,G)
    rec=a+2*L**2*(Z-free)
    target=truth-a
    abserr=abs(rec-truth)
    # Both errors prior to amplification are independently computed.
    e1=abs(np.vdot(v,M*(w-H)))
    e2=abs(np.vdot(v-F,M*H)-target/(2*L**2))
    assert abserr<=2*L**2*(e1+e2+3e-14)
    return abserr,abs(rec-a),abs(truth-a),abs(2*L**2*Z-target),np.linalg.norm(v[2])**2
full=d(9)
cut=d(4)
D=2*pi/17
for n in [1,2,4,8,16,32,64,128,256]:
    assert abs(np.mean(full[0]*np.exp(1j*n*x))-(.5/n**2 if n>1 else 0))<1e-14
print("One fixed rule on two counted sectors, a fair bit on a third.")
print("L   same error    cross error   cut interaction    true change")
table=[]
for j in range(12):
    A=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))
    fast=law(A,'fast')
    free=law(A,'free')
    slow=law(A,'slow')
    for r in [0,1]:
        F=state(r,1+.3j*np.cos(x+D*j)+.2*np.exp(-3j*x))
        for k in range(1,9):
            result=check(fast,F,k,full)
            trunc=check(fast,F,k,cut)
            ctrl=check(free,F,k,full)
            if k>=7:
                assert result[0]<1e-9 and trunc[1]<1e-9
            assert ctrl[0]<1e-9 and (r!=0 or ctrl[3]>.9)
            if j==0:
                if r==0:table.append(result)
                else:
                    print("%3d %.9f   %.9f     %.9f       %.9f"%
                        (2**k,table[k-1][0],result[0],trunc[1],trunc[2]))
    if j==0:
        print("Loss into unobserved sector, same input %.6f, cross input %.6f"%(table[0][4],result[4]))
        # The first harmonic shifts 128 to 126. A mode at 127 gave only 0.002204 error.
        # A slow tail permits high-frequency contamination from both sides.
        off=check(slow,state(0,1+np.exp(1j*127*x)),7,full)
        print('Slow tail with mode 127, error at L=128 %.6f'%off[0])
        probe=state(0,1+np.exp(1j*126*x))
        hit=check(slow,probe,7,full)
        print("Slow tail with mode 126, error at L=128 %.6f"%hit[0])
        assert hit[0]>.01
print("576 four-phase trials, including cross-sector and free-law controls, passed.")
print("The finite Fourier grid has 4096 points. No limit of this grid was taken.")
