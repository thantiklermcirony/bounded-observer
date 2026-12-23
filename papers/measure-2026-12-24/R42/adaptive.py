"""Test the exact two-use bound on coherent adaptive protocols with an extra register.
The block trace uses the explicit unitaries. The predicted difference is obtained
by fixing each wait to half a run and multiplying by the two sine factors.
"""
from control import device
from motion import np,pi,ev,x,y,z,X
from math import sqrt
from itertools import product

def propagate(F,t,r):
    A=np.kron(np.diag(np.exp(-2j*pi*t*(1+x+y*z)/4)),np.eye(4))@ev(F,t)
    B=A.reshape(8,4,8,4)
    return np.kron(np.eye(r),B.reshape(32,32))

def output(A,B,V,psi):
    U=B@np.kron(V,np.eye(4))@A
    q=U@np.kron(psi[:,None],np.eye(4))
    q=q.reshape(-1,4,4)
    return np.einsum('ajk,bjk->ab',q,q.conj())/4

def delta(t,u,V,psi):
    r=len(psi)//8
    pairs=[(propagate(device(a),t,r),propagate(device(a),u,r)) for a in (False,True)]
    return output(*pairs[1],V,psi)-output(*pairs[0],V,psi)

def size(D):return np.abs(np.linalg.eigvalsh(D)).sum()/2

def run():
    rng=np.random.default_rng(4203)
    a,b=np.eye(8)[:2]
    plus=(a+b)/sqrt(2)
    minus=(a-b)/sqrt(2)
    swap=np.kron(np.eye(4),X)
    n=0
    for t,u in product([0,.05,.2,.25,.4,.5,.8],repeat=2):
        f=(np.sin(pi*t)*np.sin(pi*u))**2
        d=delta(t,u,swap,plus)
        assert abs(minus@d@minus-f)<2e-12
        assert abs(size(d)-f)<2e-12
        n+=1
    print(n,'ordered time pairs. The swap and minus test attain the bound.')
    n=0
    ratio=0
    for r in (1,2,4):
        m=8*r
        for k in range(24):
            V=np.linalg.qr(rng.normal(size=(m,m))+1j*rng.normal(size=(m,m)))[0]
            p=rng.normal(size=m)+1j*rng.normal(size=m)
            p=p/np.linalg.norm(p)
            t,u=rng.uniform(.04,.96,2)
            f=(np.sin(pi*t)*np.sin(pi*u))**2
            d=delta(t,u,V,p)
            base=delta(.5,.5,V,p)
            assert abs(d-f*base).max()<1e-12
            assert size(d)<=f+1e-12
            ratio=max(ratio,size(d)/f)
            n+=1
    print(n,'random intermediate unitaries with reference dimensions 1, 2, 4.')
    print('Largest sampled trace distance / exact limit %.6f'%ratio)
    for total in [0,.25,.5,.75,1]:
        print('Total wait %.2f   best equal-prior success %.9f'%(total,(1+np.sin(pi*total/2)**4)/2))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    run()
