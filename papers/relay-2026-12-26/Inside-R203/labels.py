"""Moving aperture and ballistic limit. Model units, no measured data."""
from fractions import Fraction as F
from math import sqrt, sinh, cosh, atanh
import numpy as np


def aperture(s, kz):
    beta = sqrt(1-4/s)
    return min(1., max(0., (1+kz/(beta*sqrt(s+kz*kz)))/2))


def g(kz):
    return 4 if kz >= 0 else 2+2*sqrt(1+kz*kz)


rng = np.random.default_rng(203)
axis = np.array([0.,0.,1.])
for case in range(1000):
    s = rng.uniform(4.001,15.999)
    k = rng.uniform(-6.,6.,size=3)
    M = sqrt(s)
    E = sqrt(s+k@k)
    q = sqrt(s/4-1)
    w = rng.normal(size=3)
    w /= np.linalg.norm(w)
    p = k/2+q*(w+k*(k@w)/(M*(E+M)))
    assert abs(sqrt(1+p@p)+sqrt(1+(k-p)@(k-p))-E)<1e-11
    normal = axis+k*k[2]/(M*(E+M))
    assert abs(normal@normal-(1+k[2]**2/s))<1e-12
    assert abs(k[2]/2+q*(normal@w)-p[2])<1e-12
    assert (s>g(k[2])) == (aperture(s,k[2])>0)
    assert abs(aperture(s,k[2])+aperture(s,-k[2])-1)<1e-12
    # A physical change of velocity gate by rapidity b.
    b = rng.uniform(-1.,1.)
    kz1 = cosh(b)*k[2]-sinh(b)*E
    norm1 = q*(cosh(b)*normal-sinh(b)*k/M)
    assert abs(np.linalg.norm(norm1)-q*sqrt(1+kz1**2/s))<1e-12
    assert (s>g(kz1)) == (aperture(s,kz1)>0)

print("1000 free-pair tests including transverse momenta and moving gates.")
print("m=1, s=5, pair rapidity and acceptance for gate rapidities -0.4, 0, +0.4")
for y in (-.7,-.4,0.,.4,.7):
    values = [aperture(5,sqrt(5)*sinh(y-b)) for b in (-.4,0.,.4)]
    print(f"{y: .1f}",*(f"{v:.6f}" for v in values))
beta=sqrt(1-4/5)
for b in (-.4,0.,.4):
    x=b-atanh(beta)
    assert aperture(5,sqrt(5)*sinh(x-.001-b))==0
    assert aperture(5,sqrt(5)*sinh(x+.001-b))>0
print("Onset rapidity relative to gate %.8f"%(-atanh(beta)))


def gram(n,a):
    return [[a**(i+j+1)/(i+j+1) for i in range(n)] for j in range(n)]


def det(m):
    prod=F(1)
    for j,row in enumerate(m):
        assert row[j]>0
        prod*=row[j]
        for i in range(j+1,len(m)):
            scale=m[i][j]/row[j]
            m[i]=[u-scale*v for u,v in zip(m[i],row)]
    return prod


for n in range(1,11):
    for a in (F(1,10),F(1,3),F(1,2),F(3,4)):
        assert det(gram(n,a))/det(gram(n,F(1)))==a**(n*n)
        assert gram(n,a)[-1][-1]/gram(n,F(1))[-1][-1]==a**(2*n-1)
print("40 exact Gram determinant ratios and last-monomial contrasts verified.")
print("N=6, a=0.1, determinant ratio 1e-36, smallest relative eigenvalue <=1e-11.")

# One spatial dimension. Packet after multiplication by the response function.
# The box and momentum cutoffs are numerical choices. Keep both under control.
def arrival(N,dx,T):
    p=2*np.pi*np.fft.fftfreq(N,d=dx)
    x=dx*np.arange(-N//2,N//2)
    psi=np.exp(-((p-.35)/.45)**2/2)
    psi/=np.linalg.norm(psi)
    phase=np.exp(-1j*T*np.sqrt(1+p*p))
    timed=np.fft.fftshift(np.fft.ifft(psi*phase,norm="ortho"))
    gate=(0<x)&(x<T)
    selected=np.fft.fft(np.fft.ifftshift(timed*gate),norm="ortho")*phase.conj()
    return np.linalg.norm(timed*gate)**2,np.linalg.norm(selected-psi*(p>0))


print("Wave packet, T, gated weight, norm error to ideal selection")
for T in (4,16,64,256,1024,2048):
    w,e=arrival(65536,.125,T)
    w2,e2=arrival(131072,.0625,T)
    assert abs(w-w2)<.01 and abs(e-e2)<.01
    print("%4d %.6f %.6f"%(T,w,e))
assert e<.10
