"""R349. Two regression failures and a pulse sequence that resolves a known pair.
The failures are part of the expected output. Never use -O.
"""
from port import circuit, Learn, canonical, close, np, ZERO
from itertools import product
from math import asin, pi, sqrt, sin, cos

def ring(phi,eps,m):
    theta=2*np.pi*np.arange(m)/m
    U=np.diag(np.exp(1j*theta))
    v=np.sqrt((1+2*eps*np.cos(theta+phi))/m).astype(complex)
    return U,v

def route(eps,m):
    # Pulse after step k is a reflection about U^(-k) v in the rotating frame.
    a=asin(eps)
    n=round(pi/(8*a))
    r=round(pi/(4*a))
    t=0
    p={}
    for j in range(m):
        for _ in range(n if j in (0,m-1) else r):
            for k in (j,j+1):
                t+=(k-t)%m or m
                p[t]=-1
    return t+m,canonical(p),n,r

def rotate(U,v,t,p):
    x=v.copy()
    for k,z in p:
        r=np.diag(U)**(-(k%len(v)))*v
        x=x+(z-1)*r*np.vdot(r,x)
    return abs(np.vdot(v,np.diag(U)**(t%len(v))*x))**2

if __name__=='__main__':
    a=pi/65536
    ask=circuit(np.diag(np.exp(1j*np.array([-a,a]))),np.ones(2,dtype=complex)/sqrt(2))
    learner=Learn(ask)
    learner.solve()
    assert 0<1-cos(a)<ZERO and learner.n==1
    predicted=abs(learner.coeff[0]**32768)**2
    assert predicted>.9999 and ask(32768,())<1.e-18
    print('Near degeneracy. True rank 2, numerical stop 1. At 32768 ticks forecast %.6f, actual below 1e-18.'%predicted)
    e=.01
    U,v=ring(0.,e,9)
    vals=np.linalg.eigvalsh(9*np.diag(abs(v)**2))
    assert min(vals)>.979 and max(vals)<1.021
    learner=Learn(circuit(U,v))
    for t in range(1,6):learner.learn_time(t)
    try:learner.learn_time(6)
    except AssertionError:pass
    else:raise AssertionError("Expected the tiny product guard to fire")
    assert abs(learner.amp(1,()))*abs(learner.amp(5,canonical(learner.witness[5])))<1e-10
    print('Separated frequencies. Gram spectrum in [0.98, 1.02]. Tiny witness guard stops the calculation at 6.')
    for t in range(1,8):
        best=max(abs(circuit(U,v)(t,canonical(dict(enumerate(z,1)))))**.5
                 for z in product((1,-1,1j),repeat=t-1))
        close(best,2**(t-1)*e**t,1e-13)
    print('All 1093 programs at ticks 1 through 7 checked. Best amplitude at 6 is 3.2e-11.')
    T,program,n,r=route(e,9)
    assert (T,len(program),n,r)==(5697,1262,39,79)
    probs=[]
    for phi in (0.,pi/9):
        U,v=ring(phi,e,9)
        ask=circuit(U,v)
        short=ask(8,canonical({i:-1 for i in range(1,8)}))
        close(short,abs(e*np.exp(1j*phi)+(-2)**7*e**8*np.exp(-8j*phi))**2,2e-16)
        p=ask(T,program)
        probs.append(p)
        close(p,rotate(U,v,T,program),1e-10)
        print('9 phi / pi = %d. %d ticks and %d reflections. Return probability %.8f.'%(round(phi*9/pi),T,len(program),p))
    assert probs[0]>.9999 and probs[1]<.001
    tests=0
    for m in range(4,13):
        for eps in (0.02,.01,.005):
            t,p,n,r=route(eps,m)
            assert t==m*(2*n+(m-2)*r+2)
            for theta in np.linspace(0,2*pi,9):
                phi=theta/m
                u,v=ring(phi,eps,m)
                val=rotate(u,v,t,p)
                target=abs(1+(-1)**(m+(m-2)*r)*np.exp(1j*theta))**2/4
                assert abs(val-target)<8*m*eps
                tests+=1
    print(tests,'rotating-frame checks for lengths 4 through 12 and three couplings.')
