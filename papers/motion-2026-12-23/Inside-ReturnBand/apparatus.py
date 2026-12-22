"""The 3-phase test built as a fixed Hamiltonian on four binary and two ternary sites."""
from math import pi,sqrt
from fractions import Fraction as F
import numpy as np
from bands import best,half

def jacobi(weights):
    # Discrete orthogonal polynomial recurrence, rational diagonal and squared links.
    x=list(weights);w=list(weights.values())
    def dot(a,b):return sum(i*j*k for i,j,k in zip(a,b,w))
    p=[1]*len(x)
    prev=[0]*len(x)
    diag=[];sq=[0]
    for j in range(len(x)):
        q=[z*u for z,u in zip(x,p)]
        a=dot(p,q)/dot(p,p)
        nxt=[t-a*u-sq[j]*v for t,u,v in zip(q,p,prev)]
        b=dot(nxt,nxt)/dot(p,p)
        diag.append(a)
        sq.append(b)
        prev,p=p,nxt
    assert sq[-1]==0 and all(b>0 for b in sq[1:-1])
    return diag,sq[1:-1]

def clock():
    P=[F(i,7) for i in (0,1,3)]
    width,ans=best(P,5)
    common=None
    Js=[]
    for a,d in ans.items():
        diag,sq=jacobi(d)
        print('phase',a,'diagonal',*[str(x) for x in diag])
        print('  squared links',*[str(x) for x in sq])
        if common is None:common=diag[:2],sq[:2]
        assert common==(diag[:2],sq[:2])
        J=np.zeros((4,4))
        for j,x in enumerate(diag):J[j,j]=float(x)
        for j,x in enumerate(sq):J[j,j+1]=J[j+1,j]=sqrt(x)
        Js.append(J)
    # Hamiltonian convention: interaction picture, T=2*pi. Data bare energies a+b.
    I=np.eye(9,dtype=complex)
    A=np.repeat(np.arange(3),3)
    B=np.tile(np.arange(3),3)
    F3=I.copy()
    ix=[2,4,6]
    F3[np.ix_(ix,ix)]=np.exp(-2j*pi/3*np.outer(np.arange(3),np.arange(3)))/sqrt(3)
    S=I[3*B+A,:]
    G=S@F3
    z=np.exp(-2j*pi*np.array(P,dtype=float))
    target=G.conj().T@np.diag(z[A])@G
    assert np.linalg.norm(target-np.diag(target.diagonal()))>1
    number=[x.bit_count() for x in range(16)]
    def occupied(j):return np.diag([(x>>j)&1 for x in range(16)])
    def hop(j):
        out=np.zeros((16,16))
        for x in range(16):
            if (x>>j)&3==1:out[x+(1<<j),x]=1
        return out
    H=np.zeros((144,144),complex)
    for j in (0,1):
        H+=Js[0][j,j]*np.kron(occupied(j),I)
        edge=np.kron(hop(j),[F3,S][j])
        H+=Js[0][j,j+1]*(edge+edge.conj().T)
    for l,J in enumerate(Js):
        ctrl=np.diag(A==l)
        H+=np.kron(J[2,2]*occupied(2)+J[3,3]*occupied(3)+J[2,3]*(hop(2)+hop(2).T),ctrl)
    H=H.astype(complex)
    for charge in (np.tile(A+B,16),np.repeat(number,9)):
        assert np.linalg.norm(H*(charge[:,None]-charge[None,:]))<1e-11
    sub=np.repeat(np.array(number)==1,9)
    h=H[np.ix_(sub,sub)]
    values,V=np.linalg.eigh(h)
    assert abs(np.ptp(values)-float(width))<1e-11
    print('Dimension',len(H),'one-excitation dimension',len(h),'occupied width',width,
          'full operator width %.9f'%np.ptp(np.linalg.eigvalsh(H)))
    print('Max absolute interaction eigenvalue %.9f'%np.max(abs(values)))
    for j in range(5):
        start=np.linalg.matrix_power(h,j)[:9,:9]
        assert np.linalg.norm(start-I*start[0,0])<1e-10
    start=np.linalg.matrix_power(h,5)[:9,:9]
    assert np.linalg.norm(start-I*start[0,0])>1e-3
    def evolution(t):
        return (V*np.exp(-2j*pi*t*values))@V.conj().T
    full=evolution(1)[:,:9]
    assert np.linalg.norm(full-np.vstack([target,np.zeros((27,9))]))<1e-11
    worst=0
    for t in np.arange(101)/100:
        actual=evolution(t)[:9,:9]
        amps=np.array([sum(float(p)*np.exp(-2j*pi*float(x)*t) for x,p in d.items())
                      for d in ans.values()])
        expected=G.conj().T@np.diag(amps[A])@G
        worst=max(worst,np.linalg.norm(actual-expected))
    assert worst<1e-11
    for i,(a,d) in enumerate(ans.items()):
        # G^*|i,2-i> are the three energy-two eigenpreparations.
        psi=G.conj().T[:,3*i+2-i]
        p=abs(psi.conj()@evolution(.5)[:9,:9]@psi)**2
        assert abs(p-float(half(a,d)**2))<1e-11
        print('phase',a,'half return %.9f'%p)
    # Limits of the test. Direct unprotected motion and a wider protected control.
    short=G.conj().T@np.diag(np.array(P,float)[A])@G
    assert np.linalg.norm(short-I*short[0,0])>.1
    for a,d in ans.items():
        # Split each energy by adding either 0 or 1 with equal probability.
        wide={x:(d.get(x,0)+d.get(x-1,0))/2 for x in set(d)|{x+1 for x in d}}
        assert half(a,wide)==0
    print('101 compressed propagators within 1e-11. All nine data columns reset.')
    print('Unprotected eigenstate control 1. Wider protected control 0. Identical end phases.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    clock()
