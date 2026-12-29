"""Stationary mixed-input word test and algebra checks. No hardware inputs."""
import numpy as np
from words import example,compare,adj,components,apply,flow,kron,I,norm,close
from recover import polar
from itertools import product


def check(U,v,n):
    N = len(v)
    rho = v@adj(v)
    close(U@kron(I(2),rho),kron(I(2),rho)@U)
    A0,B0,_ = components(U)
    K = A0,B0
    def size(A):
        return norm(A@v)
    A,B = polar(A0),polar(B0)
    s = sum(1-size(X)**2 for X in K)
    e = 0.
    for b,c in product((0,1),repeat=2):
        q = (apply(K,[1,b,c])+(-1)**b*apply(K,[0,b,1-c]))/2
        e += max(0.,1-size(q)**2)
    e = 2*np.sqrt(e)
    assert s<=e*e/8+1e-10
    R = adj(A)@B
    S = adj(A)@R@A
    T = adj(A)@S@A
    r = (1+6/np.sqrt(8))*e
    assert max(size(X) for X in (R-T,T@R-I(N),S@R+T@S))<=r+1e-10
    assert max(abs(np.trace(rho@X)) for X in (R,S,S@R,adj(R)@S))<=r+1e-10
    trace,_,eta,_ = compare(U,v,n)
    assert eta<=(3+22/np.sqrt(8))*e+1e-10
    assert trace<=(2*n+10)*e+1e-10
    return e,trace


if __name__ == "__main__":
    count = positive = 0
    for d in (1,2,3):
        v = I(2*d)/np.sqrt(2*d)
        ideal = example(d)
        for n in (3,5,10):
            for eps in (0.,1e-5,.0002,.1,1.):
                U = flow(4*d,eps)@ideal
                e,trace = check(U,v,n)
                count += 1
                if eps in (1e-5,.0002):
                    assert trace>1e-9 and (2*n+10)*e<1
                    positive+=1
    # A nonuniform stationary spectator in a block controlled device.
    for eps in (0.,.0001,.005,.03):
        G = [flow(4,eps)@example(1) for _ in range(2)]
        U = sum(kron(V,np.diag(I(2)[k])) for k,V in enumerate(G))
        v = kron(I(2)/np.sqrt(2),np.diag(np.sqrt([.1,.9])))
        e,trace = check(U,v,5)
        count+=1
    print(count,"stationary word tests passed,",positive,"small perturbation bounds below one checked.")
    print("Weighted trace, bit leaks, polar words, column singular values and control errors passed.")
    print("Synthetic matrices only.")
