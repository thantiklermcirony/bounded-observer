"""Compare indistinguishable lamps. Check full matrices for a 4-step clock."""
import numpy as np
from math import pi,asin
from scipy.linalg import expm,block_diag
from room import trine,close
from rank import unitary

def circle(U):
    ph=np.sort(np.angle(np.linalg.eigvals(U)))
    return 2*pi-np.max(np.diff(np.r_[ph,ph[0]+2*pi]))

def trial(p,t,rng):
    m=len(p)
    n=m*m
    psi=np.diag(np.sqrt(p)).ravel()
    eta=np.diag(1/np.sqrt(p)).ravel()
    g=m/np.linalg.norm(eta)
    eta/=np.linalg.norm(eta)
    D=np.outer(psi,eta)+np.outer(eta,psi)-g*np.eye(n)
    e,V=np.linalg.eigh(D)
    close(e[-1],1.)
    # Clamp known exact endpoints before taking arcsin.
    e[abs(abs(e)-1)<1e-12]=np.sign(e[abs(abs(e)-1)<1e-12])
    J=np.array([[0.,-1.],[1.,0.]])
    beta=(V*np.arcsin(t*e))@V.T
    H0=1j*np.kron(beta,J)
    def gate(sign):
        return expm(np.kron(pi/4*np.eye(n)+sign*beta/2,J))
    F,G=gate(1),gate(-1)
    both=[]
    for R,sign in ((F,1),(G,-1)):
        C=R[1::2,::2]
        E=C.conj().T@C
        close(E,(np.eye(n)+sign*t*D)/2)
        both.append(E)
    diff=both[0]-both[1]
    close(psi@diff@psi,g*t)
    for _ in range(50):
        U=unitary(m,rng)[:,:m//2]
        P=U@U.conj().T
        for Q in (P,np.eye(m)-P):
            w=(Q@psi.reshape(m,m)).ravel()
            close(np.vdot(w,diff@w),0.)
    M=G.conj().T@F
    close(circle(M),2*asin(t))
    close(expm(-1j*H0),M)
    # First step U is identity. Spare two-level system carries the trine.
    H=np.kron(trine(),np.eye(2*n))+np.kron(np.eye(8),H0/4)
    L=expm(-1j*H0/4)
    I=np.eye(2*n)
    A=I
    blocks=[]
    W=np.zeros_like(H)
    for j,R in enumerate((I,F,G.conj().T,I)):
        blocks.append(np.kron(np.eye(2),A))
        W.reshape(4,4*n,4,4*n)[(j+1)%4,:,j,:]=np.kron(np.eye(2),R)
        A=R@A@L.conj().T
    close(A,I)
    basis=block_diag(*blocks)
    H=basis@H@basis.conj().T
    close(expm(-1j*H),W)
    close(np.ptp(np.linalg.eigvalsh(H)),3*pi+asin(t)/2)
    for i in range(4):
        close(H.reshape(4,4*n,4,4*n)[i,:,(i+2)%4,:],0.)
    return g

def run():
    rng=np.random.default_rng(293)
    for p in ([.8,.2],[.5,.5],[.5,.25,.15,.1]):
        for t in (0.,.5,.8,1.):
            g=trial(np.array(p),t,rng)
            print("m %d  g %.8f  gap %.8f  min width/pi %.8f"%(len(p),g,g*t,3+asin(t)/(2*pi)))
    print("1200 complex branches. 12 complete clock exponentials.")
if __name__=='__main__':run()
