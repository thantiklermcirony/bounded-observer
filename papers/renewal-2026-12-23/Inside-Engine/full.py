"""Check the reduction against the full closed Hilbert space for small readers."""
from compare import labels, sectors, optimum, readouts
from motion import curve
from scipy.linalg import eigh
from math import pi, sqrt
import numpy as np

def matrix(a,L,g):
    n=len(a)
    d=1+n*L
    def ix(x,y,r=0,j=0):
        return d*(x*n+y)+(0 if r==0 else 1+(r-1)*n+j)
    D=n*n*d
    V=np.zeros((D,D))
    free=np.zeros(D)
    for x in range(n):
        for y in range(n):
            i=ix(x,y)
            free[i:i+d]=(a[x]+a[y])*2*pi/n
            for k in range(n):
                p=ix((x+y-k)%n,k,1,y)
                V[i,p]=V[p,i]=1/sqrt(n)
                for r in range(1,L):
                    u,v=ix(x,y,r,k),ix(x,y,r+1,k)
                    V[u,v]=V[v,u]=1
    assert max(abs(np.linalg.eigvalsh(V)))<=2+1e-11
    return np.diag(free)+g*V,V
def test(pos):
    L=3;g=.113
    a=labels(pos)
    n=len(a);d=1+n*L
    H,V=matrix(a,L,g)
    D=len(H)
    eig,U=eigh(H,driver='evd')
    F=np.exp(-2j*pi*np.outer(np.arange(n),np.arange(n))/n)/sqrt(n)
    times=np.array([0.,.86,2.1,3.7,8.4])
    P,B,_=curve(a,L,g,times)
    for off in range(n):
        vecs=[]
        for s,rows in sectors(a).items():
            vec=np.zeros(D,complex)
            for i,j in rows:
                vec[d*(n*i+j)]=F[j,off]/sqrt(n)
            vecs.append(vec)
        coeff=U.conj().T@np.array(vecs).T
        for k,u in enumerate(times):
            state=U@(np.exp(-1j*eig*u/g)[:,None]*coeff)
            state=state.reshape(n*n,d,-1)
            score=0
            for r in range(L):
                extracted=state[:,1+r*n:1+(r+1)*n,:]
                amp=np.einsum('j,xjs->xs',F[:,off].conj(),extracted)
                score+=np.linalg.norm(amp)**2
            blank=np.linalg.norm(state[:,0,:])**2
            assert abs(score-P[k])<2e-10
            assert abs(blank-B[k])<2e-10
    print('positive lines',pos,'dimension',D,'all offsets and five times matched')
    return V
def hidden():
    n=8
    for m in [1,3,5]:
        R=m*n
        a=np.arange(-R//2,R//2)
        z=np.exp(-2j*pi*np.outer(a,np.arange(n))/n)/sqrt(R)
        assert np.allclose(z.conj().T@z,np.eye(n))
        shared=np.mean(abs(z[:,0].conj()@z)**2)
        purity=1/R
        print('orbit',R,'independent swap %.6f, common-start random-offset swap %.6f'%(purity,shared))
if __name__=='__main__':
    for p,q in [([1],[5]),([1,3],[1,5])]:
        assert np.array_equal(test(p),test(q))
    hidden()
