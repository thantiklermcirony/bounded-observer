"""Bounds for weighted propagation. No measured data."""
from fractions import Fraction as F
from math import sqrt,log,exp,cosh,sinh,asinh
import numpy as np

def near(a,b,tol=2.e-10):np.testing.assert_allclose(a,b,atol=tol,rtol=0)
def growth(p,t):
    return p*cosh(t)+np.hypot(1-p,p*sinh(t))
def rate(p,v):
    if v==1:return -log(p)
    t=asinh((1-p)*v/(p*sqrt(1-v*v)))
    return t*v-log(growth(p,t))
def cap(p,n,d):
    return exp(-n*rate(p,d/n))
def simple(n,p):
    """Two orientations in the alternating swap network on the line."""
    pos=np.zeros(2*n+1)
    pos[n]=1
    neg=np.zeros_like(pos)
    for _ in range(n):
        pos,neg=p*np.roll(pos,1)+(1-p)*neg,p*np.roll(neg,-1)+(1-p)*pos
    return pos+neg
def contact(n,p):
    x={0:F(1)}
    for t in range(n):
        y={}
        for j,r in x.items():
            i=j+1 if (j+t)%2==0 else j-1
            y[i]=y.get(i,F(0))+r*p
            y[j]=y.get(j,F(0))+r*(1-p)
        x=y
    return [x.get(i,F(0)) for i in range(-n,n+1)]

def matrix():
    rng=np.random.default_rng(168)
    tested=0
    for p in (.5,.55,.72,.91,1.):
        for t in (.05,.35,.7,1.1):
            T=np.array([[1-p,p*exp(t)],[p*exp(-t),1-p]])
            near(np.linalg.norm(T,2),growth(p,t))
            for _ in range(12):
                M=rng.normal(size=(6,6))
                M[0:2,4:]=0
                M[4:,0:2]=0
                Q=(M+M.T)/2
                Q=(1-p)*np.eye(6)+p*Q/np.linalg.norm(Q,2)
                W=np.exp(t*np.repeat([0.,1.,2.],2))
                assert np.linalg.norm(W[:,None]*Q/W[None,:],2)<=growth(p,t)+1e-10
                tested+=1
    print(tested,'symmetric block tests. 20 swap pairs attain the one-step norm.')

def paired():
    # Four qubits numbered from the local reader (zero). All operator
    # matrices below act on the entire 256-dimensional observable space.
    from itertools import product
    from functools import reduce
    I=np.eye(2)
    pauli=[I,np.array([[0.,1],[1,0]]),np.array([[0.,-1j],[1j,0.]]),np.diag([1.,-1.])]
    tensor=lambda *a:reduce(np.kron,a)
    idx=list(product(range(4),repeat=4))
    frame=np.array([tensor(*(pauli[j] for j in t)) for t in idx])/4
    basis=frame.reshape(256,-1)
    layers=np.array([2 if t[3] else 1 if t[2] else 0 for t in idx])
    def heis(U):
        R=(U.conj().T@frame@U).reshape(256,-1)@basis.conj().T
        near(R.imag,0)
        return R.real.T
    rng=np.random.default_rng(1681)
    def unit(d):
        return np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
    C=[heis(tensor(unit(4),unit(4))),heis(tensor(I,unit(4),I))]
    Q=(C[0]+C[1])/2
    F=(C[0]-C[1])/2
    near(Q.T@Q+F.T@F,np.eye(256))
    for M in [heis(tensor(unit(2),np.eye(8))),heis(tensor(pauli[1],np.eye(8)))]:
        P=Q.T@M@Q
        D=(C[0].T@M@C[0]+C[1].T@M@C[1])/2
        near(P,D-F.T@M@F)
        near(layers[:,None]*D,D*layers[None,:])
        for t in (.01,.1,.4,.8):
            w=np.exp(t*layers)
            tilted=lambda O:w[:,None]*O/w[None,:]
            limit=exp(t)-1
            assert np.linalg.norm(tilted(F)-F,2)<=limit+1e-10
            assert np.linalg.norm(tilted(P),2)<=1+2*limit*limit+1e-10
    print('Two four-qubit controls. Eight weighted echo bounds and dilation identities.')

def run():
    matrix()
    paired()
    for p in [F(1,2),F(3,4),F(9,10),F(1)]:
        for t in range(1,25):
            x=contact(t,p)
            y=simple(t,float(p))
            near(list(map(float,x)),y)
            assert sum(x)==1 and x[-1]==p**t
            for j,prob in enumerate(y):
                assert prob<=cap(float(p),t,abs(j-t))+1e-12
    print('96 rational contact networks. Exact foremost probability and all endpoint bounds.')
    print('Distance n/2, -log point probability per tick vs predicted limit.')
    for p in (.5,.75,.9):
        estimates=[]
        for n in (32,128,512,2048):
            x=simple(n,p)
            j=-log(x[n+n//2])/n
            assert j>=rate(p,.5)-1e-10
            estimates.append(j)
        print('p=%.2f'%p,*('%.6f'%j for j in estimates),'limit %.6f'%rate(p,.5))
        assert estimates[-1]-rate(p,.5)<.003
    for n in (16,64,256,1024):
        fixed=.99**n
        tuned=(1-.1/n)**n
        assert tuned>=.9-1e-12
        print('n=%4d. Fastest bias with 1%% misses %.8f, 0.1/n misses %.8f'%(n,fixed,tuned))
    print('PASS. Synthetic matrices and exact finite laws only.')
if __name__=='__main__':run()
