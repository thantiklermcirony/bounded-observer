"""One exponential wait per correlation. Synthetic operators and exact fit."""
from itertools import permutations,combinations
from math import ceil,log,exp
import numpy as np
from scipy.linalg import expm
from scipy.stats import binom

n=4
I=np.eye(n)
Id=np.eye(n*n)
def swap(i,j):
    P=I.copy()
    P[[i,j]]=P[[j,i]]
    return P
S=[swap(i,j) for i,j in combinations(range(n),2)]
P=np.stack([I[:,p].reshape(-1) for p in permutations(range(n))],axis=1)
def gen(H):
    return 1j*(np.kron(H,I)-np.kron(I,H.T))
def scalar(X,Y):
    return np.vdot(X,Y).real/(n*X.shape[1])
def close(a,b):
    assert np.allclose(a,b,atol=2e-10,rtol=1e-10)

Js=np.array([.9,.1,.2,.0,.7,.0])
H=sum(c*A for c,A in zip(Js,S))
chiral=1j*(S[0]@S[1]-S[1]@S[0])
mix=np.outer(I.ravel(),I.ravel())/n-Id
print('n=4 permutation representation, natural sites, normalized trace')
for label,L in [('pair',gen(H)),('extra',gen(H+.35*chiral)),
                ('loss',gen(H)+.3*mix),('fast',gen(600*H))]:
    rate=1.3
    R=np.linalg.inv(Id-L/rate)
    X=[gen(A)@P/rate for A in S]
    def q(J):
        C=sum(w*Y for w,Y in zip(J,X))
        Z=R@(P-C)
        score=1-scalar(P+C,Z)
        diss=-scalar(Z,L@Z)/rate
        close(score,scalar(P-Z,P-Z)+diss)
        assert diss>=-2e-10 and score>=-2e-10
        return score
    K=np.array([[scalar(x,R@y) for x in X] for y in X])
    K=(K+K.T)/2
    g=np.array([scalar(P,R@x)-scalar(x,R@P) for x in X])
    assert np.linalg.matrix_rank(K,tol=1e-10)==5
    fit=-.5*np.linalg.pinv(K,rcond=1e-11)@g
    cost=q(fit)
    close(cost,q(np.zeros(6))+g@fit+fit@K@fit)
    close(q(fit+1.25),cost)
    if label=='pair':
        close(fit,Js-Js.mean())
        close(cost,0)
    if label in ('loss','extra'):
        assert cost>.01
    ref=gen(H)
    Om=np.ptp(np.linalg.eigvalsh(H))
    zeta=q(Js)
    lossmax=0
    for t in np.linspace(0,2,41):
        a,b=expm(t*L),expm(t*ref)
        v=np.column_stack([P,expm(1j*(S[3]+.6*S[0])).ravel()])
        err=max(np.sum(np.abs((a-b)@v)**2,axis=0))/n
        C=(rate*t)**2+(2+Om*t)**2
        corr=scalar(b@P,a@P)
        assert err<=4*(1-corr)+1e-8
        assert 2*(1-corr)<=C*zeta+1e-8
        lossmax=max(err,lossmax)
    print('%5s rank 5 min-Q %.7f reference-Q %.7f largest sampled error^2 %.7f'%(
        label,abs(cost),abs(zeta),lossmax))
    if label=='pair':
        print('minimum-norm representative',' '.join('%.6f'%x for x in fit))

# Single-read experiment. rate=1, candidate +swap/2.
A=.5*S[0]
C=gen(A)@P
trials=1500
for sign in [1,-1]:
    R=np.linalg.inv(Id-sign*gen(A))
    val=1-scalar(P+C,R@(P-C))
    close(val,0 if sign==1 else 2/3)
    # Independently expand the score into randomized coherent path pairs.
    def terms(U,branch):
        return [(1,U),(.5j*branch,S[0]@U),(-.5j*branch,U@S[0])]
    mean=0
    for v in P.T:
        for a,X in terms(v.reshape(n,n),1):
            for b,Y in terms(v.reshape(n,n),-1):
                z=np.vdot(X.ravel(),R@Y.ravel())/n
                expected=(np.conj(a)*b*z).real/abs(a*b)
                assert abs(expected)<=1+1e-10
                mean+=expected*abs(a*b)/4/P.shape[1]
    close(1-4*mean,val)
    # negative sign gives score +5, positive sign gives -3
    neg=(val+3)/8
    cut=625
    err=(binom.sf(cut-1,trials,neg) if sign==1 else binom.cdf(cut-1,trials,neg))
    print('sign %+d Q %.8f negative outcome %.8f exact error %.8g'%(sign,abs(val),neg,err))
bound=exp(-2*trials*(1/3-.01)**2/8**2)
assert bound<.01
print('1500-trial error bound at 0.01 score bias %.8g'%bound)
print('example whole-interval certificate cost',ceil(2*4**2*log(100)/(0.1**2/20)**2))
