"""Response calibration, one range test and a longer-range counterexample."""
from itertools import product
import numpy as np

def rates(c,v):
    return np.array([1.,np.sqrt(1-v*v),np.sqrt(1-(v/c)**2)])

def cosine2(c,v):
    return 2*(v/c)**2*(1-c*c)/(1-v*v)-1

def step(c,k,b,h):
    s=np.sqrt(1-c*c)
    U=np.diag(np.exp(1j*np.array([k,-k])))@np.array([[c,s],[s,-c]])
    for n,B in zip([1,-1,-3],b):
        a=np.exp(1j*n*k)
        U=(np.cos(h*B)*np.eye(2)+1j*np.sin(h*B)*np.array([[0,a],[a.conjugate(),0]]))@U
    assert np.max(abs(U@U.conj().T-np.eye(2)))<1e-12
    return U

def read(c,v,z0,eta):
    z=cosine2(c,v)
    b=[1+eta*(.5-z0),eta*(1-z0),eta/2]
    k0=np.arccos(np.sqrt(np.clip((1+z)/2,0.,1.)))
    d=1.e-5
    target=np.sqrt(1-v*v)*(1+eta*(z+1)*(z-z0))
    for k in [k0,-k0,np.pi+k0,np.pi-k0]:
        g=[]
        for h in [d,-d]:
            vals=np.linalg.eigvals(step(c,k,b,h))
            g.append(vals[np.argsort(vals.real)])
        assert np.max(abs(np.angle(g[0]/g[1])/(2*d)-np.array([-target,target])))<2e-9
    return target

if __name__=='__main__':
    a,b,v=.6,.8,.48
    X=np.array([[1,i,j] for i,j in product([1,-1],repeat=2)])
    laws=[]
    for z in product([-1,1],repeat=4):
        h=X.T@z/4
        if (X@h==z).all():
            laws.append(h)
            assert (abs(h)==1).sum()==1 and abs(h).sum()==1
    assert len(laws)==6
    gaps=np.sort(np.unique(np.r_[rates(a,v),rates(b,v)]))
    g=np.diff(gaps).min()
    print('Rest sign patterns 16. Admissible 6. Magnitude branches 3.')
    print('Candidate rates',*(f'{x:.9f}' for x in gaps))
    print('Minimum separation %.9f'%g)
    e,r,z=.005,.005,.01
    assert 2*e+r+z<g and e+r/2<gaps[0]
    rng=np.random.default_rng(266)
    for l in laws:
        noise=rng.normal(size=(500,3))
        noise*=e/np.max(abs(noise@X.T),axis=1)[:,None]
        assert np.max(abs(noise@X.T))<e+1e-12
        for c in (a,b):
            for x,y in product([1,-1],repeat=2):
                d=rates(c,v)*[1,x,y]
                assert np.max(abs(noise@d))<e+1e-12
                M=(noise+l)@d
                w=rng.uniform(-1,1,len(M))
                diff=abs(abs(M+w*v)-abs(M-w*v))
                assert np.max(abs(diff-2*np.minimum(abs(M),abs(w*v))))<1e-12
                assert np.all(abs(w[diff<=r])*v<=r/2+1e-12)
    print('24000 perturbed mirror tests passed.')
    print('c  speed  contact coefficient  rate from counts  longer range')
    for c in (a,b):
        z0=cosine2(c,v)
        for u in [0.,.24,v,.54]:
            K=2*u/(1+u)
            D=2*np.sqrt(1-K)/(2-K)
            assert abs(D-np.sqrt(1-u*u))<1e-12
            alt=read(c,u,z0,.3)
            if u in [0,v]:
                assert abs(alt-D)<1e-12
            else:
                assert abs(alt-D)>.001
            print('%.1f %.2f   %.9f            %.9f         %.9f'%(c,u,K,D,alt))
    print('All finite-range steps unitary. Both bands, all four momenta per shell.')
