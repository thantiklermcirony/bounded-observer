"""Analytic bounds at large size, state-vector tests on small systems."""
from math import sqrt,ceil
from fractions import Fraction
import numpy as np
from waves import arrays,magnet

def arithmetic():
    S=512
    a=S*(S+1)
    coef=sqrt(.5)*(S*S/6)**.25
    assert coef<10.23 and sqrt(13*a)/8<231
    minimum=.99*.999*S*.0324/(2*sqrt(10.23**2+(S*.0324)**2))
    assert minimum>.42
    for L in (256,512,1024,4096):
        m=ceil(L**(17/8))
        M=1.001*L**(17/8)
        assert m<=M
        T=L/2500
        b=90/L**3
        theta=T*b*M/L**1.5
        w=T*b*sqrt(231*L*M)
        d=sqrt(T*sqrt(13*a/2)*theta*sqrt(b*M*S))
        assert w<.049 and d<.212
        assert (.42-w-d)**2>.02
        slow=.5*b*b*T*T*M
        assert slow<.00000027
        print("L=%4d contacts=%d fast floor %.6f slow ceiling %.4g"%(L,m,(.42-w-d)**2,slow))
    fail=Fraction(98,100)**230
    assert fail<Fraction(1,100) and 230*Fraction(27,10**8)<Fraction(1,100)
    print("230 runs worst errors below %.8f and %.8f"%(float(fail)+1.e-8,230*.00000027+1.e-8))

def check(shape,s,h):
    n,eta,axes,ops,lap,H=arrays(shape,s)
    X,Y,Z=ops
    H-=h*magnet(eta,Z)
    D,U=np.linalg.eigh(H)
    assert D[1]-D[0]>1.e-8
    H=H-D[0]*np.eye(len(H))
    vac=U[:,0]
    J=magnet(eta,X)/sqrt(n)
    B=magnet(np.ones(n),Y)/sqrt(n)
    m=vac@magnet(eta,Z)@vac/n
    sigma=np.linalg.norm(B@vac)
    assert sigma**2<=.5*sqrt(h*s/(4*len(shape)))+1.e-8
    cm=J@H-H@J
    cost=np.linalg.norm(cm@J-J@cm,2)
    t=np.array([.02,.07,.13,.27,.46,.72,1.05])
    def evolve(G):
        d,V=np.linalg.eigh(G)
        return V@((V.T@vac)[:,None]*np.exp(-1j*d[:,None]*t))
    for mask in (np.arange(n)%2==0,np.arange(n)<2,np.arange(n)==1):
        b=.07
        M=int(sum(mask))
        V=b*magnet(eta*mask,X)
        u=b*M/sqrt(n)
        w=np.linalg.norm((V-u*J)@vac)
        K=sqrt(u*sqrt(cost/2)*sqrt(b*M*s))
        exact=[evolve(H-sign*V) for sign in (1,-1)]
        test=[evolve(-sign*u*J) for sign in (1,-1)]
        for sig,x,z in zip((1,-1),exact,test):
            assert np.all(np.linalg.norm(x-z,axis=0)<=(w+K)*t+1.e-10)
            got=(z.conj()*(B@z)).real.sum(0)
            assert np.max(abs(got-sig*m*sqrt(n)*np.sin(u*t/sqrt(n))))<1.e-8
        odds=lambda pair:np.linalg.norm((pair[0]-pair[1])/2,axis=0)
        signal=m*sqrt(n)*np.sin(u*t/sqrt(n))/(2*np.sqrt(sigma**2+(s*u*t)**2))
        assert np.all(odds(test)+1.e-9>=signal)
        assert np.all(odds(exact)+1.e-9>=signal-(w+K)*t)

if __name__=="__main__":
    assert __debug__
    for cfg in [((4,),.5,.3),((6,),.5,.23),((4,),1.,.4),((2,2,2),.5,.14)]:
        check(*cfg)
    print("84 small-system pattern/time pairs, both drive signs.")
    arithmetic()
    print("Only the small systems were diagonalized. All figures are theoretical.")
