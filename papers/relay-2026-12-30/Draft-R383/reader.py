"""Autonomous reader. Numerical examples are separate from analytic upper bounds."""
from math import comb, sqrt, exp, pi, log, ceil
from fractions import Fraction as Q
import numpy as np

def exact(n):
    c=n-1
    x=lambda j: Q(2*j+1,2*n)
    nu=lambda j: Q(comb(2*n-1,j),2**(2*n-2))
    E=x(c)
    odd=range(n%2,2*n,2)
    w=lambda j: x(j)*nu(j)
    assert sum(nu(j) for j in odd)==sum(w(j) for j in odd)==1
    assert sum(w(j)/(E-x(j)) for j in odd)==-1-E
    assert all((n+d)*nu(c-d)==(n-d)*nu(c+d) for d in range(1,n))
    assert n*nu(c)>=1
    S=sum(w(j)/(E-x(j))**2 for j in odd)
    g2=8/(n*nu(c))
    assert S<=5*n*n*nu(c)
    assert g2*S/64<=Q(5*n,8)
    assert 4/(g2*w(c))<=Q(2*n,3)

def chains(n):
    for pole in (False,True):
        j=np.arange((n-int(pole))%2,2*n,2)
        x=(2*j+1)/(2*n)
        w=x*np.array([comb(2*n-1,int(k))/2**(2*n-2) for k in j])
        A=np.zeros((n,n))
        u=np.sqrt(w)
        for l in range(n):
            A[:,l]=u
            u=x*u
            for _ in range(2):u-=A@(A.T@u)
            if l+1<n:u/=np.linalg.norm(u)
        R=A.T@(x[:,None]*A)
        J=np.diag(np.diag(R))+np.diag(np.diag(R,1),1)+np.diag(np.diag(R,1),-1)
        assert np.max(abs(J-R))<3e-10
        assert np.max(abs(A.T@A-np.eye(n)))<2e-11
        assert np.min(np.diag(J,1))>0
        yield J,A,x,w

def pair(n):
    p,q=chains(n)
    for fn in (lambda a:a,np.linalg.inv):
        assert np.max(abs((fn(p[0])-fn(q[0]))[:-1,:-1]))<1e-8
    for J,A,x,w in (p,q):
        assert np.max(abs(A.T@(np.exp(-2j*pi*n*x)[:,None]*A)+np.eye(n)))<2e-10
    return p,q

def system(n,pole,L,eta,reverse=False):
    J,A,x,w=pair(n)[int(pole)]
    v=comb(2*n-1,n-1)/2**(2*n-2)
    E=1-1/(2*n)
    g=sqrt(8/(n*v))
    U=(1+E)/(n*v)
    I=np.eye(3)
    P=np.roll(I,1,axis=0)
    D=1j*(P-P.T)
    b=I[:,0]-I[:,2]
    r=2 if pole else 1
    y=I[:,0]+I[:,r]
    B=np.zeros(n)
    B[0]=1
    if pole:
        k=np.argmin(abs(x-E))
        d=-2j*A[k]/(g*sqrt(w[k]))
    else:
        d=np.linalg.solve(8*(E*np.eye(n)-J),g*B)
    assert np.linalg.norm(d)**2<2*n/3+1e-9
    assert np.linalg.norm(8*(J-E*np.eye(n))@d+g*B*(b@y))<1e-8
    assert np.linalg.norm((D+U*np.outer(b,b))@y+g*b*d[0]+1j*(I[:,0]-I[:,r]))<1e-8
    m=4+n+2*L
    H=np.zeros((m,m),complex)
    H[0,1]=H[1,0]=-eta
    H[1:4,1:4]=(-D if reverse else D)+U*np.outer(b,b)
    H[1:4,4]=H[4,1:4]=g*b
    H[4:4+n,4:4+n]=8*(J-E*np.eye(n))
    tag=np.zeros(m,dtype=int)
    for t in (1,2):
        a=4+n+(t-1)*L
        tag[a:a+L]=t
        H[t+1,a]=H[a,t+1]=-1
        k=np.arange(a,a+L-1)
        H[k,k+1]=H[k+1,k]=-1
    return H,tag,r,E

