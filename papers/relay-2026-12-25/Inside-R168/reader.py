"""Autonomous stationary update on a corridor of three-state sites."""
from itertools import product
from math import log,exp,sqrt
import numpy as np
def near(a,b,tol=1e-10):np.testing.assert_allclose(a,b,rtol=0,atol=tol)

def verify_pair():
    for x,y in [(1.,1/7),(1/7,1/7),(1/7,18.)]:
        single=[[3,6],[1,2]]
        rest=[0,4,5,7,8]
        K=np.zeros((9,9))
        K[rest,rest]=1
        ops=[K]
        for row,w in zip(single,[x/(x+y),y/(x+y)]):
            for col in single:
                K=np.zeros((9,9))
                K[row,col]=sqrt(w)
                ops.append(K)
        near(sum(k.T@k for k in ops),np.eye(9))
        rho=np.diag(np.kron([1,x/2,x/2],[1,y/2,y/2]))/((1+x)*(1+y))
        near(sum(k@rho@k.T for k in ops),rho)
        M=sum(np.kron(k.T,k.T) for k in ops)
        W=np.kron(np.eye(9),rho)
        near(M@M,M)
        near(W@M,M.T@W)
        v=np.zeros(9,dtype=complex)
        v[single[0]]=[.6,.8j]
        state=np.outer(v,v.conj())
        out=sum(k@state@k.T for k in ops)
        for sl,w in zip(single,[x/(x+y),y/(x+y)]):
            near(out[np.ix_(sl,sl)],w*state[np.ix_(single[0],single[0])])
    print('Three edge instruments. Spin block, weighted self-adjointness and projection checked.')
def transition(d,z):
    r=np.full(d,1/8)
    r[[0,-1]]=1/4
    L=np.arange(d)
    P=np.zeros((d+1,d+1))
    P[L,L+1]=r*z[1:]/(z[1:]+z[:-1])
    P[L+1,L]=r*z[:-1]/(z[1:]+z[:-1])
    P+=np.diag(1-P.sum(axis=1))
    return P
def matching(d,z):
    total=np.zeros((d+1,d+1))
    for mask in product((0,1),repeat=d):
        P=np.eye(d+1)
        m=(0,)+mask+(0,)
        for i in range(d):
            if m[i:i+3]==(0,1,0):
                P[i:i+2,i:i+2]=z[i:i+2]/sum(z[i:i+2])
        total+=P/2**d
    return total
def run():
    verify_pair()
    for d in range(2,10):
        z=np.array([1.]+[1/(d-1)]*(d-1)+[18.])
        near(transition(d,z),matching(d,z))
    print('All 1020 proposal patterns over lengths 2 to 9 agree with the one-particle rule.')
    print('Distance, least ticks with reception >=0.8, ticks/d^2, reception, gap*d^2, source cost (nats)')
    for d in [4,8,16,32,64,128,256]:
        z=np.array([1.]+[1/(d-1)]*(d-1)+[18.])
        P=transition(d,z)
        H=np.sqrt(z[:,None]/z[None,:])*P
        near(H,H.T)
        v,R=np.linalg.eigh(H)
        near(v[-1],1)
        v[-1]=1.
        gap=1-v[-2]
        assert v[0]>=-1e-12 and gap>=1/(8*sum(z)*d*(d-1))
        mass=R[0]*R[-1]*sqrt(18)
        def prob(t):return np.dot(v**t,mass)
        lo,hi=0,int(np.ceil(8*sum(z)*d*(d-1)*log(10*sqrt(18))))
        assert prob(hi)>=.8
        while lo+1<hi:
            mid=(lo+hi)//2
            if prob(mid)<.8:lo=mid
            else:hi=mid
        near(np.linalg.matrix_power(P,hi)[0,-1],prob(hi),1.e-8)
        near(np.linalg.matrix_power(P,lo)[0,-1],prob(lo),1.e-8)
        cost=sum(np.log1p(z))+log(2)
        assert prob(hi)>=.8>prob(lo) and cost<=log(76)+1
        assert .8 <= sqrt(np.prod(1+z))*exp(-d*d/(2*hi))
        print('%3d %7d %8.3f %.9f %.6f %.6f'%(d,hi,hi/d**2,prob(hi),gap*d*d,cost))
    print('PASS. Manufactured reversible channel with a distance-dependent stationary profile.')

if __name__=='__main__':run()
