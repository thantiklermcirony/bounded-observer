"""Check the finite penalty in Clipping.md. Purely local numerical controls."""
from fractions import Fraction as F
from math import factorial, sin
import numpy as np
from pressure import Model

def exact():
    lam,K,d=F(129,20),F(6,7),F(3,2)
    def polynomial(x,k):
        return sum((-1)**i*x**(2*i+1)/factorial(2*i+1) for i in range(k+1))
    y,a=F(253,100),F(419,1000)
    low=polynomial(y/2,3)
    assert low>0
    gain=4*lam*K*a*(1-a)*low**2-y*(1+d*K*a)
    assert gain>F(1002,1000)
    y=F(9,5)
    assert 2*(1-(y/2)**2/2)>1
    high=polynomial(y/2,2)
    q=lam*high**2
    assert 4*q>d*y
    bound=q-d*y/2+(d*y)**2/(16*q)-y
    assert 0<bound<F(924,1000)
    theta=F(99,100)
    coeff=max(lam,lam**3*(K/(1+y))**2)/(7*theta**3)
    assert coeff<F(371,100)<4
    print('Rational gain lower bound at 6.45                %.9f'%gain)
    print('Rational small-width return upper bound          %.9f'%bound)
    print('Rational tail coefficient upper bound            %.9f'%coeff)
    print('Positive margin with fee 4                       %.9f'%(4-coeff))

dag=lambda A:A.conj().T
def clip(A):
    u,s,v=np.linalg.svd(A,full_matrices=False)
    return (u*np.minimum(1,s))@v
def weight(A,s):
    return float(np.sum(abs(A)**2,axis=0)@s)
def singular(B,s):
    w,v=np.linalg.eigh(dag(B)@B)
    return np.clip(w,0,1),s@(abs(v)**2)
def demonstrate():
    # Weight-shifting contraction for which singular-value clipping destroys nilpotence.
    B=np.zeros((6,6))
    B[1:3,0]=np.array([1,1])/np.sqrt(2)
    B[3:5,1:3]=np.diag([1,.5])
    B[5,3:5]=np.array([1,-2])/np.sqrt(5)
    orig=np.linalg.norm(np.linalg.matrix_power(B,3))
    new=np.linalg.norm(np.linalg.matrix_power(clip(3*B),3))
    assert orig<1e-12 and abs(new-1/np.sqrt(10))<1e-12
    print('Zero original cube. Norm of clipped cube         %.9f'%new)

def check_products():
    rng=np.random.default_rng(845426)
    count=0
    for _ in range(500):
        r=rng.uniform(.1,.95)
        n0=rng.integers(1,5,size=6)
        a=np.repeat(np.arange(6),n0)
        s=r**a
        s/=s.sum()
        n=len(a)
        B=(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))*(a[:,None]==1+a[None,:])
        B/=np.linalg.norm(B,ord=2)
        assert np.linalg.norm(s[:,None]*B-r*B*s[None,:])<1e-12
        threshold=rng.uniform(.03,.95)
        Z=B/np.sqrt(threshold)
        W=clip(Z)
        one=weight(W,s)
        w,probs=singular(B,s)
        k=sum(probs[w>=threshold])
        weak=(probs[w<threshold]@w[w<threshold])
        assert abs(one-k-weak/threshold)<1.e-10
        for j in (2,3,4,5):
            Y=np.linalg.matrix_power(Z,j-1)
            L=clip(Z@Y)
            middle=weight(W@clip(Y),s)
            assert weight(L,s)>=middle-1.e-8
            assert middle>=weight(clip(Y),s)-r**(1-j)*(1-one)-1.e-8
            A=sum(r**(-i) for i in range(j))
            tail=weight(np.linalg.matrix_power(B,j),s)
            assert one<=1-1/A+tail/(threshold**j*A)+1.e-8
            count+=1
    print('Weighted product inequalities on rectangular blocks',count)

def check_slacks():
    base=Model(.5,3,2)
    lam,p,c,y,a=base.efficient(1.)
    K=base.K
    z=p/K
    phi=(1+y)/K
    lower=phi/(7*z**3)
    print('Break-even price %.9f, optimal transfer factor %.9f'%(lam,z))
    print('Necessary fee from the longer ladder             %.9f'%lower)
    for D in range(4,15):
        alt=Model(.5,D,2)
        pa,ca=alt.table(y,a)
        tail=(1-.5**(D-3))/(1-.5**D)*z**3
        assert abs(lam*pa-ca-1-lower*tail)<1.e-10
    count=0
    for D in range(2,10):
        alt=Model(.5,D,2)
        for u in list(np.linspace(.1,5,45))+[y]:
            phihat=min(lam,(1+u)/K)
            threshold=.99*phihat/lam
            if u>1.8:assert phihat/(7*threshold**3)<3.71
            for tilt in list(np.linspace(.005,.995,42))+[a]:
                p1,c1=alt.table(u,tilt)
                zi=4*tilt*(1-tilt)*sin(u/2)**2
                tail=0 if D<=3 else (1-.5**(D-3))/(1-.5**D)*zi**3
                k=alt.K if zi>=threshold else 0.
                weak=0 if zi>=threshold else p1
                L=K+tail/(7*threshold**3)-k-weak/threshold
                assert L>=-1.e-10
                active=k*(phihat-lam*zi+base.d*tilt*u)
                inactive=(alt.K-k)*base.d*tilt*u
                bal=[1+u-K*phihat,active,inactive,phihat*L,
                     (phihat/threshold-lam)*weak,(4-phihat/(7*threshold**3))*tail]
                loss=1+c1-lam*p1+4*tail
                assert abs(sum(bal)-loss)<1.e-9 and loss>=-1.e-10
                if u<=1.8:
                    assert loss>.07
                else:
                    assert min(bal)>-1.e-9
                count+=1
    print('Signed loss identities on tilted ladders',count)

if __name__=='__main__':
    exact()
    demonstrate()
    check_products()
    check_slacks()
