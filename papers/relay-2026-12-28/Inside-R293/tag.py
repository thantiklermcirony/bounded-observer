"""R293. A static 351232-level clock with a retained copy.
Only the 32-state core has to be exponentiated. Test the conjugating
maps for every program, across the full cycle, in units hbar=tick=1.
"""
from math import pi,sin,cos,comb
from fractions import Fraction as F
import numpy as np
from scipy.linalg import expm
from room import Room,close

def run(z):
    alpha=np.arccos(z.real)
    r=Room()
    u=z.imag/sin(alpha) if abs(sin(alpha))>1e-12 else 0.
    v=np.sqrt(max(0,1-u*u))
    S=np.array([[u,v],[v,-u]])
    close(S@S,np.eye(2))
    K=alpha/2*np.kron(np.diag([1,-1]),S)
    L=expm(-1j*K/4)
    M=expm(-1j*K)
    close(np.linalg.matrix_power(L,4),M)
    H=np.kron(r.H,np.eye(4))+np.kron(np.eye(8),K/4)
    close(H,H.conj().T)
    width=np.ptp(np.linalg.eigvalsh(H))
    close(width,3*pi+alpha/4)
    for j in range(4):
        close(H.reshape(4,8,4,8)[j,:,(j+2)%4,:],0.)
    tick=expm(-1j*H)
    close(tick,np.kron(np.roll(np.eye(4),1,axis=0),np.kron(np.eye(2),L)))
    a,b=M[:2,0],M[2:,2]
    close(np.vdot(a,b),z)
    d=np.linalg.norm(np.outer(a,a.conj())-np.outer(b,b.conj()),ord=2)
    close(d,np.sqrt(1-abs(z)**2))
    def lift(f,X):
        return np.stack([f(X[...,j]) for j in range(2)],axis=-1)
    def A(X):return lift(lambda z:r.read(r.A,r.source(z,False)),X)
    def B(X):return lift(lambda z:r.lamp(r.read(r.B,z)),X)
    def Ai(X):return lift(lambda z:r.source(r.read(r.A.conj().T,z),True),X)
    def Bi(X):return lift(lambda z:r.read(r.B.conj().T,r.lamp(z)),X)
    def power(X,j):
        return (X.reshape(-1,4)@np.linalg.matrix_power(L,j).T).reshape(X.shape)
    D=(lambda X:X,lambda X:Bi(power(X,3)),lambda X:Ai(Bi(power(X,2))),
       lambda X:Bi(power(X,1)))
    Di=(lambda X:X,lambda X:power(B(X),-3),lambda X:power(B(A(X)),-2),
        lambda X:power(B(X),-1))
    direct=(lambda X:Bi(power(X,4)),Ai,A,B)
    def step(X,j):
        # On a single phase the exponential factors as identity on record
        # parity times L. Use the actual nonzero block of the exponential.
        block=tick.reshape(4,8,4,8)[(j+1)%4,:,j,:]
        Y=Di[j](X).reshape(196,14,2,4,4)
        Y=np.einsum('iajb,zrjsb->zrisa',block.reshape(2,4,2,4),Y)
        result=D[(j+1)%4](Y.reshape(X.shape))
        close(result,direct[j](X))
        return result
    rng=np.random.default_rng(293)
    shape=(196,28,4,2,2)
    V=rng.normal(size=shape)+1j*rng.normal(size=shape)
    V/=np.linalg.norm(V)
    for j in range(4):
        close(Di[j](D[j](V)),V)
        V=step(V,j)
    X=np.zeros(shape,complex)
    X[:,0,0,0,0]=1.
    for j in (2,3,0,1):
        X=step(X,j)
        if j==3:close(np.sum(abs(X)**2,axis=(1,2,4)),[5/9,4/9])
    close(X[:,0,0,0,:],(5*a+4*b)/9)
    R=np.sum(abs(X[:,0,0,0,:])**2,axis=-1)
    close(R,(41+40*cos(alpha))/81)
    close(((81*R-41)/40)**2+d*d+z.imag**2,1.)
    print("z",z,"d %.8f  width/pi %.8f  reset %.8f  196 programs verified"%(d,width/pi,R[0]))

def tail():
    total=F()
    for k in range(200,-1,-1):
        t=total+comb(200,k)*F(41,81)**k*F(40,81)**(200-k)
        if t>F(1,100):
            print("200 independent fresh starts, one-sided 1 percent cutoff",k+1)
            print("tail at cutoff %.9f, one count below %.9f"%(total,t))
            return
        total=t
if __name__=='__main__':
    for z in (1.,.8,.8+.3j,0.,1j,-1.):run(z)
    tail()