def series(n,pole,L,eta,times,reverse=False):
    H,tag,r,E=system(n,pole,L,eta,reverse)
    es,V=np.linalg.eigh(H)
    assert min(es)+8*E>0
    assert abs(np.linalg.norm(H[0])-eta)<1e-12
    amplitudes=V@(V[0].conj()[:,None]*np.exp(-1j*es[:,None]*times))
    dist=np.array([np.sum(abs(amplitudes[tag==k])**2,axis=0) for k in range(3)])
    assert abs(dist.sum(0)-1).max()<2e-10
    u=np.eye(len(H),dtype=complex)[:,0]
    prev=0.
    for t in times:
        u=V@((V.conj().T@u)*np.exp(-1j*es*(t-prev)))
        u[tag!=r]=0.
        prev=t
    return dist,r,np.vdot(u,u).real

def tag_test():
    for pole in (False,True):
        H,tag,r,E=system(3,pole,14,.27)
        m=len(H)
        shift=np.roll(np.eye(3),1,axis=0)
        K=np.kron(H,np.eye(3))
        for j in [1,2]:
            a=7+(j-1)*14
            ij=slice(3*a,3*a+3)
            kl=slice(3*(1+j),3*(2+j))
            K[ij,kl]=-np.linalg.matrix_power(shift,j)
            K[kl,ij]=K[ij,kl].T
        idx=3*np.arange(m)+tag
        assert np.allclose(K[np.ix_(idx,idx)],H)
        assert np.linalg.norm(np.delete(K[:,idx],idx,axis=0))<1e-12
        e,V=np.linalg.eigh(K)
        times=np.linspace(.31,18.7,13)
        state=V@(V[0].conj()[:,None]*np.exp(-1j*e[:,None]*times))
        got=(abs(state.reshape(m,3,-1))**2).sum(0)
        assert np.max(abs(got-series(3,pole,14,.27,times)[0]))<1e-10

def guarantee(n,eta,t,deadline,L):
    assert 0<eta<=1 and 0<t<=deadline and L>=6*deadline
    delta=exp(-eta**2*t)+eta*(2*sqrt(2+2*n/3)+10)
    return min(1.,delta**2)

if __name__=="__main__":
    assert __debug__
    for n in range(2,101):exact(n)
    for n in range(2,27):pair(n)
    print("99 exact pole and norm checks. 25 Jacobi pairs and free aliases.")
    tag_test()
    print("Two explicit local pointer models, 26 comparison times.")
    print("n arm eta first last pole  min_single  all_9  last_blank  last_wrong")
    for n,L,eta,t0,t1 in [(2,110,.22,35.,85.),(4,170,.18,66.,144.),
                            (8,200,.18,70.,185.),(16,248,.16,96.,207.)]:
        for pole in (False,True):
            d,r,ok=series(n,pole,L,eta,np.linspace(t0,t1,9))
            assert d[r].min()>.8 and ok>.8
            print("%d %d %.2f %d %d %d  %.6f %.6f %.6f %.6f"%
                  (n,L,eta,t0,t1,pole,d[r].min(),ok,d[0,-1],d[3-r,-1]))
    for pole in (False,True):
        z,r,_=series(4,pole,170,.18,np.array([144.]),True)
        print("Reversed phases pole=%d, probability of old target %.6f"%(pole,z[r,0]))
    for n in [2,16,256]:
        eta=.1/(2*sqrt(2+2*n/3)+10)
        T=ceil(log(10)/eta**2)
        H=2*T
        L=6*H
        assert guarantee(n,eta,T,H,L)<=.04
        print("Sufficient theorem parameters n=%d eta=%.10f T=%d H=%d arm=%d"%(n,eta,T,H,L))
    print("Small-device probabilities are numerical examples. Large rows use the bound only.")
