"""R573. Two races, on the flat meshes used by the inverse.
Only four bits per match enter the final estimator. Data are synthetic.
"""
from math import log, sqrt
import numpy as np
from conformal import triangulate
from inverse import regge_block, inverse_block

def mesh(d,n,seed):
    rng=np.random.default_rng(seed)
    M=np.linalg.cholesky(np.eye(d)-np.ones((d,d))/(d+1))
    M=M@(np.eye(d)+rng.normal(size=(d,d))*.025)
    X=rng.random((n,d))@M
    return X,M

def read(X,M,contrast):
    data=triangulate(X,M)
    K=regge_block(X,M,data,np.zeros(len(M)))
    S=inverse_block(K,True).real
    b=np.zeros(len(X))
    b[contrast[0]]=1
    b[contrast[1]]=-1
    v=b@S@b
    assert v>0
    return abs(np.linalg.det(M)),v,data[0]

def rooms(d,n,seed):
    X,M=mesh(d,n,seed)
    samples=[]
    for i,(s,a,b) in enumerate([(1.65,0,1),(1.25,1,2),(.67,0,2),(.85,2,4)]):
        x,Rx,Lx=read(X,M,(a,b))
        y,Ry,Ly=read(X*s,M*s,(a,b))
        assert Lx==Ly
        r=y/x
        assert abs(log(Rx/Ry)/log(r)-(d-2)/d)<1.e-7
        samples.append((r,Rx,Ry))
    print('d',d,'contrast variance pairs from angular Hessians')
    for r,rx,ry in samples:
        print('  volume ratio %.6f variances %.6f %.6f'%(r,rx,ry))
    return np.array(samples)

def expected(p,q):
    return (2*p-1)*(q*q*(1-p)-(1-q)**2*p)

def bits(B,D,X,Y):
    # D is the independent direction bit.
    return (2*D-1)*(X*Y*(1-B)-(1-X)*(1-Y)*B)

def simulated(rng,m,z,noise=0.,meter=1.,gain=0.):
    r,rx,ry=z.T
    rx=rx+noise
    ry=ry*r**(-gain)+noise
    p=r**meter/(1+r**meter)
    q=rx/(rx+ry)
    expected_score=np.mean(expected(p,q))
    idx=rng.integers(0,len(p),m)
    def B():
        return (rng.random(m)<p[idx]).astype(np.int8)
    def C():
        # Each energy uses two fresh squared independent Gaussian readings.
        def energy(v):
            return v[idx]*(rng.standard_normal(m)**2+rng.standard_normal(m)**2)
        return (energy(rx)>energy(ry)).astype(np.int8)
    scores=bits(B(),B(),C(),C())
    assert abs(scores.mean()-expected_score)<radius
    plus=int((scores==1).sum())
    minus=int((scores==-1).sum())
    return expected_score,scores.mean(),plus,minus

m=1_200_000
radius=sqrt(2*log(2*6/.01)/m)
if __name__=='__main__':
    three=rooms(3,6,572840)
    four=rooms(4,7,573840)
    rng=np.random.default_rng(573422)
    cases=[('3D',three,{},-1),('4D',four,{},0),('4D fixed noise',four,{'noise':.4},-1),
           ('3D powered meter',three,{'meter':2/3},0),
           ('3D drifting gain',three,{'gain':1/6},0),
           ('4D drifting gain',four,{'gain':.20},1)]
    print('independent matched sets per case',m,'simultaneous 99%% radius %.7f'%radius)
    for label,z,kw,sign in cases:
        mu,estimate,plus,minus=simulated(rng,m,z,**kw)
        print('%-21s population % .7f observed % .7f'%(label,mu,estimate))
        print('   retained +',plus,'-',minus,'discarded',m-plus-minus)
        if sign==0:
            assert abs(mu)<1e-8 and abs(estimate)<radius
        else:
            assert estimate*sign>radius and mu*sign>0
    # A repeated volume coin is a biased shortcut, even under exact balance.
    t=1.5
    p,q=t*t/(1+t*t),t/(1+t)
    assert abs(expected(p,q))<1e-14
    reused=-(q*q*(1-p)+(1-q)**2*p)
    print('reuse of same volume coin at r=2.25, null shifted to %.7f'%reused)
    assert reused<-.2
    # General exponent sign checks, independent of the two mesh tests.
    for d in range(3,15):
        for r in (.05,.5,1,2,7):
            o=r**(1-2/d)
            mu=expected(r/(1+r),o/(1+o))
            if r==1 or d==4: assert abs(mu)<1e-12
            else: assert mu*(d-4)>0
    print('60 analytic sign controls passed')
