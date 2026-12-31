"""R465. Actual folded incidence, phase marking and wave propagation.
Small systems. No device or estimator samples are used.
"""
from itertools import product
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import expm_multiply
from scipy.special import betainc
from scipy.integrate import quad

def close(x,y,tol=2.e-10):
    assert np.max(np.abs(x-y))<tol, (x,y)

def system(N,m,p,links):
    d=len(links[0][1])
    X=np.array(list(product(range(N),range(N),range(N),range(m))))
    n=len(X)
    Id=sp.eye(n,format="csr")
    rows=[]
    for v,B in links:
        dest=X[:,:3]+v
        word=X[:,3]+(dest//N)@p
        j=np.ravel_multi_index((*((dest%N).T),word%m),(N,N,N,m))
        assert len(set(j))==n
        Y=X[:,:3]@p+N*X[:,3]
        close((Y[j]-Y-p@v)%(m*N),0)
        rows.append(sp.kron(Id-Id[j],B,format="csr"))
    C=sp.vstack(rows,format="csr")
    H=sp.bmat([[None,C.T],[C,None]],format="csr")
    r=Y%(m*N)
    r=np.minimum(r,m*N-r)
    coord=np.repeat(np.tile(r,len(links)+1),d)
    value=coord**2
    value[:n*d]=0
    return H,coord,value,n*d

def exact(links,p,u,L=None):
    total=0.
    for v,B in links:
        x=abs(p@v)
        if L is not None:
            x=min(x%L,(-x)%L)
        total+=x**2*np.linalg.norm(B@u)**2
    return total

def direct(N,m,p,links,delta,seed):
    H,r,Y,nv=system(N,m,p,links)
    L=N*m
    rng=np.random.default_rng(seed)
    d=len(links[0][1])
    u=rng.normal(size=d)
    u/=np.linalg.norm(u)
    psi=np.zeros(len(Y))
    psi[:d]=u
    actual=H@psi
    truth=exact(links,p,u)
    folded=exact(links,p,u,L)
    close(actual@(Y*actual),folded)
    B=sum(np.linalg.norm(v)**(2+delta)*np.linalg.norm(R)**2 for v,R in links)
    assert -1.e-10<=truth-folded<=(2/L)**delta*np.linalg.norm(p)**(2+delta)*B+1.e-10
    z=np.ones(len(Y))
    z[nv:]=-1.
    Upsi=expm_multiply(-1j*H,psi,start=0,stop=4,num=5,traceA=0.)
    close(expm_multiply(1j*H,psi),z*Upsi[1])
    gain=np.pi**2/4*(2*np.sqrt(B)+2*B)
    for j,f in enumerate(Upsi):
        assert np.linalg.norm(Y*f)<=gain*(1+j)**2*L**max(0.,1-delta/2)+1.e-10
    # Compare the full coherent response to the measured +/- branches.
    for i,j in [(1,2),(2,4),(4,3)]:
        a,b=Upsi[i],np.exp(.21j)*Upsi[j]
        x,y=(a+b)/2,(a-b)/2
        close(np.linalg.norm(x)**2+np.linalg.norm(y)**2,1.)
        close(np.vdot(x,Y*x)-np.vdot(y,Y*y),np.vdot(a,Y*b).real)
        close(np.sum(abs(Y*x)**2)+np.sum(abs(Y*y)**2),
              (np.sum(abs(Y*a)**2)+np.sum(abs(Y*b)**2))/2)
    return truth,folded

def example():
    rng=np.random.default_rng(465)
    steps=np.array([[1,0,0],[0,1,0],[0,0,1],[1,-1,2],[8,0,0],[4,3,6],[0,-4,1]])
    R=rng.normal(size=(len(steps),2,2))
    R*=.55/np.linalg.norm(R)
    return list(zip(steps,R))

def sine_coeffs(J):
    # F(x)=x on [-1.25,1.25], tapered to zero with a degree-25 transition.
    def f(x):
        return x*betainc(13,13,min(1.,(np.pi-x)/(np.pi-1.25)))
    return np.array([2/np.pi*quad(f,0,np.pi,weight="sin",wvar=float(j),
                         epsabs=2.e-12,epsrel=1.e-12)[0] for j in range(1,J+1)])

def end_to_end(links):
    N,m=4,3
    p=np.array([1,0,1])
    u=np.array([.6,.8])
    H,_,Y,nv=system(N,m,p,links)
    assert 2*np.sqrt(sum(np.linalg.norm(R)**2 for _,R in links))<1.25
    psi=np.zeros(len(Y))
    psi[:len(u)]=u
    J=64
    steps=expm_multiply(-1j*H,psi,start=0,stop=J,num=J+1,traceA=0.)
    sine=-steps[1:].imag
    W=(sine*Y)@sine.T
    target=exact(links,p,u,N*m)
    coefficients=sine_coeffs(J)
    print("operator dimension",len(psi),"true folded reading %.8f"%target)
    for cap in (2,4,8,16,32,64):
        c=coefficients[:cap]
        est=c@W[:cap,:cap]@c
        print("cap %2d  Fourier population error %.6g"%(cap,max(1.e-12,abs(est-target)))
              if abs(est-target)>1.e-12 else
              "cap %2d  Fourier population error below 1e-12"%cap)
    close(est,target,1.e-7)

def run():
    E=np.eye(3,dtype=int)
    pset=[*E,E[0]+E[1],E[0]+E[2],E[1]+E[2]]
    links=example()
    n=0
    for m in [1,2,3,5]:
        for j,p in enumerate(pset):
            delta=[.5,1.,2.,3.][(m+j)%4]
            x,y=direct(4,m,p,links,delta,3412+j)
            n+=1
            if j==0:
                print("modulus %d   target %.8f   folded %.8f"%(m,x,y))
    print("projected position tests",n,"signed interference tests",n*3)
    end_to_end(links)

if __name__=="__main__":
    run()
