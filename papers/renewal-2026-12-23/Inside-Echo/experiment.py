"""Full state updates from the probabilities of individual instrument branches."""
import numpy as np
from numpy import eye,kron,trace,pi,sqrt
from scipy.linalg import expm,block_diag
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1.,-1.])
I=eye(2)
def prod(arr):
    u=np.ones((1,1))
    for a in arr:u=kron(u,a)
    return u
def modes(m):
    return [prod([Z]*j+[p]+[I]*(m-j-1)) for p in (X,Y) for j in range(m)]
def check(x,y):
    assert np.max(np.abs(np.asarray(x)-y))<2e-9,(x,y)
def scalar(x):
    v=trace(x)
    assert abs(v.imag)<1e-9
    return v.real
def bracket(a,b):
    return (a@b+b@a)/2
def pulse(a,h=1):
    return (eye(len(a))+1j*h*a)/sqrt(2)
def act(M,rho):
    return M@rho@M.conj().T
def branches(a,rho):
    for h in [1,-1]:
        yield h,act((eye(len(a))+h*a)/2,rho)
def step(a,rho):
    return sum(q for _,q in branches(a,rho))
def pair(a,c,b=None):
    rho=eye(len(a))/len(a)
    return sum(i*k*scalar(q) for i,p in branches(a,rho)
               for k,q in branches(c,step(b,p) if b is not None else p))
def write(a,b,s,rho):
    return sum(act(pulse(b,i*s),p) for i,p in branches(a,rho))
def recall(c,d,s,rho):
    return sum(scalar(q)/2 for h in [1,-1]
               for k,q in branches(d,act(pulse(c,h),rho)) if h*k==s)
def bit(a,b,c,d):
    rho=eye(len(a))/len(a)
    L=1j*(b@a-a@b)/2
    T=1j*(d@c-c@d)/2
    prob=0
    for s in [1,-1]:
        w=write(a,b,s,rho)
        check(w,rho+s*L/len(a))
        prob+=recall(c,d,s,w)/2
    check(prob,(1+scalar(L@T)/len(a))/2)
    return prob
def law(H,A):
    return lambda t:act(expm(1j*t*H),A)
def links(n):
    j=np.arange(1,n)
    return pi/n*j*np.sqrt((n*n-j*j)/(4*j*j-1))
def chain(m):
    gam=modes(m)
    return -0.5j*sum(v*a@b for v,a,b in zip(links(2*m),gam,gam[1:])),gam[0]
def rival(m):
    return (block_diag(*[Z*((2*j+1)*pi/(4*m)) for j in range(m)]),
            block_diag(*[X]*m))
def model(m,t):
    return np.cos(np.arange(1,2*m,2)*pi*t/(2*m)).mean()
def exact():
    print('slots  fullD  rivalD  interrupted d=1, at midpoint   one-slot recall')
    for m in range(2,6):
        r=2*m
        H,A=chain(m)
        J,B=rival(m)
        out=[]
        for M,U in [(H,A),(J,B)]:
            f=law(M,U)
            C=f(r)
            check(C,-U)
            for t in np.linspace(-.54,3*r+.9,59):
                check(pair(U,f(t)),model(m,t))
            scores=[pair(U,C,f(j)) for j in range(1,r)]
            if M is H:
                check(scores,0)
            else:
                check(scores,[-.5 if j!=m else 0 for j in range(1,r)])
            p=bit(U,f(m),C,f(r+m))
            check(p,1)
            out.append((scores[0],scores[m-1],p))
        print('%3d %6d %6d'%(m,len(A),len(B)),
            ' '.join('[%+.3f %+.3f] %.4f'%(a+1e-12,b+1e-12,p) for a,b,p in out))
def stress():
    rng=np.random.default_rng(9743)
    total=0
    print('independent signs, full instruments, tracial resets')
    print(' Hamiltonians    trials   passing    least recall if passed   least slack')
    for kind in ['perturbed','unstructured']:
        results=[]
        for m in (2,3,4):
            r=2*m
            H,A=chain(m)
            for scale in np.geomspace(.0001,1,27):
                Z0=rng.normal(size=H.shape)+1j*rng.normal(size=H.shape)
                W=(Z0+Z0.conj().T)/np.sqrt(2*len(A))
                F=law(H+scale*W if kind=='perturbed' else W*(1+scale),A)
                B=F(m)
                C=F(r)
                u=pair(A,C)
                v=pair(A,C,B)
                p=bit(A,B,C,F(r+m))
                e=u+1
                a=scalar(bracket(A,B)@bracket(A,B))/len(A)
                assert a<=e-v+1e-11 and v<=e/2+1e-11
                floor=1-(5*e-v)/2
                assert p>=floor-1e-11
                results.append((p,p-floor,u<=-.999 and v>=-.005))
        group=[p for p,sl,ok in results if ok]
        if group:assert min(group)>=.995
        print('%14s %6d %7d %21s %19.9f'%(kind,len(results),len(group),
            ('%.8f'%min(group)) if group else 'none',min(sl for _,sl,_ in results)))
        total+=len(results)
    print(total,'Hamiltonians checked. Passing count describes this grid only.')
if __name__=='__main__':
    exact()
    stress()
