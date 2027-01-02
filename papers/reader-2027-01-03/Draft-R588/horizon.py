"""Check exact communication risk and finite-window cone bounds on synthetic devices."""
import numpy as np
from math import sqrt,cos,sin,pi,log,sinh,exp
def density(n,rng):
    x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    a=x@x.conj().T
    return a/a.trace()
def haar(n,rng):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def diff(a,b):
    return abs(np.linalg.eigvalsh(a-b)).sum()/2
def observed(T,z):
    a=T@z@T.conj().T
    w=np.zeros((len(a)+1,len(a)+1),complex)
    w[:-1,:-1]=a;w[-1,-1]=1-a.trace()
    return w
def test(rng,n,r):
    U=haar(n+r,rng)
    T=U[n:,:n]
    left,s,right=np.linalg.svd(T,full_matrices=True)
    a=density(2,rng);b=density(2,rng)
    d=diff(a,b)
    p=s[0]**2
    V=np.linalg.eigh(a-b)[1][:,::-1]
    send=right.conj().T[:,:2]@V.conj().T
    for weight in [0.,.23,.77,1.]:
        fixed=density(2,rng)
        states=[weight*m+(1-weight)*fixed for m in [a,b]]
        def launch(e):
            return [observed(T,e@z@e.conj().T) for z in states]
        x,y=launch(send)
        assert abs(diff(x,y)-p*d*weight)<2.e-12
        z=np.append(left[:,0],0)
        assert abs(np.vdot(z,(x-y)@z)-p*d*weight)<2.e-12
        for _ in range(4):
            assert diff(*launch(haar(n,rng)[:,:2]))<=p*d*weight+2.e-12
    # Reconstruct T* T using only yes-no arrival probabilities with coherent launches.
    eye=np.eye(n)
    prob=lambda x:np.linalg.norm(T@x)**2
    G=np.diag([prob(x) for x in eye]).astype(complex)
    for i in range(n):
        for j in range(i):
            avg=(G[i,i]+G[j,j])/2
            G[i,j]=prob((eye[i]+eye[j])/sqrt(2))-avg-1j*(prob((eye[i]+1j*eye[j])/sqrt(2))-avg)
            G[j,i]=G[i,j].conjugate()
    assert np.max(abs(G-T.conj().T@T))<2.e-12 and abs(np.linalg.eigvalsh(G)[-1]-p)<2.e-12

def window():
    # 176 cells, finite open chain with hopping i/2 and speed parameter c=1.
    # The exponential estimate in one dimension also holds by a direct row bound.
    n=176;sites=np.arange(n)-64;t=45.;initial=np.where((sites>=-15)&(sites<=0))[0]
    for mass in [0.,.35,1.]:
        H=np.diag(mass*(-1.)**sites)+.5j*(np.eye(n,k=-1)-np.eye(n,k=1))
        E,V=np.linalg.eigh(H)
        U=(V*np.exp(-1j*t*E))@V.conj().T
        for r in [12,23,34,45,57]:
            T=U[sites>=r][:,initial]
            p=np.linalg.svd(T,compute_uv=False)[0]**2
            bound=min([1]+[exp(-2*(k*r/100-t*sinh(k/100))) for k in range(1,101)])
            assert p<=bound+2.e-12
            need='impossible' if .8*p<.5 else '%.5f'%(.5/p)
            print('m %.2f distance %d p %.8f bound %.8f Q %.8f needs %s'%(mass,r,p,bound,(1+.8*p)/2,need))
def main():
    rng=np.random.default_rng(588)
    for n in [2,3,6,9]:
        for r in [1,2,4,7]:
            for _ in range(10):test(rng,n,r)
    print('160 unitary channels incl rank-one receivers, 640 calibrated optima, 2560 comparison encoders')
    print('160 reconstructed arrival matrices from yes/no readings')
    print('Open chain t=45, d=.80, target .75. Needs above .80 is impossible for this cue.')
    window()
if __name__=='__main__':main()
