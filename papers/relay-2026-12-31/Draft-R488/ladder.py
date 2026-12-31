"""Full carrier-register amplitudes with independent checks of the first overload."""
import numpy as np
from math import pi,sin,cos,sqrt
from itertools import product

s=np.array([0.,1.,-1.,0.])/sqrt(2)
t=np.array([0.,1.,1.,0.])/sqrt(2)
sing=np.outer(s,s)
trip=np.eye(4)-sing
tol=2e-11


def apply(G,psi,axes):
    order=list(axes)+[i for i in range(psi.ndim) if i not in axes]
    a=psi.transpose(order)
    return (G@a.reshape(len(G),-1)).reshape(a.shape).transpose(np.argsort(order))


def trial(R,E,x,k,angle):
    psi=x
    for _ in range(k):
        psi=np.multiply.outer(psi,s.reshape(2,2))
    for j in range(k):
        psi=apply(R,psi,[2*j+1,0])
    psi=apply(np.diag(np.exp(-1j*angle*E)),psi,[0])
    for j in range(k):
        psi=apply(R,psi,[2*j+2,0])
    assert abs(np.vdot(psi,psi)-1)<tol
    return psi


def selected(psi,word):
    for j,b in enumerate(word):
        psi=apply(trip if b else sing,psi,[2*j+1,2*j+2])
    return np.vdot(psi,psi).real


def ladder(h,rng):
    E=np.arange(h)
    R=np.eye(2*h,dtype=complex)
    gamma=np.exp(2j*pi*rng.random())
    for j in range(1,h):
        a=np.exp(2j*pi*rng.random())
        cols=[j,h+j-1]
        R[np.ix_(cols,cols)]=[[0,gamma/a],[a,0]]
    R[0,0],R[-1,-1]=np.exp(2j*pi*rng.random(2))
    e=np.r_[E,E+1]
    assert np.max(np.abs(R*e-R*e[:,None]))<tol
    assert np.max(abs(R.conj().T@R-np.eye(2*h)))<tol
    return R,E,gamma


def expected(psi,k,angle,x,energy,gamma):
    vec=x*np.exp(-1j*angle*energy)*(-gamma)**k
    target=(np.exp(-1j*angle)*np.eye(4)[1]-np.exp(1j*angle)*np.eye(4)[2])/sqrt(2)
    for _ in range(k):
        vec=np.multiply.outer(vec,target.reshape(2,2))
    assert np.linalg.norm(psi-vec)<tol


def main():
    rng=np.random.default_rng(488)
    successes=0
    overload=0
    joints=0
    for k in range(1,7):
        h=2*k+1
        R,E,g=ladder(h,rng)
        x=np.eye(h)[k]
        for n in range(9):
            a=n*pi/8
            p=sin(a)**2
            psi=trial(R,E,x,k,a)
            expected(psi,k,a,x,E,g)
            successes+=1
            if k<=4:
                for word in product([0,1],repeat=k):
                    ones=sum(word)
                    assert abs(selected(psi,word)-p**ones*(1-p)**(k-ones))<tol
                    joints+=1
            obs=selected(trial(R,E,x,k+1,a),[0]*(k+1))
            theory=(cos(a)**(k+1)-2**(-k)*cos((k+1)*a))**2
            assert abs(obs-theory)<tol
            overload+=1
            if n==0:
                print('Capacity',k,'levels',h,'first overload loss',format(1-obs,'.8f'))
    print('Full output vectors',successes,'joint outcomes',joints,'overload tests',overload)
    R,E,g=ladder(3,rng)
    x=np.array([0,1,0],dtype=complex)
    for _ in range(128):
        angle=int(rng.integers(9))*pi/8
        vec=trial(R,E,x,1,angle)
        branches=[vec.reshape(3,4)@b for b in (s,t)]
        weights=[float(np.vdot(v,v).real) for v in branches]
        assert abs(sum(weights)-1)<tol
        for v,w in zip(branches,weights):
            if w>tol:
                assert abs(abs(v[1])**2/w-1)<tol
        x=branches[int(weights[0]<rng.random())]
        x/=np.linalg.norm(x)
    print('128 consecutive fresh pairs. Ladder reset operations 0.')
    for k in [1,2,3]:
        h=2*k+4
        R,E,g=ladder(h,rng)
        x=np.zeros(h,dtype=complex)
        x[k:-k]=[1,1j,-1,-1j]
        x/=2
        for a in (0,pi/8,pi/2,.777):
            expected(trial(R,E,x,k,a),k,a,x,E,g)
    print('12 coherent interior preparations checked including the hidden free phase.')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    main()
