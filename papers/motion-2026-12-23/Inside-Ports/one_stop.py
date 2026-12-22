"""Reference-only test. Conventions in parity.py, ordering data then helper."""
from parity import *
from math import asin
t0=2*asin(1/sqrt(6))/pi
v=p*(z-.5)/sqrt(.75)
def limit(t):
    return .75*np.sin(pi*t/2)**2*np.cos(pi*t)**2
def group(t,g):
    H,_,_=gadget(g)
    e,U=np.linalg.eigh(H)
    a=np.einsum('bij,bj,bj->bi',U,U[:,0,:],phase(t,e))
    return np.linalg.norm((v*phase(-t,goal))@a)**2
def pair_read(t):
    return abs(v@phase(t,pair-goal))**2
def joint(E,U,t):
    d=len(E)//8
    # Project only the two three-bit registers. Each helper output remains an orthogonal channel.
    A=((U*phase(t,E))@U.conj().T).reshape(8,d,8,d)
    diag=np.array([A[i,:,i,0] for i in range(8)])
    return np.linalg.norm((v*phase(-t,goal))@diag)**2
def model():
    assert abs(sum(v))<1e-13 and abs(limit(t0)-1/18)<1e-13
    print('Stop at %.12f. Bound %.12f.'%(t0,limit(t0)))
    X=np.array([[0.,1],[1,0]]);Y=np.array([[0.,-1j],[1j,0]]);Z=np.diag([1.,-1.])
    U0=np.kron(X,np.eye(4))/2
    for t in np.linspace(0,.5,61):
        assert abs(joint(*np.linalg.eigh(U0),t)-limit(t))<1e-12
        assert pair_read(t)+1e-12>=limit(t)
    print('Simple one-site rotation attains the lower curve at 61 times.')
    print('Pair passing at the end gives %.12f. Unchanged record gives %.12f.'%
          (pair_read(t0),abs(v@phase(-t0,goal))**2))
    for g in [1,2,4,8,16,32]:
        H,_,_=gadget(g)
        full=np.zeros((16,16))
        for i,m in enumerate(H):full[2*i:2*i+2,2*i:2*i+2]=m
        r=group(t0,g)
        assert abs(joint(*np.linalg.eigh(full),t0)-r)<1e-11
        print('Wide control g',g,'dark event %.12f'%r)
    rng=np.random.default_rng(3901)
    P=[np.eye(2),X,Y,Z];basis=[]
    # Any helper coupling to at most two of the three data systems. Include the identity.
    for ids in product(range(4),repeat=4):
        if sum(i>0 for i in ids[:3])<=2:
            B=np.ones((1,1))
            for i in ids:B=np.kron(B,P[i])
            basis.append(B)
    for i in range(240):
        J=np.einsum('i,ijk->jk',rng.normal(size=len(basis)),np.array(basis))
        e,U=np.linalg.eigh(J)
        e=(e-e[0])/np.ptp(e)-.5
        for t in [t0,.125,.375,.499]:
            assert joint(e,U,t)>=limit(t)-1e-11
    print('240 dense Hermitian controls with a helper, 960 direct tests passed.')
    odds=Q(1,18)-Q(1,200)
    for n in (512,768,1024):
        a=binom(n,12,odds)
        b=1-binom(n,12,Q(1,100))
        print('At most 12 events in',n,'trials. False flag %.10f, miss %.10f'%(float(a),float(b)))
        if n==512:assert a<Q(2,1000) and b<Q(3,1000)
    # A convenient, slightly mistimed setting.
    assert limit(.267)>0.0555 and limit(.269)>0.0555
    print('Setting between .267 and .269 gives at least .0555 by monotonicity on either side.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    model()
