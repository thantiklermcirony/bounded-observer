"""Undated pointers. Exact separation check followed by numerical
dephasing of all pointer coherences, retaining both launch spin indices.
"""
from itertools import product,combinations
import numpy as np
from phases import cosine_inputs,U


def separate():
    x=list(cosine_inputs())
    for subset in (x[:6],x[:2]+x[6:]):
        assert all(0<a<=b<4*U//5 for a,b in subset)
        for (a,b),(c,d) in combinations(sorted(subset),2):
            assert 20*(c-b)>U
    print('Both spectra: separation > 1/20 for distinct phase points.')


I=np.eye(2)
X=I[::-1]
Z=np.diag([1.,-1.])
v=np.array([2.,1.,1.,1.,1.])/np.sqrt(8)
k=np.kron
V=k(v[:,None],np.eye(4))
R=2*V@V.T-np.eye(20)
start=k(I,I[:,0,None])
basis=list(product((1,-1),repeat=2))
K=(7*Z+np.sqrt(5)*X)/3


def modes(a,b,s):
    S=np.zeros((20,20))
    blocks=[k(Z,I),-a*k(Z,X),-b*k(Z,X),-k(Z,I),
            -2*k(Z,I)/3+np.sqrt(5)*k(X,np.diag([1.,s]))/3]
    for i,m in enumerate(blocks):
        S[4*i:4*i+4,4*i:4*i+4]=m
    W=(np.eye(20)-1j*R)@(np.eye(20)+1j*S)/2
    L=V.T@S@V
    w,u=np.linalg.eigh(L)
    terms={}
    for h in sorted(set(np.round(w,11))):
        t=u[:,abs(w-h)<1e-10]
        x=(1+h)/2
        C=V@t@t.T@start
        D=(W@C-x*C)/np.sqrt(1-x*x)
        terms[h]=(C,D)
    return terms


def coefficients(s):
    T=[modes(a,b,s) for a,b in basis]
    result=np.zeros((4,4,2,2),complex)
    for i,p in enumerate(T):
        for j,q in enumerate(T):
            for h in p.keys() & q.keys():
                for m,n in zip(p[h],q[h]):
                    result[i,j]+=m.T.conj()@n/2
    return result


if __name__=='__main__':
    separate()
    r=coefficients(1)
    assert abs(r-coefficients(-1)).max()<1e-9
    w,u=np.linalg.eigh(K)
    x=(8+w)/16
    y=1-1/(8*(1-x*x))
    target=np.zeros_like(r)
    for i in range(4):
        target[i,i]=I
    target[1,2]=target[2,1]=u@np.diag(y)@u.T
    assert abs(r-target).max()<1e-9
    print("Every pointer coherence checked for both launch spin indices.")
    for j,s in enumerate([-1,1]):
        p=(4+2*y[j])/16
        assert abs(p-(3/8-1/(64*(1-x[j]**2))))<1e-12
        print("spin",s,"either source, ++ and -- each %.9f, +- and -+ each %.9f"%(p,.5-p))
    print("Identical limiting channels. Equal-prior optimum 0.5.")
