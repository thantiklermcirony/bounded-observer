"""Explicit finite examples. No imported physics package or optimisation."""
import numpy as np
from math import sqrt
from itertools import product

r=sqrt(3)
B=3*r
J=(4+B)/2
x=np.array([[0.,1.],[1.,0.]])
z=np.diag([1.,-1.])
eye=np.eye(2)
basis=np.eye(3)
zero=eye[0]
phi=np.array([1.,0.,0.,1.])/sqrt(2)
kron=np.kron
sides=[(0,1),(1,2),(2,0)]
def outer(v):
    return np.outer(v,v.conj())
def scores(A,M,rho):
    return np.array([[np.trace(kron(a,b)@rho).real for b in M] for a in A])
def signed(table):
    return sum(table[k,i]-table[k,j] for k,(i,j) in enumerate(sides))
def vertex(u):
    c=1-2*u*u
    l=2*u*sqrt(1-u*u)
    return (c*x+l*z,c*x-l*z,-x)
def answer(M):
    return [(M[i]-M[j])/np.linalg.norm(M[i]-M[j],2) for i,j in sides]
def one(p):
    c=2-p
    u=2*c/(p+sqrt(p*p+8*c*c))
    return u,4*sqrt(1-u*u)*(c*u+p)

def attaining(p,eta):
    w=1-p+p*eta
    u,G=one(p*eta/w)
    M=vertex(u)
    A=answer(M)
    h=signed(scores(A,M,outer(phi)))
    N=vertex(.5)
    k=signed(scores(answer(N),N,outer(phi)))
    # Zero branch, common uniform sign stored on both sides.
    v=0.
    for t in eye:
        responses=[np.sign(t@(M[i]-M[j])@t)*eye for i,j in sides]
        v+=signed(scores(responses,M,outer(kron(t,t))))/2
    # Bell branch, matching coherent controllers block diagonal in the signal.
    result=(1-p)*v+p*(eta*h+(1-eta)*k)
    bound=w*G+p*(1-eta)*B
    assert abs(result-bound)<2e-12
    return result

def witness(t):
    # Bob's signal is the first tensor factor locally.
    N=(z,-z/2+r*x/2,-z/2-r*x/2)
    A=answer(N)
    pair=[sqrt(1-t)*basis[0]+s*sqrt(t)*basis[1] for s in (1,-1)]
    M=[kron(z,np.eye(3))]
    for v,n in zip(pair,N[1:]):
        M.append(kron(-z,outer(v))+kron(n,np.eye(3)-outer(v)))
    for o in M: assert np.allclose(o@o,np.eye(6))
    def compress(v):
        C=kron(eye,v[:,None])
        return [C.T@m@C for m in M]
    for v in pair:
        n=compress(v)
        y0=sum(abs(zero@(n[i]-n[j])@zero) for i,j in sides)
        assert abs(y0-4)<1e-12
    y1=sum(w*signed(scores(A,compress(v),outer(phi)))
           for w,v in [(t,basis[1]),(1-t,basis[2])])
    rho=(outer(pair[0])+outer(pair[1]))/2
    sigma=t*outer(basis[1])+(1-t)*outer(basis[2])
    assert np.allclose(rho@sigma,sigma@rho)
    e=.5-.25*np.linalg.norm(rho-sigma,'nuc')
    efull=.5-.25*np.linalg.norm(kron(outer(zero),rho)-kron(eye/2,sigma),'nuc')
    deficit=J-(4+y1)/2
    assert abs(e-t/2)<1e-12 and abs(efull-t/4)<1e-12
    assert abs(deficit-2*r*e**2)<1e-12
    return e,efull,deficit

def mimic():
    N=vertex(.5)
    A=answer(N)
    visibility=4/B
    state=visibility*outer(phi)+(1-visibility)*np.eye(4)/4
    table=scores(A,N,state)
    assert abs(signed(table)-4)<1e-12
    assert abs(signed(scores(A,N,outer(phi)))-B)<1e-12
    for rho in [state,outer(phi)]:
        for axes in [(0,2),(1,3)]:
            assert np.allclose(rho.reshape(2,2,2,2).trace(axis1=axes[0],axis2=axes[1]),eye/2)
    good=[]
    for row in product([-1,1],repeat=6):
        c=np.outer(row[:3],row[3:])
        if signed(c)==4:
            good.append(row)
    assert len(good)==12 and np.allclose(np.mean(good,axis=0),0.)
    assert np.allclose(np.mean([np.outer(v[:3],v[3:]) for v in good],axis=0),table)
    print('Common marginals I/2. Scores 4 and 3 sqrt(3). All nine branch-zero correlations')
    print(np.rint(3*table).astype(int),' / 3, exactly matched by uniform mixture of 12 local assignments.')

def run():
    mimic()
    for eta in [1,.5,.25,.01]:
        for p in np.linspace(.005,.995,199): attaining(p,eta)
        y=attaining(.5,eta)
        print(f'eta={eta:.2f}  fair, one blind  Y={y:.10f}  win={.5+y/12:.10f}')
    gamma=2*(J-one(.5)[1])
    for t in np.linspace(0,1,201): witness(t)
    print('  t       e(memory)   e(full)    deficit       classical max e')
    for t in [.25,.10,.05,.01,.001,.0001]:
        e,b,d=witness(t)
        print(f'{t:7.4f}  {e:10.7f} {b:10.7f} {d:13.10f} {d/gamma:15.11f}')
        if t<gamma/r: assert d<gamma*e
    print('201 mixed examples checked with complete joint Bob measurements.')
if __name__=='__main__':
    run()
