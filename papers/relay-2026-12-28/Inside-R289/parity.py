"""R289. Sequential instruments with a hidden memory and invasive prefix tests."""
from math import pi, sin, cos, asin, sqrt, gcd
from birth import I,Z,close,probe
import numpy as np
from numpy import kron as K

rng=np.random.default_rng(28902)
def rot(a):
    return np.array([[cos(a),-sin(a)],[sin(a),cos(a)]])
def act(T,x,t):
    y=np.moveaxis(x,t,0)
    return np.moveaxis((T@y.reshape(len(T),-1)).reshape(y.shape),0,t)
def use(G,x,t):
    y=np.moveaxis(x,(t,-1),(0,1))
    return np.moveaxis((G@y.reshape(4,-1)).reshape(y.shape),(0,1),(t,-1))
def norm2(x):
    return float(np.vdot(x,x).real)
def unitary(d):
    a=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    return np.linalg.qr(a)[0]
def test(x,gates,j,b,chi):
    n=len(gates)
    target=(-1)**(b+j)
    S=rot(j*chi)@Z@rot(-j*chi)
    sign=x
    for i in range(n):
        sign=act(S,sign,i)
    q=norm2(x-target*sign)/4
    prefixes=[]
    for t,G in enumerate(gates):
        p=0
        old=x
        x=use(G,x,t)
        for v in (-1,1):
            branch=act((I+v*S)/2,old,t)
            p+=norm2(act((I-v*Z)/2,use(G,branch,t),t))
        close(p,norm2(act(Z,x,t)-use(G,act(S,old,t),t))/4)
        prefixes.append(p)
    sign=x
    for i in range(n):
        sign=act(Z,sign,i)
    return q,norm2(x-target*sign)/4,np.array(prefixes)

def angle(p):
    return asin(sqrt(min(1,max(0,p))))

def check(q,err,p):
    n=len(p)
    assert p.sum()<=1+1e-12
    bound=angle(q)+sum(angle(u) for u in p)
    coarse=angle(q)+n*angle(p.mean())
    assert angle(err)<=bound+2e-12 and bound<=coarse+2e-12

if __name__=='__main__':
    exact=memory=mixed=0
    for n in range(2,8):
        for k in range(1,n,2):
            if gcd(k,4*n)!=1:continue
            chi=k*pi/(2*n)
            for j in (0,1):
                for b in (0,1):
                    vec=probe(n,b)
                    other=probe(n,1-b)
                    for beta,z in ((0.,0.),(.012,.038),(.11,.09/n),(0.,pi/(4*n))):
                        psi=vec*cos(beta)+other*sin(beta)*(-1)**(1+b)
                        x=K(psi,I[0]).reshape((2,)*(n+1))
                        gates=[K(rot(-j*chi-z),I)]*n
                        q,err,p=test(x,gates,j,b,chi)
                        close(p,sin(z)**2)
                        close(q,sin(beta)**2)
                        close(err,sin(beta+n*z)**2)
                        check(q,err,p)
                        exact+=1
                for _ in range(9):
                    # Correlated memory on a small preparation error branch.
                    pair=[]
                    for b in (0,1):
                        v=K(probe(n,b),unitary(2)[:,0])
                        y=rng.normal(size=v.shape)+1j*rng.normal(size=v.shape)
                        w=v+.061*y/np.linalg.norm(y)
                        x=(w/np.linalg.norm(w)).reshape((2,)*(n+1))
                        gates=[]
                        for i in range(n):
                            U=unitary(4)
                            E=U@np.diag(np.exp(1j*rng.uniform(-.19,.19,4)))@U.conj().T
                            D=K(I[:1].T@I[:1],unitary(2))+K(I[1:].T@I[1:],unitary(2))
                            gates.append(D@E@K(rot(-j*chi),I))
                        r=test(x,gates,j,b,chi)
                        check(*r)
                        pair.append(r)
                        memory+=1
                    check(*[(a+c)/2 for a,c in zip(*pair)])
                    mixed+=1
    print(exact,"sharp cases. Input defect and contact angles add exactly.")
    print(memory,"varying memory trials and",mixed,"joint random-label trials passed.")
    # Honest projective results followed by corruption only of even-source trials.
    # The device knows j and has both internal bits at the last step.
    z=.19
    flip=4*sin(z)**2
    outcomes=[]
    for j in (0,1):
        for b in (0,1):
            y=K(rot(-j*pi/4),rot(-j*pi/4))@probe(2,b)
            bad=sum(u*u*flip for w,u in enumerate(y) if w.bit_count()%2==j)
            outcomes.append(bad)
    close(outcomes,[flip,0,flip,0])
    assert flip>sin(2*z)**2 and flip/2<sin(2*z)**2
    close(sum(outcomes)/8,sin(z)**2)
    print("Two contacts, average mismatch, pooled error, bound, worst subgroup")
    print(*(f"{x:.8f}" for x in (sin(z)**2,flip/2,sin(2*z)**2,flip)))
