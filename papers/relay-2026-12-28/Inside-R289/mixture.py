"""R289. Width hidden in a scalar return. Independent finite checks."""
import numpy as np
from itertools import product

def build(x):
    n=len(x)
    A=np.eye(n)
    B=np.zeros((n,n))
    P=np.block([[A,B],[B,B]])
    f=np.vstack([np.diag(np.sqrt(x)),np.diag(np.sqrt(1.-np.asarray(x)))])
    Q=f@f.T
    return P,Q

def audit(x):
    P,Q=build(x)
    d=len(x)
    np.testing.assert_allclose(Q@Q,Q,atol=2.e-14)
    a=np.trace(P@Q)/d
    u=P@Q@P-a*P
    b=np.trace(P@Q@P@Q)/d
    assert abs((b-a*a)-np.linalg.norm(u)**2/d)<2.e-13
    assert abs(b-np.mean(np.array(x)**2))<2.e-13
    for k in range(1,11):
        w=np.trace(np.linalg.matrix_power(P@Q,k))/d
        assert abs(w-np.mean(np.array(x)**k))<2.e-13
    assert np.max(np.abs(np.asarray(x)-a))<=np.sqrt((d-1)*max(0,b-a*a))+1.e-7
    return a,b,np.linalg.norm(u,ord=2)

if __name__=='__main__':
    for z in (0,.1,.5,.99,1):
        for n in range(1,17):
            a,b,v=audit([z]*n)
            assert abs(b-a*a)<1.e-12 and v<1.e-12
    a,b,v=audit([.5,.5]);A,B,V=audit([0,1])
    print('Two hidden levels                       mean      repeat    worst deviation')
    print('Each branch half-yes              %10.6f  %10.6f  %10.6f'%(a,b,v))
    print('One always yes, one always no     %10.6f  %10.6f  %10.6f'%(A,B,V))
    assert abs(a-A)<1.e-12 and abs(B-b-.25)<1.e-12
    tests=0
    for x in product([0,.125,.5,.75,1],repeat=4):
        audit(x);tests+=1
    print('80 uniform tests and',tests,'four-level mixtures checked, ten moments each.')
    print('n      mean        dispersion    worst deviation')
    for n in [2,4,8,16,32,64]:
        a,b,v=audit([1]+[0]*(n-1))
        assert abs(v*v-(n-1)*(b-a*a))<1.e-11
        print('%d   %.7f   %.7f     %.7f'%(n,a,b-a*a,v))
