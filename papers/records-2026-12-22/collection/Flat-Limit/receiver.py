"""Fixed-coordinate correction for positive symmetric kernels.
Usage: a, q, gain = balance(K); q is the balanced decoder.
Predicts the drop of forward KL against ANY doubly stochastic table.
"""
import numpy as np

def balance(K,tolerance=1e-11,limit=2000):
    K=np.asarray(K,dtype=np.float64)
    if K.ndim!=2 or not K.size or K.shape[0]!=K.shape[1]:
        raise ValueError('Provide one nonempty square matrix.')
    if not np.isfinite(K).all() or K.min()<=0 or not np.allclose(K,K.T,rtol=1e-12,atol=0):
        raise ValueError('Use a strictly positive, symmetric kernel.')
    a=np.ones(len(K))
    for i in range(limit):
        row=a*(K@a)
        if np.max(abs(row-1))<=tolerance:
            gain=np.mean(2*np.log(a)+np.log(K.sum(axis=1)))
            return a,a[:,None]*K*a[None,:],float(gain)
        a/=np.sqrt(row)
    raise ArithmeticError('Balance tolerance was not met.')

def test():
    def KL(t,q):return (t*np.log(t/q)).sum()/len(t)
    def J(t,q):return KL(t,q)+KL(q,t)
    # Three fixed positions. A distinct three-vertex network specifies the target.
    x=np.array([2.62921547,.43925328,-1.61490233])
    K=np.exp(-abs(x[:,None]-x))
    S=np.array([[0,4.693,.017],[4.693,0,3.063],[.017,3.063,0]])
    T=np.linalg.inv(np.eye(3)+np.diag(S.sum(0))-S)
    P=K/K.sum(axis=1,keepdims=True)
    a,Q,gain=balance(K)
    print('forecast %.10f, observed %.10f'%(gain,KL(T,P)-KL(T,Q)))
    print('symmetric before %.10f after %.10f'%(J(T,P),J(T,Q)))
    assert J(T,P)<J(T,Q) and KL(T,Q)<KL(T,P)
    for Y in [T,np.ones((3,3))/3,.5*T+np.ones((3,3))/6]:
        assert abs(KL(Y,P)-KL(Y,Q)-gain)<1e-10
    rng=np.random.default_rng(92)
    for n in range(2,25):
        d=rng.random((n,n));k=np.exp(-2*(d+d.T))
        a,q,g=balance(k)
        assert max(abs(q.sum(1)-1))<1.001e-11 and g>=-1e-11
        # recovery of a symmetric target from only self-normalized comparisons
        weights=np.sqrt(q.diagonal())
        C=q/weights[:,None]/weights
        aa,rec,_=balance(C)
        assert abs(q-rec).max()<1e-10
    print('23 positive kernels and recovery tests passed')
if __name__=='__main__':test()
