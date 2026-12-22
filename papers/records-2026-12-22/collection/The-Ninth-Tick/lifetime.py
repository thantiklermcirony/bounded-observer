"""Check the open two-loop scatterer by finite evolution and a linear system.
All probability statements are predictions of the specified model.
"""
from fractions import Fraction as F
from pathlib import Path
import math, cmath, json, sys
import numpy as np
from scipy.linalg import solve_discrete_lyapunov


def cycle(n,m,p,A,B):
    """State just after a scattering, before the next propagation.
    Each column is an incoming mode. Last column and row are the open bus."""
    N=n+m
    u=np.array([math.sqrt(p),math.sqrt(1-p)])
    v=np.array([u[1],-u[0]])
    J=np.zeros((3,3))
    J[:2,:2]=np.outer(u,u)
    J[:2,2]=J[2,:2]=v
    assert np.max(abs(J.T@J-np.eye(3)))<1.e-12
    M=np.zeros((N+1,N+1),complex)
    M[1:n,0:n-1]=np.eye(n-1)
    M[n+1:N,n:N-1]=np.eye(m-1)
    M[np.ix_([0,n,N],[n-1,N-1,N])]=J@np.diag([A,B,1])
    assert np.max(abs(M.conj().T@M-np.eye(N+1)))<1.e-12
    init=np.zeros(N,complex)
    init[[0,n]]=u
    return M,init


def reference(n,m,p,A,B):
    """Mean residence if finite, retained probability if resonant."""
    g=math.gcd(n,m)
    D=n*p+m*(1-p)
    f=abs(A**(m//g)-B**(n//g))**2
    if f<1.e-20:return None,g/D
    return D*D/(g*p*(1-p)*f),0.


def direct():
    good=bad=0
    worst=0.
    for n in range(1,10):
        for m in range(1,10):
            for p in (.2,.5,.73):
                for alpha,beta in [(0.,0.),(math.pi,math.pi),(.37,2.21),(.7*n,.7*m),(.84,.39)]:
                    A,B=cmath.exp(1j*alpha),cmath.exp(1j*beta)
                    P,launch=cycle(n,m,p,A,B)
                    C=P[:-1,:-1]
                    mean,kept=reference(n,m,p,A,B)
                    if mean is None:
                        # Find unit-modulus eigenvectors of the open compression.
                        eig,V=np.linalg.eig(C)
                        keep=abs(abs(eig)-1)<1.e-9
                        assert keep.sum()==math.gcd(m,n)
                        Q,_=np.linalg.qr(V[:,keep])
                        assert abs(np.linalg.norm(Q.conj().T@launch)**2-kept)<1.e-10
                        assert np.linalg.norm(Q.conj().T@P[:-1,-1])<1.e-10
                        good+=1
                    else:
                        # Solve the full integrated survival equation on arm slots.
                        # vec(X) = vec(I) + (C^T ⊗ C^*) vec(X).
                        assert np.max(abs(np.linalg.eigvals(C)))<1
                        W=solve_discrete_lyapunov(C.conj().T,np.eye(n+m))
                        value=np.vdot(launch,W@launch).real
                        worst=max(worst,abs(value/mean-1))
                        assert abs(value/mean-1)<2.e-6,(n,m,p,value,mean)
                        bad+=1
    return dict(resonant=good,finite=bad)


def exact(n,m,H):
    # For equal splitting and the common minus sign use rational launch
    # and escape amplitudes. No floating-point powers or probability cutoff.
    a=[F(1)]
    S=[F(1)]
    for t in range(1,H+1):
        x=a[t-n] if t>=n else F(0)
        y=a[t-m] if t>=m else F(0)
        a.append(-(x+y)/2)
        S.append(S[-1]-((x-y)/2)**2)
        U=sum(r*r for r in a[max(t-n+1,0):])/2+sum(r*r for r in a[max(t-m+1,0):])/2
        assert S[-1]==U
    return S


def dephase(n,m,A,B,p,e,H):
    M,z=cycle(n,m,p,A,B)
    C=M[:-1,:-1]
    P=np.outer(z,z.conj())
    split=np.array([0]*n+[1]*m)
    env=np.where(split[:,None]==split[None,:],1.,1.-e)
    for _ in range(H):
        P=C@(P*env)@C.conj().T
    return float(np.trace(P).real)


def audit():
    pair=direct()
    S=exact(4,5,1024)
    assert float(abs(sum(S)-F(81,4)))<1.e-6
    for n,m in [(1,1),(2,2),(3,9),(6,4),(7,9),(5,4),(2,14)]:
        H=500
        vals=exact(n,m,H)
        M,z=cycle(n,m,.5,-1,-1)
        for v in vals:
            assert abs(np.vdot(z,z).real-float(v))<1.e-10
            z=M[:-1,:-1]@z
    timeline=[0,3,4,5,8,9,10,16,20,24,32,40,64,96,100,128,192,256]
    H=100
    eps=.02
    # Opposite arm drifts, each at most .02 rad in magnitude.
    correct=math.cos(eps)**(2*(H//4))
    wrong=20.25/(math.cos(9*eps/2)**2*(H+1))
    noise=[]
    for e in [0,.001,.01,.03,.05,.1,.25,1.]:
        noise.append([e]+[round(dephase(n,m,-1,-1,.5,e,H),10)
                          for n,m in [(4,4),(5,5),(4,5)]])
        for k,n in enumerate((4,5)):
            assert abs(noise[-1][1+k]-((1+(1-e)**n)/2)**(H//n))<1.e-9
    aliases=[]
    for n,m in [(4,4),(4,5),(4,6),(4,12),(5,7),(5,9),(5,11),(8,10),(9,12)]:
        v,s=reference(n,m,.5,-1,-1)
        aliases.append([n,m,math.gcd(n,m),round(s,9),None if v is None else round(v,9)])
    return dict(linear_checks=pair,case='nominal 4 and 5, common phase pi, p=1/2',
                mean=20.25,retention=[[i,round(float(S[i]),11)] for i in timeline],
                retention_first_24=str(S[24]),budget_H100_eps002=dict(
                matched_lower=round(correct,9),wrong_upper=round(wrong,9),
                blind_upper=round((1+wrong)/2,9)),
                dephasing_columns=['e','4,4','5,5','4,5'],dephasing=noise,
                examples_columns=['n','m','g','indefinite_fraction','mean_if_finite'],
                examples=aliases)

if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable Python assertions.')
    p=Path(__file__).with_suffix('.json')
    v=audit()
    if '--record' in sys.argv:p.write_bytes((json.dumps(v,indent=2)+'\n').encode())
    else:assert v==json.loads(p.read_text(encoding='utf8'))
    print(v)
