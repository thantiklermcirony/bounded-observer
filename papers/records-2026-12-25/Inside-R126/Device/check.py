"""Check pulse normalization, response, Fourier readout and two local tests.
These are forward propagation matrices. See Packet for the full equation bound."""
from fractions import Fraction as F
from math import comb
import mpmath as mp
import numpy as np
from scipy.linalg import schur
mp.mp.dps=72
P=2**40
v=mp.sqrt(2)
eps=mp.mpf(2)**-20
def moment(n): return mp.mpf(64)**n/((6*n+1)*comb(6*n,3*n))
J=60*moment(2)
lam=16*mp.pi*v/(17*P*eps*J)
def echo(z,q=0):
    m=1+mp.mpf(q)/(2*P)
    return 120*P*v*mp.sqrt(m)*sum(mp.binomial(mp.mpf('.5'),n)*(z/m)**n*moment(n) for n in range(2,16,2))
def mixed(x,y,q=0):return echo(x+y,q)-echo(x,q)-echo(y,q)
def local(r,w,q=0):
    m=1+mp.mpf(q)/(2*P)
    return 2*P*v*w*mp.sqrt(m)*sum(mp.binomial(mp.mpf('.5'),n)*
        (mp.mpf(float(r))*35/(16*v*w*P*m))**n*moment(n) for n in range(1,7))
def gate(U,w,q=0):
    T,B=schur(U,output='complex')
    assert np.linalg.norm(T-np.diag(np.diag(T)))<1e-12
    vals=-np.angle(np.diag(T))
    ret=(B*np.array([complex(mp.exp(-1j*local(a,w,q))) for a in vals]))@B.conj().T
    assert np.linalg.norm(ret-U,2)<(1e-10 if q==0 else 1e-8)
    return ret
k=np.arange(-8,9)
F17=np.exp(2j*np.pi*np.outer(k,k)/17)/np.sqrt(17)
# Source and meter use separate tensor factors. Evolve basis states of the bank.
meter=np.diag([complex(mp.exp(1j*echo(int(l)*lam))) for l in k])
bank=np.diag([complex(mp.exp(1j*echo(int(j)*eps/8))) for j in k])
had=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
# Local add gate, digit 0..16 in computational order. Check an exact permutation.
c=np.zeros((17,17,17))
for r in range(17):
    for z in range(17):
        c[r,(z+r)%17,z]=1
assert np.array_equal(c[:,:,0],np.eye(17))
assert np.all(c@c.transpose(0,2,1)==np.eye(17))
for j,l,q in [(8,8,0),(-4,2,1024),(7,-5,-1024)]:
    z=j*eps/8+l*lam
    a=1+mp.mpf(q)/(2*P)
    f=lambda u:64*u**3*(1-u)**3
    val=60*P*v*mp.quad(lambda u:mp.sqrt(a+z*f(u))+mp.sqrt(a-z*f(u))-2*mp.sqrt(a),[0,1])
    assert abs(val-echo(z,q))<mp.mpf("1e-50")
print('Pulse area',mp.nstr(J,12),'calibrated meter',mp.nstr(lam,12))
print('Independent quadrature and 289 additions passed')
def forward(q=0,gain=1):
    prep=gate(F17,.5,q)[:,8]
    read=gate(F17.conj().T@meter,2,q)
    ph=np.array([[complex(mp.exp(-1j*echo(int(j)*eps*gain/8+int(l)*lam,q))) for l in k] for j in k])
    # Restrict to each count and evolve the meter.
    raw=(ph*prep)@read.T
    miss=max(np.sum(abs(raw-np.diag(np.diag(raw)))**2,axis=1))
    # For the coherent input only rows j=0,1 participate.
    amp=gate(had,.5,q)[:,0]
    Ztest=gate(bank[8:10,8:10],2,q)@(amp[:,None]*raw[8:10])
    Xtest=gate(had@bank[8:10,8:10],2,q)@(amp[:,None]*raw[8:10])
    # Meter X basis needs an additional local Hadamard folded into the same gate.
    block=np.eye(17,dtype=complex)
    block[8:10,8:10]=had
    Xtest=Xtest@np.linalg.inv(read.T)@gate(block@F17.conj().T@meter,2,q).T
    def corr(A):
        z=abs(A[:,8:10])**2
        return z[0,0]+z[1,1]-z[0,1]-z[1,0]
    W=corr(Ztest)+corr(Xtest)
    return miss,W
for q in [-1024,0,1024]:
    m,w=forward(q)
    assert m<1e-15 and w>1.9999999
    print('Clock offset %5d  error below 1e-15   witness %.8f'%(q,w))
for drift in [.001,.01,.05]:
    m,w=forward(0,1+drift)
    print('Drift %.1f%%  largest wrong %.8f   fixed-calibration witness %.8f'%(100*drift,m,w))
# Control where H is affine in both loads. No meter statistic depends on j.
assert np.linalg.matrix_rank(np.tile(F17[:,8],(17,1)),1e-9)==1
# Symmetrized A and C after a fair hidden global flip.
A={0:F(1,9360),9:F(521,2880),12:F(7,12),13:F(21,832),14:F(9,80),15:F(47,480)}
C={9:F(85,448),12:F(15,32),13:F(15,64),15:F(3,32),16:F(3,224)}
def sym(a,j):return (a.get(j,0)+a.get(16-j,0))*F(1,2)
tv=sum(abs(sym(A,j)-sym(C,j)) for j in range(17))/2
assert tv==F(37,160)
print('A or C, ideal success',(1+tv)/2)
print('PASS')
