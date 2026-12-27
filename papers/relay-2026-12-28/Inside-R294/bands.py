"""R294. Fixed width budgets for a perfect N-position tick.
All energies in radians per tick. Internal degeneracies are explicit.
"""
from math import pi,sqrt,sin,cos
import numpy as np
from scipy.linalg import expm,block_diag

def close(a,b,tol=3.e-10):
    assert np.max(np.abs(np.asarray(a)-b))<tol

def read(K,n,u,advance):
    d=len(K)//n
    U=expm(-1j*K*u) if u is not None else K
    return sum(np.linalg.norm(U.reshape(n,d,n,d)[(j+advance)%n,:,j,:])**2
               for j in range(n))/(n*d)

def block(n,Ks):
    d=len(Ks[0])
    K=np.zeros((n*d,n*d),complex)
    for j,B in enumerate(Ks):
        v=np.exp(2j*pi*j*np.arange(n)/n)/sqrt(n)
        K+=np.kron(np.outer(v,v.conj()),B)
    close(K,K.conj().T)
    return K

def sector(n,phase,d,wide):
    a=2*pi/n
    I=np.eye(d,dtype=complex)
    D=[0*I for j in range(n)]
    if wide:
        assert d%2==0
        P=[np.kron(np.eye(d//2),np.outer(v,v)) for v in
           ([1.,0],[-.5,sqrt(3)/2],[-.5,-sqrt(3)/2])]
        D[:3]=P[0],I-P[2],P[1]
    return [(phase/n+a*j)*I+2*pi*D[j] for j in range(n)]

def heavy(phases,mults,w):
    # Lap phases expressed in turns. Endpoints count.
    options=[]
    for phi in phases:
        lifts=[(x-phi)%1 for x in phases]
        weight=sum(d for d,y in zip(mults,lifts) if y<=w+1e-12)
        options.append((weight,lifts,phi))
    return max(options)

def trial(n,phases,mults,w):
    weight,lifts,base=heavy(phases,mults,w)
    data=[sector(n,(y+base)*2*pi,d,y<=w+1e-12) for y,d in zip(lifts,mults)]
    K=block(n,[block_diag(*v) for v in zip(*data)])
    d=sum(mults)
    W=expm(-1j*K)
    close(read(K,n,1.,1),1.)
    lap=np.linalg.matrix_power(W,n)
    expected=np.diag(np.repeat(np.exp(-2j*pi*np.asarray(phases)),mults))
    close(lap,np.kron(np.eye(n),expected))
    assert np.ptp(np.linalg.eigvalsh(K))<=2*pi*(n+2+w)/n+1.e-10
    price=read(K,n,None,n//2)/(pi/n)**2
    close(price,1-weight/d)
    return price

def floor(n,u):
    return (sin(pi*u)/(n*cos(pi*u/n)))**2

def narrow(n,P,Q,rng):
    d=len(P)
    I=np.eye(d,dtype=complex)
    data=[j*2*pi*I/n for j in range(n)]
    data[0]+=2*pi*P
    data[1]+=2*pi*Q
    K=block(n,data)
    V=block_diag(*[np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0] for _ in range(n)])
    K=V@K@V.conj().T
    close(read(K,n,1.,1),1.)
    rho=np.trace(Q@(I-P)).real/d
    close(read(K,n,None,n//2),(pi/n)**2*(1+8*rho))
    for u in (.02,.16,.37,.5,.81,1.):
        close(read(K,n,u,n//2),floor(n,u)+8*sin(pi*u)**2*cos(2*pi*u/n)*rho/n**2)

def main():
    phases=[.98,.04,.31,.62]
    mults=[2,6,4,2]
    print("Weighted lap phases",phases,"multiplicities",mults)
    for w in (-.5,0,.06,.27,.33,.64,.69,1.):
        p=trial(4,phases,mults,w)
        print("width/pi %.4f   least q/(pi/N)^2 %.8f"%(2*(6+w)/4,p))
    rng=np.random.default_rng(294)
    cnt=0
    for n in (4,6,8,10,12):
        for d in (1,2,3,4):
            def projector(r):
                X=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0][:,:r]
                return X@X.conj().T
            for j in range(d+1):
                for k in range(d+1):
                    narrow(n,projector(j),projector(k),rng)
                    cnt+=1
        print("N",n,"minimum half-tick",round(floor(n,.5),10))
    print(cnt,"narrow clocks. Six durations and the initial coefficient each.")
if __name__=='__main__':main()
