"""R294. Exact four-position half-tick boundary and unpaired levels."""
from math import pi,sqrt
import numpy as np
from scipy.linalg import expm,block_diag
from bands import read,block,close,heavy,floor

I=np.eye(2)
X=np.array([[0.,1],[1,0]])
Z=np.diag([1.,-1])
F=((Z-X)/sqrt(2),Z,(Z+X)/sqrt(2),X)
r0=(4-2*sqrt(2))/16

def build(phases,mults,w):
    m=[2*(d//2) for d in mults]
    gain,lifts,start=heavy(phases,m,w)
    data=[]
    for y,d,k in zip(lifts,mults,m):
        paired=k if y<=w+1e-12 else 0
        sector=[]
        for j in range(4):
            pieces=[(I-F[j])*pi]*(paired//2)+[np.zeros((1,1))]*(d-paired)
            sector.append((y+start+j)*pi/2*np.eye(d)+block_diag(*pieces))
        data.append(sector)
    K=block(4,[block_diag(*v) for v in zip(*data)])
    d=sum(mults)
    assert np.ptp(np.linalg.eigvalsh(K))<=(7+w)*pi/2+2e-13
    close(read(K,4,1.,1),1.)
    close(expm(-4j*K),np.kron(np.eye(4),np.diag(np.repeat(np.exp(-2j*pi*np.asarray(phases)),mults))))
    r=read(K,4,.5,2)
    close(r,r0*(1-gain/d))
    return r

def trace_check():
    rng=np.random.default_rng(294)
    n=0
    for d in range(1,10):
        for j in range(24):
            def sign():
                k=int(rng.integers(d+1))
                Q=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0][:,:k]
                return np.eye(d)-2*Q@Q.conj().T
            A,B,C,D=[sign() for _ in range(4)]
            if j%2:A=np.eye(d)
            S=A-np.exp(-1j*pi/4)*B-1j*C+np.exp(-3j*pi/4)*(-D)
            # The phase of the last term is exp(i*pi/4).
            score=np.trace(A@(B-D)+C@(B+D)).real
            close(np.linalg.norm(S)**2,4*d-sqrt(2)*score)
            f=sum(np.linalg.norm(H,ord='nuc') for H in (B+D,B-D))
            assert score<=f+1e-10 and f<=2*sqrt(2)*(d-d%2)+2*(d%2)+1e-10
            if j%2:assert score<=2*d+1e-10
            n+=1
    print(n,"involution checks. Dimensions 1 to 9.")

def main():
    close(r0,floor(4,.5))
    for f in F:close(f@f,I)
    K=block(4,[j*pi/2*I+pi*(I-f) for j,f in enumerate(F)])
    close(np.ptp(np.linalg.eigvalsh(K)),3.5*pi)
    close(read(K,4,.5,2),0.)
    close(read(K,4,1.,1),1.)
    print("Eight states. Width 3.5 pi. Perfect advance and zero halfway opposite.")
    print("Direct opposite coefficient",round(read(K,4,None,2),9))
    trace_check()
    phases=[.98,.04,.31,.62]
    mults=[3,6,5,2]
    print("Lap phases",phases,"multiplicities",mults)
    for w in (-1.,-.01,0.,.06,.27,.33,.64,1.):
        print("width/pi %.4f   minimum half-tick opposite %.9f"%((7+w)/2,build(phases,mults,w)))
if __name__=='__main__':main()
