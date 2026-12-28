"""R320 static two-rate experiment. Direct inverses and independent bounds."""
from math import comb, sqrt, pi
import numpy as np
assert __debug__


def paired(n):
    assert n>0 and n & (n-1)==0
    a=b=np.ones(1,dtype=int)
    while len(a)<n:
        a,b=np.r_[a,b],np.r_[a,-b]
    f=np.r_[a,b,a,-b,-a,b,-a,-b]
    assert sum(f)==0
    assert all(f@np.roll(f,j)==0 for j in range(1,n+1))
    from collections import Counter
    windows=Counter(tuple(np.roll(f,-j)[:n+1]) for j in range(len(f)))
    assert all(windows[tuple(-np.array(k))]==v for k,v in windows.items())
    return f


def parity(d,odd=False):
    m=np.arange(int(odd),2*d+1,2)
    def choose(a,b):return comb(a,b) if 0<=b<=a else 0
    def coef(v,j):return sum((-1)**i*choose(v,i)*choose(2*d-v,j-i) for i in range(j+1))
    U=np.array([[coef(v,j)*sqrt(comb(2*d,v)/2**(2*d-1)/comb(2*d,j))
                 for j in range(d)] for v in m])
    assert np.linalg.norm(U.T@U-np.eye(d))<2e-13
    return (m-d)/2,U


def ordered(A,B):
    assert np.linalg.eigvalsh(A-B)[0]>=-6.e-12


def matrix(x,U,r,code=None):
    """Repeated rows at one label form a single matrix effect."""
    L=len(r)
    d=U.shape[1]
    I=np.eye(d)
    labels=np.unique(x)
    Q=np.array([U[x==a].T@U[x==a] for a in labels])
    assert np.linalg.norm(Q.sum(axis=0)-I)<3e-12
    assert np.allclose((labels-labels[0])%1,0)
    shifts=(labels-labels[0]).astype(int)
    D=np.einsum('i,ijk->jk',labels,Q)
    S=I-(Q@Q).sum(axis=0)
    rr=r[(np.arange(L)[:,None]+shifts)%L]
    A=np.einsum('sx,xij->sij',1/rr,Q)
    compliance=np.mean(np.linalg.inv(A),axis=0)
    M=r.mean()*I-compliance
    W=np.linalg.qr(U,mode='complete')[0][:,d:]
    rs=r[(np.arange(L)[:,None]+(x-labels[0]).astype(int))%L]
    B=W.T@(rs[:,:,None]*U)
    C=W.T@(rs[:,:,None]*W)
    m2=np.mean(B.transpose(0,2,1)@np.linalg.solve(C,B),axis=0) if W.size else np.zeros_like(M)
    assert np.linalg.norm(M-m2)<4e-12
    T=np.linalg.inv(compliance)
    h=1/r.mean()
    ordered(T-h*I,h*h*M)
    ordered(h/min(r)*M,T-h*I)
    H=D@Q-labels[:,None,None]*Q
    residual=(H.transpose(0,2,1)@H).sum(axis=0)
    V=np.einsum('i,ijk->jk',labels**2,Q)-D@D
    ordered(np.linalg.norm(V,2)*S,residual)
    e,Y=np.linalg.eigh(D)
    trig=np.sin if labels[0]%1==0 else np.cos
    ordered(residual,(Y*(trig(pi*e)/pi)**2)@Y.T)
    if code is not None:
        b=code
        F=np.einsum('sx,xij->sij',(rr-1)/b,Q)
        H=I-F@F
        assert np.linalg.norm(H.mean(axis=0)-S)<4e-12
        assert np.linalg.norm(M-b*b*np.mean(H@np.linalg.inv(I-b*b*(F@F)),axis=0))<4e-12
        ordered(M,b*b*S)
        ordered(b*b*S@np.linalg.inv((1-b*b)*I+b*b*S),M)
    return M,S,D


def mix(d,rng):
    # Mixtures of rotated rules. First moments match before perturbation.
    us=[np.linalg.qr(rng.normal(size=(d,d)))[0] for j in range(3)]
    p=rng.dirichlet(np.ones(3))
    result=[]
    for odd in [False,True]:
        x,U=parity(d,odd)
        result.append((np.tile(x,3),np.vstack([sqrt(v)*U@O for v,O in zip(p,us)])))
    return result


def evaluate(pair,R,b,f):
    M=S=0.
    Ds=[]
    for x,U in pair:
        m,s,D=matrix(x,U,1+b*f,b)
        Ds.append(D)
        M=M+m
        S=S+s
        t=-b
        v=np.ones(len(f))
        v[0]=1/(1+t)
        l,_,_=matrix(x,U,v)
        ordered(l,t*t/((1+t)*max(1,1+t)*len(f))*s)
        ordered(t*t/((1+t)*min(1,1+t)*len(f))*s,l)
    delta=np.linalg.norm(Ds[0]-Ds[1],2)
    bound=(1-np.sin(pi*min(.5,delta)))/(pi*R)**2
    assert np.linalg.eigvalsh(S)[0]>=bound-2.e-12
    assert np.linalg.eigvalsh(M)[0]>=b*b*bound-2.e-12
    return M,S

if __name__=='__main__':
    rng=np.random.default_rng(320)
    count=0
    for d in range(1,11):
        f=paired(2**(d-1).bit_length())
        for b in [.125,.5,.8]:
            for rep in range(4):
                pair=mix(d,rng)
                if d>1 and rep%2:
                    x,U=pair[0]
                    R=np.eye(d)
                    a=.075
                    R[:2,:2]=[[np.cos(a),np.sin(a)],[-np.sin(a),np.cos(a)]]
                    pair[0]=x,U@R
                evaluate(pair,d/2,b,f)
                count+=1
    print(count,'matched or perturbed mixed pairs, d = 1..10, all matrix comparisons passed.')
    print('Two layer rates 2 and 2/3 in equal counts. Same force before and after reordering.')
    print('d   L   universal floor    alternate min   paired min     first channel     paired trace')
    for d in [1,2,3,4,6,8,10,16]:
        f=paired(2**(d-1).bit_length())
        pair=[parity(d,o) for o in [False,True]]
        M,S=evaluate(pair,d/2,.5,f)
        alt=(-1.)**np.arange(len(f))
        Z=sum(matrix(x,U,1+.5*alt)[0] for x,U in pair)
        assert np.linalg.matrix_rank(Z,tol=1e-11)==1
        assert np.linalg.eigvalsh(M)[0]>0
        print('%2d %3d %.10f   %.10f     %.10f    %.10f      %.10f'%(
               d,len(f),1/(pi*d)**2,max(0,np.linalg.eigvalsh(Z)[0]),
               np.linalg.eigvalsh(M)[0],M[0,0],np.trace(M)))
        if d==4:
            assert abs(Z[1,1])<1e-13
            print('  d=4, second channel. Alternating %.12f   paired %.12f'%(abs(Z[1,1]),M[1,1]))
            print('  paired eigenvalues',' '.join('%.12f'%a for a in np.linalg.eigvalsh(M)))
            print('  rates, + means 2/3, - means 2',''.join('+' if z>0 else '-' for z in f))
    unit=np.ones((1,1))
    for z in [0.,.5]:
        m,_,_=matrix(np.array([z]),unit,1+.5*paired(2))
        assert abs(m.item())<1.e-13
    print('Unequal centroid control with two point samples has zero deficit.')
