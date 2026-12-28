"""R310. Full spatial arrays and independent Fourier checks; NumPy only."""
from itertools import product
from math import sin,cos,pi,sqrt
import numpy as np
from channel import A,D,G,rot,proj,check,signs,random_u


def shift(x,i):
    return sum(np.roll(proj(i,s)@x,s,axis=i) for s in signs)


def walk(x,layout='layers'):
    y=shift(x,2)
    a=shift(shift(y,1),0)
    b=shift(shift(y,0),1)
    if layout=='a':return a
    if layout=='b':return b
    a[:,:,1::2]=b[:,:,1::2]
    return a


def choi(x):
    # Trace the position, retaining a reference entangled with the input.
    y=x.reshape(-1,16)
    return y.T@y.conj()


def load(n,i,w):
    shape=[1,1,1,4,4]
    shape[i]=n
    return np.broadcast_to(w.reshape(shape),(n,n,n,4,4)).copy()/n


def test():
    rng=np.random.default_rng(3103)
    n=5
    v=rot(pi/3)
    grid=(n,n,n,4,4)
    var=np.array([random_u(rng) for _ in range(n**3)]).reshape(grid)
    flat=np.broadcast_to(D/(2*sqrt(n**3)),grid).copy()
    y=v@walk(flat)
    check(y,v@flat)
    check(np.sum(abs(y.sum(axis=(0,1,2)))**2)/n**3,1)
    check(np.sum(abs(y)**2)/n**3,1/n**3)
    print('Uniform return. Preserved 1.000000, position copied %.6f'%(1/n**3))
    firstvar=0
    reset=np.diag([1,0,0,0])
    for i in range(3):
        for s in signs:
            P=proj(i,s)
            anchor=var@walk(P@flat)
            target=choi(anchor)
            measured=np.zeros_like(target)
            received=np.zeros_like(target)
            for r in range(n):
                packet=load(n,i,np.eye(n)[:,r,None,None]*D/2)
                raw=var@walk(packet)
                block=np.take(raw,(r+s)%n,axis=i)
                check(block,sqrt(n)*np.take(anchor,(r+s)%n,axis=i))
                check(np.vdot(block,block).real,.5)
                measured+=choi(block)/n
                firstvar=max(firstvar,np.linalg.norm(choi(block)-target))
                # Nonunital variant. Replace the outgoing spin by |0>.
                ref=np.trace(choi(block).reshape(4,4,4,4),axis1=0,axis2=2)
                received+=np.kron(reset,ref)/n
            check(measured,target)
            check(received,np.kron(reset,P.T/4))
        w=rng.normal(size=(n,4,4))+1j*rng.normal(size=(n,4,4))
        w/=np.linalg.norm(w)
        x=load(n,i,w)
        expected=load(n,i,sum(proj(i,s)@np.roll(w,s,axis=0) for s in signs))
        check(walk(x),expected)
        check(walk(x,'b'),expected)
    assert firstvar>1e-3
    print('30 sign-origin blocks, six entangled Choi equalities and three coherent packets passed.')
    print('One origin differs from the common channel by up to %.7f in Frobenius norm.'%firstvar)
    print('All six nonunital replacement identities passed.')
    x=rng.normal(size=grid)+1j*rng.normal(size=grid)
    x/=np.linalg.norm(x)
    y=walk(x)
    check(np.linalg.norm(y),1)
    assert np.linalg.norm(y-walk(x,'a'))>.1
    assert np.linalg.norm(y-walk(x,'b'))>.1
    print('Uneven order differs from both fixed orders on a mixed-coordinate packet.')


def spectral():
    print(' N    one-step uneven versus first order       ratio to h^2')
    for n in [16,32,64,128,256,512]:
        h=2*pi/n
        v=rot(.64*h)
        s=[rot(h,a) for a in A[:2]]
        a=v@s[0]@s[1]
        b=v@s[1]@s[0]
        err=np.linalg.norm(a-b,ord=2)/sqrt(2)
        check(err,sqrt(2)*sin(h)**2)
        assert err <= 16*h*h
        print(f'{n:4} {err:28.10f} {err/(h*h):23.8f}')
    for n in [6,8,10]:
        h=2*pi/n
        p=np.exp(1j*h*np.indices((n,n,n)).sum(0))[:,:,:,None,None]/sqrt(n**3)
        x=p*D/2
        generator=.64*G+sum(A)
        omega=sqrt(3+.64**2)
        for step in range(1,n+1):
            x=rot(.64*h)@walk(x)
            ideal=p*rot(h*step*omega,generator/omega)/2
            assert np.linalg.norm(x-ideal)<=step*(16*(3*h*h+h**3)+h*h*(3+.64)**2)
        check(np.linalg.norm(x),1)
    print('Finite multi-step array bounds and norm checks passed.')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    test()
    spectral()
