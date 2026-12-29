"""R398. Replay the autonomous device and the persistence bounds."""
import os
for key in ["OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"]:
    os.environ[key]="1"
import numpy as np
from math import pi,sinh,log,sin,sqrt
from itertools import product

I=np.eye(2)
X=I[::-1]
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.])


def near(x,y,tol=3.e-10):
    assert np.max(abs(x-y))<tol


def device(L,damage=True):
    d=2
    j=np.arange(L)
    basis=np.exp(2j*pi*np.outer(j,j)/L)/sqrt(L)
    energies=2*pi*(j-(L-1)/2)/L
    h=(basis*energies)@basis.conj().T
    f=np.zeros((4*L,4*L))
    for k,x in product(range(L),[0,1]):
        a=4*k+2*x
        f[a:a+2,a:a+2]=X if damage and x and k not in (0,L-1) else I
    H=f@np.kron(h,np.eye(4))@f.T
    vals,U=np.linalg.eigh(H)
    tick=(U*np.exp(-1j*vals))@U.conj().T
    near(max(vals)-min(vals),2*pi*(1-1/L))
    for a in (.2,1.,1.8):
        price=log(np.exp(-a*vals).sum())-log(4)+a*np.trace(H[:4,:4]).real/4
        near(price,log(sinh(pi*a)/sinh(pi*a/L)))
    for k,j in product(range(L),repeat=2):
        if k==j:continue
        link=H[4*j:4*j+4,4*k:4*k+4]
        near(np.linalg.svd(link,compute_uv=False),pi/(L*abs(sin(pi*(k-j)/L))))
    return tick,H


def run(L,damage):
    tick,H=device(L,damage)
    def enter(k,x):
        u=4*k+2*x
        return np.eye(len(H))[:,u:u+2]
    # M is blank on the entire launch space.
    sign=np.diag(np.r_[np.ones(4),np.tile([1.,1.,-1.,-1.],L-1)])
    initial=[enter(0,x) for x in [0,1]]
    # Check the full map on the unknown qubit, not just one basis input.
    for x,start in enumerate(initial):
        state=start
        for k in range(1,L+1):
            state=tick@state
            correct=I if not (damage and x and k<L-1) else X
            expected=enter(k%L,x)@correct
            phase=np.trace(expected.T@state)/2
            near(abs(phase),1.)
            near(state,phase*expected)
            near(sign@state,(-1)**(x if k<L else 0)*state)
    # Erase at each possible middle time using either fixed classical value.
    for k in range(1,L-1):
        for replacement in [0,1]:
            fe=0.
            for x,start in enumerate(initial):
                state=np.linalg.matrix_power(tick,k)@start
                after=enter(k,replacement)@enter(k,x).T@state
                done=np.linalg.matrix_power(tick,L-1-k)@after
                m=enter(L-1,replacement).T@done
                near(m.conj().T@m,I)
                fe+=.5*abs(np.trace(m)/2)**2
            near(fe,.5 if damage else 1.)
    # Check the forbidden three-read product with the very same record.
    middle=tick.conj().T@sign@tick
    end=tick.conj().T@middle@tick
    effect=(end+middle@end@middle)/2
    effect=(effect@sign+sign@effect)/2
    near(initial[1].T@effect@initial[1],-I)
    return H,fe


def uncertainty(L):
    p=np.sin(pi*np.outer(np.arange(L),np.arange(1,L))/L)**2
    near(p[1:].mean(axis=1),L/(2*(L-1)))
    a=np.arange(L)
    for j in np.linspace(.05,7.,211):
        z=np.exp(1j*a*j)
        vals=abs(z[:,None]-z[None,:])**2/4
        near(2*vals.sum(),L**2-abs(z.sum())**2)
        assert vals.sum()/(L*(L-1))<=L/(2*(L-1))+1.e-10
    p=1/(L-1)
    m=np.linspace(0,1,1001)
    assert max(m*(1-m)**(L-2))<=p*(1-p)**(L-2)+1.e-10


def side_information():
    # Evaluate the Helstrom recovery and arbitrary competitors on a reference.
    rng=np.random.default_rng(3981)
    rho=np.array([[1.,0],[0,0]])
    n=0
    for theta in np.linspace(0,pi/2,11):
        w=np.array([np.cos(theta),np.sin(theta)])
        sigma=np.outer(w,w)
        s,v=np.linalg.eigh(rho-sigma)
        opt=.5+.25*sum(abs(s))
        a=v[:,s>0]
        E=a@a.T
        near(.5*np.trace(E@rho+(I-E)@sigma),opt)
        for j in range(25):
            q,_=np.linalg.qr(rng.normal(size=(8,4))+1j*rng.normal(size=(8,4)))
            V=q.reshape(2,4,2,2)
            mats=[np.einsum("ki,ijkl->jl",P,V)/2 for P in (I,X,Y,Z)]
            near(sum(m.conj().T@m for m in mats),I)
            ech=0.
            for s0,m in zip((rho,sigma),mats):
                ech+=.5*np.trace(m@s0@m.conj().T).real
            bell=I.reshape(4)/sqrt(2)
            f=0.
            for bit,side in enumerate([np.array([1.,0]),w]):
                vec=np.kron(np.kron(I,[I,X][bit])@bell,side)
                image=(np.kron(I,q)@vec).reshape(4,4)
                f+=.5*np.linalg.norm(bell@image)**2
            near(f,ech)
            assert ech<=opt+1.e-9
            n+=1
    print(n,"arbitrary recovery isometries, direct reference fidelities matched.")


if __name__=="__main__":
    print("L   d  width*T/pi   cost a=1   erasure fidelity flip/idle   first-inspection cap")
    for L in [3,4,5,8,12,17]:
        uncertainty(L)
        H,e=run(L,True)
        h,base=run(L,False)
        near(np.linalg.eigvalsh(H),np.linalg.eigvalsh(h))
        assert np.linalg.norm(H-h)>1.
        print("%2d %3d  %.7f   %.7f       %.1f/%.1f                  %.7f"%
              (L,len(H),2*(1-1/L),log(sinh(pi)/sinh(pi/L)),e,base,L/(2*(L-1))))
    side_information()
    print("27 first inspections %.9f, 6 double checks %.9f"%(.77**27,.27**6))
