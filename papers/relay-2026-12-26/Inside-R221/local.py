"""R221 Local. Autonomous fermion snapshots and a simultaneous three-clock tree.
Exploratory finite examples. The logarithmic asymptotic estimates are analytical.
"""
from itertools import combinations
from math import pi, sin, ceil, sqrt, factorial
import numpy as np
from scipy.linalg import expm
from scipy.sparse import coo_matrix, diags, eye, kron
from scipy.sparse.linalg import expm_multiply
from scipy.stats import binom


def lane(n,full=True):
    # Laboratory 0,...,n-1 then n hidden sites. Occupy all lab sites.
    # In the ordered exterior basis a nearest-neighbour hop crosses no fermion.
    links=np.ones(2*n-1)
    if not full:
        links[-1]=0.
    h=np.diag(links,1)+np.diag(links,-1)
    states=list(combinations(range(2*n),n))
    d=np.zeros((len(states),)*2)
    for i,sites in enumerate(states):
        for x in sites:
            if x+1<2*n and x+1 not in sites:
                new=tuple(x+1 if j==x else j for j in sites)
                j=states.index(new)
                d[i,j]=d[j,i]=links[x]
    # index 0 is all in the laboratory, last is all in the hidden system.
    return h,d


def exterior():
    for n in (2,3):
        h,d=lane(n)
        c=np.prod([(factorial(j)/factorial(n+j))**2 for j in range(n)])
        term=np.eye(len(d))[:,0]
        for j in range(1,n*n+1):
            term=d@term/j
            if j<n*n:
                assert term[-1]==0.
        assert abs(term[-1]**2/c-1)<1e-13
        t=.14
        det=np.linalg.det(expm(-1j*t*h)[n:,:n])
        amp=expm(-1j*t*d)[-1,0]
        # Compare at a less cancellation-sensitive time as well.
        alt=np.linalg.det(expm(-1j*h)[n:,:n])
        assert abs(expm(-1j*d)[-1,0]-alt)<1e-12*abs(alt)
        assert abs(det-amp)<1e-5*abs(amp)
        assert .97<abs(det)**2/(c*t**(2*n*n))<1.
        print('n=%d first empty order %d, p(.14)/leading %.7f'%(n,n*n,abs(det)**2/(c*t**(2*n*n))))


def line(D,center):
    # Use scaled time t/T. Separate out the controlled cut.
    j=np.arange(1,D+1)
    a=pi/4*np.sqrt(j*(D+1-j))
    b=ceil(D*sin(pi*center/4)**2)
    cut=coo_matrix(([a[b-1],a[b-1]],([b-1,b],[b,b-1])),shape=(D+1,D+1)).tocsr()
    a[b-1]=0.
    return diags((a,a),(-1,1),format='csr'),cut,b


def permutation(size,indices):
    assert np.array_equal(indices[indices],np.arange(size))
    return coo_matrix((np.ones(size),(indices,np.arange(size))),shape=(size,size)).tocsr()


def snapshot(D,T,full=True):
    n=2
    _,d=lane(n,full)
    bare,cut,b=line(D,.5)
    size=2*len(d)
    # Basis order is marker position, occupied subset, leaf bit.
    idx=np.arange(size)
    idx[-2:]=[size-1,size-2]
    V=permutation(size,idx)
    data=np.kron(d,np.eye(2))
    K=(kron(bare,eye(size))+kron(cut,V)+kron(eye(D+1),T*data)).tocsr()
    initial=np.zeros(K.shape[0],complex)
    initial[0]=1.
    reads=expm_multiply(-1j*K,initial,start=0.,stop=2.,num=5,traceA=0.)
    flipped=V@expm(-.5j*T*data)[:,0]
    p=np.linalg.norm(flipped[1::2])**2
    errors=[]
    tails=[]
    probabilities=[]
    for j,u in enumerate((1.,1.5,2.),2):
        actual=reads[j].reshape((D+1,size))
        prob=np.linalg.norm(actual[:,1::2])**2
        clock=(-1j)**np.arange(D+1)*np.sqrt(binom.pmf(np.arange(D+1),D,sin(pi*u/4)**2))
        ideal=np.outer(clock,expm(-1j*(u-.5)*T*data)@flipped)
        assert abs(np.linalg.norm(actual)-1)<1e-11
        errors.append(np.linalg.norm(actual-ideal))
        tails.append(np.linalg.norm(clock[:b]))
        probabilities.append(prob)
        assert abs(sqrt(prob)-sqrt(p))<=errors[-1]+1e-13
    if not full:
        assert p==0. and max(probabilities)<1e-27
    return max(errors),max(tails),p,probabilities[0]


def tree(D,T,full):
    # Two identical lanes, two leaf clocks, one parent clock.
    # All sparse graph terms act simultaneously, with no scheduled steps.
    _,d=lane(2,full)
    n=len(d)
    L=D+1
    size=n*n*8
    K=kron(eye(L**3),T*kron(kron(d,eye(n))+kron(eye(n),d),eye(8)))
    indices=np.arange(size)
    a,b,bits=np.unravel_index(indices,(n,n,8))
    controls=[(a==n-1)*4,(b==n-1)*2,((bits&6)!=0)*1]
    for j,center in enumerate((.5,.5,2/3)):
        bare,cut,_=line(D,center)
        left,right=eye(L**j),eye(L**(2-j))
        for part,op in [(bare,eye(size)),(cut,permutation(size,indices^controls[j]))]:
            K=K+kron(kron(kron(left,part),right),op)
    K=K.tocsr()
    K.eliminate_zeros()
    assert (K-K.T).nnz==0
    state=np.zeros(K.shape[0],complex)
    state[0]=1.
    states=expm_multiply(-1j*K,state,start=0.,stop=2.,num=3,traceA=0.)
    ans=[]
    for v in states[1:]:
        assert abs(np.linalg.norm(v)-1)<1e-11
        ans.append(np.linalg.norm(v[1::2])**2)
    return ans


def main():
    if not __debug__:
        raise RuntimeError('Assertions required')
    exterior()
    T=.8
    print('n=2 T=.8. D  max vector error at T,1.5T,2T  error*sqrt(D)/T^4  tail norm  p(leaf=1 at T)/ideal')
    for D in (16,48,144,432,640):
        err,tail,p,obs=snapshot(D,T)
        print('%3d %.6g %.6g %.4g %.6f'%(D,err,err*sqrt(D)/T**4,tail,obs/p))
    assert err<.01 and abs(obs/p-1)<.10
    for t in (.8,.4,.2):
        err,_,p,obs=snapshot(72,t)
        print('D=72 T=%.1f vector error/T^4 %.7g'%(t,err/t**4))
    snapshot(48,.8,False)
    print('Two lanes, D=4, T=.8, snapshot and OR edges on together. Root-one probability at T and 2T.')
    for full in (False,True):
        a,b=tree(4,T,full)
        print(('full' if full else 'deficient')+' %.7g %.7g'%(a,b))
        if full:
            assert 0<a<1 and 0<b<1
        else:
            assert a<1e-26 and b<1e-26
    print('PASS finite determinant, leaf, and simultaneous-tree checks.')


if __name__=='__main__':
    main()
