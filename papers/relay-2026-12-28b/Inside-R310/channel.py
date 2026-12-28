"""R310. Channels, delayed questions and signed measurement statistics. NumPy only."""
from math import sin, cos, sqrt, pi
from itertools import product
import numpy as np

D = np.eye(4,dtype=complex)
X = np.array([[0.,1.],[1.,0.]])
Z = np.diag([1.,-1.])
Y = 1j*X@Z
A = tuple(np.kron(Z,P) for P in (X,Y,Z))
G = np.kron(X,np.eye(2))
O = 1j*A[0]@A[1]@A[2]
signs = (-1,1)


def check(a,b,tol=1e-10):
    assert np.max(np.abs(np.asarray(a)-b))<tol


def proj(i,s):
    return (D+s*A[i])/2


def adj(a):
    return a.conj().T


def dot(a,b):
    return np.vdot(a,b).real/4


def norm2(a):
    return dot(a,a)


def rot(t,g=G):
    return cos(t)*D-1j*sin(t)*g


def ch(ks,m):
    return sum(k@m@adj(k) for k in ks)


def dual(ks,m):
    return sum(adj(k)@m@k for k in ks)


def firstlast(ks,word):
    state = D/4
    for n,i in enumerate(word):
        state=sum((s if n in (0,len(word)-1) else 1)*ch(ks,proj(i,s)@state@proj(i,s))
                  for s in signs)
    return np.trace(state).real


def witness(ks,replay=False):
    check(ch(ks,D),D)
    check(dual(ks,D),D)
    z=[]
    for i,x in enumerate(A):
        F,B = ch(ks,x),dual(ks,x)
        a=dot(x,F)
        if replay:
            check(firstlast(ks,[i,i]),a)
        f,b=F-a*x,B-a*x
        for j,y in enumerate(A):
            if i==j:
                continue
            pf=(f+y@f@y)/2
            pb=(b+y@b@y)/2
            c=dot(pf,pb)
            if replay:
                check(firstlast(ks,[i,j,i]),c)
            loss=[1-norm2(F),1-norm2(B),norm2(f-pf),norm2(b-pb),norm2(pf+pb)]
            delta=1-a*a+c
            check(sum(loss),2*delta)
            assert min(loss)>-1e-11 and norm2(f+b)<=4*delta+1e-11
            z.append([a,c,delta])
    return np.array(z)


def rho(word):
    return (D+sum(s*x for x,s in zip(A,word))/sqrt(3))/4


def delayed(ks):
    # Binary Helstrom optimization, equal conditional priors.
    ans=0
    for i in range(3):
        delta=sum(w[i]*ch(ks,rho(w)) for w in product(signs,repeat=3))/8
        ans+=(1+np.abs(np.linalg.eigvalsh(delta)).sum())/6
    return ans


def random_u(rng):
    u,r=np.linalg.qr(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))
    return u @ np.diag(np.diag(r)/abs(np.diag(r)))


def main():
    if not __debug__:
        raise RuntimeError("Assertions required")
    goal=(1+1/sqrt(3))/2
    print("Channel                     delayed best       a1          C12        deficit")
    for label,t,eta,phi in [('common',pi/3,1,0),('partly dephased',pi/3,.4,0),
                            ('fully dephased',pi/3,0,0),('twist',pi/3,1,pi/5),
                            ('dephased endpoint',0,0,0)]:
        v=rot(t)@rot(phi,O)
        ks=[sqrt((1+eta)/2)*v,sqrt((1-eta)/2)*v@O]
        z=witness(ks,True)
        a=cos(2*t)
        c=-(1-a*a)*eta*cos(2*phi)
        check(z,[a,c,1-a*a+c])
        check(delayed(ks),goal)
        print(f'{label:26} {delayed(ks):.9f}',*(f'{x:12.8f}' for x in z[0]))
    erase=[np.outer(u,v)/2 for u in D for v in D]
    check(delayed(erase),.5)
    check(witness(erase,True),[0,0,1])
    print('Replacement by I/4         0.500000000   0.00000000   0.00000000   1.00000000')
    rng=np.random.default_rng(310)
    for n in range(240):
        gamma=rng.random()
        u,v=random_u(rng),random_u(rng)
        z=witness([sqrt(gamma)*u,sqrt(1-gamma)*v],n<12)
        t,phi=rng.uniform(.02,1.52),rng.uniform(-pi,pi)
        g=cos(phi)*G+1j*sin(phi)*G@O
        v=rot(t,g)
        z=witness([v])
        check(z[:,2],0)
        if abs(cos(2*t))>.001:
            h=[(ch([v],x)-cos(2*t)*x)@x/sin(2*t) for x in A]
            check(h,-1j*g)
    print("240 mixed-unitary and 240 orientation tests passed. Direct signed histories checked.")


if __name__=='__main__':
    main()
