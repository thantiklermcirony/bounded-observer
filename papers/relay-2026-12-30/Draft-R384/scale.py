"""Finite checks for Scale. See Scale.md for which estimates hold at large spin."""
from fractions import Fraction
from math import sqrt,ceil,sin
import numpy as np

def constants():
    S=512
    a=S*(S+1)
    assert sqrt(13*a)/8<231 and sqrt(13*a)/2<S*S
    assert S*(.5**.5)/sqrt(S)*((1/12)**.25)<8.61
    assert 1-1.5*sqrt(13/a)*(1+sqrt(2))>.98**2
    assert 1-1.5*sqrt(13/a)>.98
    assert 3*.05**2+2*8.61*.05+.001<.98
    assert sin(.512)/.512>.95
    assert .95*.05*S*.9>21.8
    assert .98*.99*.9*S/(2*sqrt(8.61**2+.512**2))>21.8
    assert sqrt(13*a/3)/50*64**(-3/16)<9.8
    assert sqrt(231)/8<1.9
    assert .0218-.0117-.000354>.009
    assert .59*.01+20*.0001<.009
    assert Fraction(9999,10000)**50000 < Fraction(7,1000)
    assert Fraction(50000,8*10**6)<Fraction(7,1000)
    print("Uniform bounds passed. Analytical examples for an even cube:")
    print("L  h/(2S)  M*  contacts  pattern-error  energy-error  lower-root-gap")
    count=0
    for L in (4,8,16,32,64,128,256,1024,4096,65536):
        N=L**3
        for h in (0.,.9*S/N**2,S/N**2,2*S/L**5.5,S/(64*L**2)):
            rho=max(1.,(h*N*N/S)**.25)
            M0=L*L*rho
            M=min(N,ceil(64*M0))
            b=2.5/L**3*M0/M
            t=L/2500
            W=t*b*sqrt(231*L*M) if M<N else 0.
            c=t**1.5*sqrt(13*a/3)*b*M**.75*N**(-.25)
            slow=t*b*sqrt(M/2)
            assert rho/L<=64**(-.25)+1.e-12
            assert abs(b*t*M/sqrt(N)-.001*rho/sqrt(N))<1.e-14
            assert W<.0019 and c<.0098 and slow<.000354
            assert .0218-W-c-slow>.009 and M<=65*M0
            count+=1
            if L in (256,65536) and h in (0.,2*S/L**5.5,S/(64*L**2)):
                print("%d %.4g %.6g %d %.6g %.6g %.7f"%(L,h/(2*S),M0,M,W,c,.0218-W-c-slow))
    print(count,"parameter cases. Large cubes are evaluated by formula only.")

def ring(n):
    # A small even ring checks identities only. This is not the three-dimensional theorem.
    dim=2**n
    levels=np.arange(dim)
    X=[];Y=[];Z=[]
    for j in range(n):
        x=np.zeros((dim,dim))
        x[levels,levels^(1<<j)]=.5
        z=np.diag(.5-((levels>>j)&1))
        X.append(x);Z.append(z);Y.append(-2j*z@x)
    eta=(-1)**np.arange(n)
    H=sum(sum(Q[j]@Q[j-1] for j in range(n)) for Q in (X,Y,Z)).real
    Xs=sum(e*x for e,x in zip(eta,X))/sqrt(n)
    Zs=sum(e*z for e,z in zip(eta,Z))/sqrt(n)
    B=sum(Y)/sqrt(n)
    T=.28
    times=np.linspace(.04,T,7)
    for h in (0.,.002,.15):
        G=H-h*sqrt(n)*Zs
        d,v=np.linalg.eigh(G)
        assert d[1]-d[0]>1.e-8
        K=G-d[0]*np.eye(dim)
        vac=v[:,0]
        sigma=np.linalg.norm(B@vac)
        vx=np.linalg.norm(Xs@vac)
        vz=np.linalg.norm(Zs@vac)
        assert sigma**2<=.5*sqrt(h*.5/4)+1.e-9
        assert abs(vz*vz-vx*vx)<=sqrt(n)*sigma*(2*.5*sqrt(n)*vx+sigma/sqrt(n))+1.e-9
        assert np.linalg.norm((B@Xs-Xs@B)+1j*Zs/sqrt(n))<1.e-9
        for m in (1,n//2,n):
            b=.06
            V=b*sum(e*x for e,x in zip(eta[:m],X[:m]))
            u=b*m/sqrt(n)
            w=np.linalg.norm((V-u*Xs)@vac)
            def states(A):
                g,U=np.linalg.eigh(A)
                return U@((U.T@vac)[:,None]*np.exp(-1j*g[:,None]*times))
            def cc(A):
                R=K@A-A@K
                return np.linalg.norm(A@R-R@A,2)
            F=cc(Xs)
            J=cc(V)
            assert J<=4.75*b*b*m
            for sign in [-1,1]:
                exact=states(K-sign*V)
                trial=states(-sign*u*Xs)
                e=(exact.conj()*(K@exact)).real.sum(0)
                assert np.all(e<=J*times**2/2+1.e-9)
                D=np.linalg.norm(exact-trial,axis=0)
                assert np.all(D<=w*times+np.sqrt(u*np.sqrt(J*F)/3)*times**1.5+1.e-9)

if __name__=="__main__":
    assert __debug__
    constants()
    for n in [4,6,8]: ring(n)
    print("3 rings, 9 launch states, 378 sign/time/contact comparisons passed.")
    print("No large spin simulation. No measured data.")
