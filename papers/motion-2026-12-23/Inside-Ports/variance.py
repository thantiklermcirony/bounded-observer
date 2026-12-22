"""R39. Second-moment version of the witness. Includes the saturating hidden helper."""
from one_stop import *
from math import acos,cos,sin
def prediction(M,t):
    a=pi/2*sqrt((1-t)**2+16*t*t*M)
    return .75*cos(a)**2 if a<pi/2 else 0.
def saturate(M,t):
    assert 0<t<=1 and M>=0
    # Reversible map that flips the first bit and saves its previous parity with the second.
    G=np.zeros((8,8))
    for i,(a,b,c) in enumerate(words):
        G[words.index((-a,a*b,c)),i]=1
    assert np.all(G@G.T==np.eye(8)) and np.trace(G)==0
    J=np.diag([b*c for a,b,c in words])
    assert np.allclose(G.T@J@G,np.diag(z))
    assert np.allclose(G,np.kron(G[::2,::2],np.eye(2)))
    m=min(M,(2/t-1)/16)
    d=(1-t)/(2*t)
    # data first, helper last. No term need look at all three data sites.
    H=np.kron(sqrt(m)*G,[[0.,0.],[1.,0.]])
    H=H+H.T-np.kron(d*J,[[0.,0.],[0.,1.]])
    assert np.allclose(H,H.T)
    P=H[::2,::2]; mean=np.trace(P)/8
    var=np.trace((H@H)[::2,::2])/8-mean**2
    assert np.isclose(mean,0.) and np.isclose(var,m)
    return H
def tests():
    D=[0.,1/64,1/16,1/8,3/16,1/4,1/2,1.,4.,16.]
    cases=0
    for M in D:
        u=1/(1+16*M)
        H=saturate(M,u)
        e,V=np.linalg.eigh(H)
        print('M %.6f stop %.9f sharp %.9f width %.9f'%(M,u,prediction(M,u),np.ptp(e)))
        for t in [u,*np.arange(1,101)/100]:
            J=saturate(M,t)
            a=joint(*np.linalg.eigh(J),t)
            assert abs(a-prediction(M,t))<2e-12
            assert a<=prediction(M,u)+2e-12
            cases+=1
    print(cases,'direct 16-dimensional attainments with no readout of the helper.')
    # Independent unconstrained 2-data-site terms and helper, noncommuting.
    rng=np.random.default_rng(3939)
    P=[np.eye(2),np.array([[0.,1],[1,0]]),np.array([[0.,-1j],[1j,0]]),np.diag([1.,-1.])]
    basis=[]
    for ids in product(range(4),repeat=4):
        if all(i>0 for i in ids[:3]):continue
        H=np.ones((1,1))
        for i in ids:H=np.kron(H,P[i])
        basis.append(H)
    for j in range(160):
        A=np.einsum('k,kij->ij',rng.normal(size=len(basis)),np.array(basis))
        A-=np.trace(A[::2,::2])/8*np.eye(16)
        M=10**rng.uniform(-2,0)
        A*=sqrt(M/(np.trace((A@A)[::2,::2]).real/8))
        for t in (rng.uniform(.01,1),1/(1+16*M)):
            assert joint(*np.linalg.eigh(A),t)+1e-12>=prediction(M,t)
    print('320 seeded dense alternatives satisfy the variance bound.')
    assert abs(prediction(1/16,.5)-.75*cos(pi/(2*sqrt(2)))**2)<1e-14
    # At half a run, a lower bound on the variance inside the pair class.
    for q in [0,.01,.05]:
        lower=((2*acos(sqrt(4*q/3))/pi)**2-.25)/4
        print('Event upper %.4f requires variance at least %.9f at halfway.'%(q,lower))
        assert abs(prediction(lower,.5)-q)<1e-12
    for g in [1,2,4,8]:
        H,_,_=gadget(g)
        mu=H[:,0,0].mean()
        M=(H@H)[:,0,0].mean()-mu**2
        assert M==5/16+2*g*g
        print('Broad auxiliary model g',g,'uniform variance',M)
    # Certified finite trial example for the variance version, with a conservative 14% null.
    alpha=binom(192,10,Q(14,100))
    powerloss=1-binom(192,10,Q(1,100))
    assert alpha<Q(1,1000) and powerloss<Q(1,1000)
    print('192 trials, at most 10 events, rate .14 or .01. Tails %.10f and %.10f.'%(float(alpha),float(powerloss)))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    tests()
