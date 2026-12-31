"""A closed history on the total bare-energy-three sector. No external age labels."""
from itertools import product
from math import sqrt,pi
from fractions import Fraction as F
import numpy as np

def check(a,b,tol=5e-12):np.testing.assert_allclose(a,b,rtol=0,atol=tol)

# j record mode, r clock, d spent source, e exhaust.
sites=[t for t in product(range(7),range(2),range(4),range(3)) if sum(t)==3]
def ket(t):return np.eye(len(sites))[:,sites.index(t)]
def proj(v):return np.outer(v,v.conj())
def dot(v):return float(np.vdot(v,v).real)
def reflect(x,y):
    check(dot(x),1);check(dot(y),1)
    z=x-y
    if dot(z)<1e-24:return np.eye(len(x))
    return np.eye(len(x))-2*proj(z)/dot(z)

N=len(sites)
assert N==15
I=np.eye(N)
Q=np.diag([t[0]+t[1] for t in sites])
beta=np.array([343,147,168,43,24,3,1])/729
P=np.zeros_like(I)
for d,e in product(range(4),range(3)):
    z=np.array([sqrt(beta[j]) if dd==d and ee==e else 0 for (j,r,dd,ee) in sites])
    if dot(z)>0:P+=proj(z)/dot(z)
check(P@P,P);check(P@Q,Q@P)
tape=np.eye(4)
flip=np.eye(2)[::-1]
judge=np.kron(I-P,tape)+np.kron(P,np.kron(flip,np.eye(2)))
record=np.kron(I,tape[:,[0,1,3,2]])
read=np.kron(I,np.diag([0,1,0,1]))
output=np.kron(I,np.diag([0,0,1,1]))
origin=ket((0,0,3,0))
base=np.kron(origin,tape[:,0])
for sign in (-1,1):
    mu=np.array([1+sign/2,1-sign/4,1-sign/4])/3
    psi=sum(sqrt(mu[j]/2)*ket((j,r,3-j-r,0)) for j,r in product(range(3),range(2)))
    prepare=reflect(origin,psi)
    check(prepare@origin,psi)
    def reduced(state):
        a=np.zeros((3,2,4),complex)
        for v,(j,r,d,e) in zip(state,sites):
            if e==0 and j<3:a[j,r,d]=v
        b=a.reshape(6,-1)
        return b@b.conj().T
    ages=np.arange(4)*pi/2
    average=sum(proj(np.kron(np.sqrt(mu)*np.exp(1j*np.arange(3)*t),
                              np.array([1,np.exp(1j*t)])/sqrt(2))) for t in ages)/4
    check(average,reduced(psi))
    p1=np.array([F(1,6),F(6284600,42497361),F(11397376,42497361)],float)
    p2=np.array([F(0),F(45690535,169989444),F(137071605,2115424192)],float)
    p3=np.array([0.,0.,1593171827/19038817728])
    a=np.stack([p1,p2,p3]) if sign<0 else np.diag([1,0,0])@np.tile(mu,(3,1))
    check(a.sum(axis=0),mu)
    convert=I.copy()
    for i,r,d in product(range(3),range(2),range(4)):
        if i+r+d!=3:continue
        x=ket((i,r,d,0))
        y=sum(sqrt(a[e,i]/mu[i])*ket((i-e,r,d,e)) for e in range(i+1))
        convert=reflect(x,y)@convert
    z=convert@psi
    check(prepare@prepare,I);check(convert@convert,I)
    local=np.diag([j+e for j,r,d,e in sites])
    check(convert@local,local@convert)
    unc=sum(mu[i]/2*dot(P@convert@ket((i,r,3-i-r,0))) for i,r in product(range(3),range(2)))
    score=dot(P@z)
    check(score,1945993/2086080 if sign<0 else .9737664967033722)
    assert unc<.85
    launch,write=np.kron(prepare,tape),np.kron(convert,tape)
    gates=[launch,write,judge,record,record.T,judge.T,write.T,launch.T]
    levels=N*4
    U=np.zeros((8*levels,8*levels))
    V=np.eye(levels)
    state=[]
    for i,g in enumerate(gates):
        check(g.T@g,np.eye(levels))
        U[((i+1)%8)*levels:((i+1)%8+1)*levels,i*levels:(i+1)*levels]=g
        state.append(V@base)
        V=g@V
    check(V,np.eye(levels))
    check(np.linalg.matrix_power(U,8),np.eye(8*levels))
    h=np.concatenate(state)/sqrt(8)
    check(U@h,h);check(dot(h),1)
    check([dot(read@x) for x in state],[0,0,0,0,score,0,0,0])
    check([dot(output@x) for x in state],[0,0,0,score,score,score,0,0])
    check((output-read)@state[4],np.zeros(levels))
    # Pull both notebook branches back and test an invariant readout.
    V4=record@judge@write@launch
    d3=np.kron(proj(origin),tape)
    p,q=score,1-score
    u=V4.T@read@state[4]/sqrt(p)
    v=V4.T@(np.eye(levels)-read)@state[4]/sqrt(q)
    chi=sqrt(q)*u-sqrt(p)*v
    check(sqrt(p)*u+sqrt(q)*v,base)
    check(d3@chi,np.zeros(levels))
    check(dot(chi),1)
    for t in np.linspace(0,sqrt(p*q),17):
        alpha=.5+sqrt(.25-t*t)
        E0=proj(sqrt(alpha)*base+t/sqrt(alpha)*chi)
        check(np.linalg.norm(d3@E0@(np.eye(levels)-d3),ord=2),t)
        block=E0
        for i,g in enumerate(gates):
            if i==4:
                success=dot(block@read@state[4])+dot((np.eye(levels)-block)@(np.eye(levels)-read)@state[4])
                check(success,.5+(p-q)*sqrt(.25-t*t)+2*sqrt(p*q)*t)
            block=g@block@g.T
        check(block,E0)
    check(success,1)
    print("Source",sign,"sealed invariant guess %.10f, perfect read launch coupling %.10f"%(p,sqrt(p*q)))
    omega=np.exp(2j*pi/8)
    orbit=np.zeros((8,8*levels))
    for i in range(8):orbit[i,i*levels:(i+1)*levels]=state[i]
    for j in range(8):
        eig=(omega**(-j*np.arange(8))@orbit)/sqrt(8)
        check(U@eig,omega**j*eig)
        check(np.exp(-1j*(6*pi+2*pi*((-j)%8)/8)),omega**j)
    # Additional notebook keeps a copy of the flag outside the recovery.
    with_note=np.stack([(np.eye(levels)-read)@state[4],read@state[4]])
    for g in gates[4:]:with_note=with_note@g.T
    overlap=float(np.linalg.norm(with_note@base)**2)
    check(overlap,score**2+(1-score)**2)
    print("Source",sign,"internal pass %.10f, same marginals dephased %.10f, bare return with additional notebook %.10f"%(score,unc,overlap))
print("15 bare-energy states, two bits, eight controller positions. Period eight on all 480 active dimensions.")
print("Both stationary histories and moving launches checked. Inner controls keep the source complement sealed.")
