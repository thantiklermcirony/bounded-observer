"""Binary port tests on time-dependent quantum memory and exact hard cases."""
from math import sin,cos,asin,pi,sqrt,ceil
import numpy as np

def vec(x):return np.array([cos(x),sin(x)])
def ray(x):return np.outer(vec(x),vec(x))
def rot(x):return np.array([[cos(x),-sin(x)],[sin(x),cos(x)]])
def phase(x,a):return np.eye(2)+(np.exp(1j*a)-1)*ray(x)
def haar(d,rng):
    q,r=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))
    return q*np.sign(r.diagonal().real)
def target(angle,z,n):
    assert n*angle<=pi/2+1.e-12
    return .5+.5*sin(n*max(angle-2*z,0))

def settings(x,n):
    a=pi if n*x<=pi/2 else 2*asin(sin(pi/(2*n))/sin(x))
    phi=min(2*x,pi/n)
    P=phase(0,a).conj().T
    y,U=np.linalg.eig(phase(x,a)@P)
    psi=U[:,np.argmin(abs(y-np.exp(1j*phi)))]
    assert np.linalg.norm(phase(x,a)@P@psi-np.exp(1j*phi)*psi)<1.e-11
    return a,phi,psi

def run(x,j,offsets,d=1,rng=None):
    n=len(offsets)
    a,phi,psi=settings(x,n)
    Q=ray(0);P=ray(x*j)
    inp=[psi,phase(0,-a)@psi]
    cross=np.eye(d,dtype=complex)/d
    mem=cross.copy()
    fees=[];trace=lambda x:float(np.trace(x).real)
    I=np.eye(2);J=np.eye(d)
    for delta in offsets:
        if rng is None:
            U=rot(-x*j-delta)
        else:
            # Memory dependent rotation error and fresh controlled dynamics.
            T=haar(d,rng)
            U=sum(np.kron(rot(-x*j-delta*(1 if i%2 else -.7)),
                 np.outer(u,u.conj())) for i,u in enumerate(T.T))
            U=(np.kron(Q,haar(d,rng))+np.kron(I-Q,haar(d,rng)))@U
        def K(v):return (U@np.kron(v[:,None],J)).reshape(2,d,d)
        def transfer(A,B,M):return sum(a@M@b.conj().T for a,b in zip(A,B))
        def act(Q,A):return np.einsum('ab,bij->aij',Q,A)
        bad=act(I-Q,K(P@psi))+act(Q,K((I-P)@psi))
        fees.append(max(0.,trace(transfer(bad,bad,mem))))
        zero=K(inp[0])
        one=act(phase(0,a),K(inp[1]))
        diff=one-np.exp(1j*phi*j)*zero
        assert abs(trace(transfer(diff,diff,mem))-4*sin(a/2)**2*fees[-1])<2.e-12
        cross=transfer(one,zero,cross)
        mem=transfer(zero,zero,mem)
        assert abs(trace(mem)-1)<5.e-12
    w=np.trace(cross)
    gamma=sum(asin(min(1.,sin(a/2)*sqrt(p))) for p in fees)
    z=asin(sqrt(np.mean(fees)))
    if sum(fees)<=1:assert gamma<=n*asin(sin(a/2)*sin(z))+2.e-8
    score=(1+(2*j-1)*(w*np.exp(-1j*n*phi/2)).imag)/2
    guarantee=.5+.5*sin(n*phi/2-2*gamma) if 2*gamma<=n*phi/2 else 0
    assert guarantee<=score+2.e-11
    return score,z

if __name__=='__main__':
    rng=np.random.default_rng(288888)
    tests=hard=0
    for x in (.03,.11,.26,.53):
        for n in range(1,min(10,int(pi/(2*x)))+1):
            for frac in (0,.01,.33,.5,.67):
                z=min(.5,frac)*x
                for j in (0,1):
                    a,u=run(x,j,[(-1)**j*z]*n)
                    b,v=run(x,j,[(-1)**j*z]*n,3,rng)
                    assert abs(a-target(x,z,n))<5.e-12 and abs(u-z)<1.e-12
                    assert b>=target(x,z,n)-1.e-10 and v<=z+1.e-12
                    hard+=1;tests+=1
    print(hard,'inward rotations and',tests,'varying hidden interactions checked.')
    for x in (.02,.04,.2,.4,1.,pi/2):
        n=ceil(pi/(2*x))
        for j in (0,1):
            score,z=run(x,j,[0.]*n,4,rng)
            assert abs(score-1)<2.e-11
    print('Tuned readouts reached unit success on all twelve zero-error checks.')
    print('angle=pi/630, 315 contacts, worst average mismatch versus guaranteed success')
    for p in (0,1.e-9,1.e-8,1.e-7,1.e-6,1.e-5):
        print('%10.1g   %.9f'%(p,target(pi/630,asin(sqrt(p)),315)))
