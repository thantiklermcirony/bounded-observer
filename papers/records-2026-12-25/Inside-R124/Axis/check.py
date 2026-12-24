"""Autonomous spin comparison. Exact arithmetic and separate numerical tests."""
from fractions import Fraction as F
from math import comb,isqrt,sqrt,pi

from collections import Counter
import numpy as np

def upper_sqrt(q):
    b=10**26
    return F(isqrt((q*b*b)//1)+1,b)
P0=2**40
s0=F(182012220447,10**18)
def moment(n):
    # Beta integrals after expanding (2x-1)^n.
    return sum(F((-1)**(n-i)*comb(n,i)*2**i,(6*n+i+1)*comb(6*n+i,3*n)) for i in range(n+1))
assert moment(2)==F(1,180180)
def atan_bounds(b):
    a=[F((-1)**i,(2*i+1)*b**(2*i+1)) for i in range(18)]
    return sum(a),sum(a[:-1])
l5,u5=atan_bounds(5)
l239,u239=atan_bounds(239)
pi_min,pi_max=16*l5-4*u239,16*u5-4*l239
def band(r):
    assert (4+s0)/(64*r)<F(1,25)
    c=F(1)
    z=0
    for i in range(1,21):
        c*=F(3-2*i,2*i)
        if i%2==0:z+=c*((4-s0)**i-(4+s0)**i)*moment(i)/r**i
    assert z>0
    tail=8*P0*F(1,25)**21*F(25,24)
    root=upper_sqrt(r)
    return 2*P0*(root-F(1,10**26))*z-tail,2*P0*root*z+tail
angle=max(pi_max/2-band(2+F(1,2**20))[0],band(2-F(1,2**20))[1]-pi_min/2)
assert 0<angle<F('1.2e-6')
assert (P0*s0/180180)**2<F('.43')**2*F('1.9')**3
assert 4+32*s0<F('4.01') and 2-F(1,2**20)-F('4.01')/64>F('1.9')
direct_tail=F(sum(comb(512,k)*3**k for k in range(129)),4**512)
assert direct_tail<F('1e-70') and angle**2/4+direct_tail<F('3.6e-13')
print('Pair angle bound %.9g; 64 reporter failure bound %.9g'%(float(angle),float(angle**2/4+direct_tail)))
alpha=F(1,2**46)
assert P0*alpha==F(1,64)
assert 2*F(1,256)+512*alpha < F(1,120)
assert F(4)**2/F('2.1')>(2*pi_max/3)**2
assert F(5)**2/F('1.9')<(4*pi_min/3)**2
rerr=5*alpha*512**2/4
assert angle<F('1.124e-6')
assert angle**2/4+(upper_sqrt(direct_tail)+rerr)**2<F('3.16e-13')
return_err=2*pi_max*F(1,2**20)/2
# |sqrt(2/r)-1|=|2-r|/(sqrt(r)*(sqrt(2)+sqrt(r))) < |2-r|/2.
assert 2*pi_max*upper_sqrt(F(2)) < 9
near=(upper_sqrt(F(512,4))*return_err+9*alpha*512**2/4)**2
assert near<F('1.2e-9')
print('Common root phase residual %.9g; return noninitial position %.9g'%(float(rerr),float(near)))
def certified(n,d):
    s=F(182012220447,10**18)
    q=n*(F('0.0000012')**2+F('0.43')**2*s*s*(n-1))/2
    c=comb(n+d,d)
    return c,q,(upper_sqrt(q)+upper_sqrt(F(1,c)))**2

N,d=32,12
C,q,emax=certified(N,d)
M=N+d
L=2048
E=d*(2*N+d+1)
gap=128
readers=64
last=E+gap+readers
tail=F(sum(comb(L,k)*3**k for k in range(last)),4**L)
assert E==sum(2*m for m in range(N+1,M+1))==924
assert q < F('2.7e-11') and emax < F('1.5e-10') and tail<F('1e-70')
print('Writer and comparison')
print('N=%d d=%d choose=%d writer failure <= %.8g  ideal minus %.8g'%(N,d,C,float(q),1/C))
print('links to comparison %d; last reporter %d; arrival tail %.8g'%(E,last,float(tail)))
print('all-report worst case upper bound %.9g'%float(emax+tail))
# Each insertion chooses a position uniformly. Count the resulting strings exactly.
for n in range(1,9):
    for r in range(1,6):
        paths=Counter({(0,)*n:1})
        for m in range(n+1,n+r+1):
            nxt=Counter()
            for a,count in paths.items():
                for j in range(m):
                    b=list(a)+[1]
                    for k in range(m-1,j,-1):b[k-1],b[k]=b[k],b[k-1]
                    nxt[tuple(b)]+=count
            paths=nxt
        assert len(paths)==comb(n+r,r) and len(set(paths.values()))==1
        assert sum(F(v,sum(paths.values()))**2 for v in paths.values())==F(1,comb(n+r,r))
print('40 insertion examples, exact symmetric projection probability')
# Compare general-axis optimum and the stronger bound when Z is given.
def kraw(s,r,m):
    return sum((-1)**i*comb(s,i)*comb(m-s,r-i) for i in range(r+1))
for n,r in [(1,1),(4,2),(32,12),(100,1),(100,2),(100,3),(1000,3)]:
    m=n+r
    c=comb(m,r)
    b=sum(comb(n,i)*comb(r,i)**2 for i in range(r+1))
    moment=0
    moment4=0
    e=0.
    for j in range(m+1):
        k=kraw(j,r,m)
        u=comb(m,j)
        moment+=u*k*k
        moment4+=u*k**4
        z=F(k*k,c*c)
        e+=float(F(u,2**m)*z)/(2*(1+sqrt(float(1-z))))
    assert moment==2**m*c
    assert moment4==2**m*sum(comb(m,2*i)*(comb(2*i,i)*comb(m-2*i,r-i))**2
                             for i in range(min(r,n)+1))
    lo=F(1,4*b)
    hi=F(1,4*c)+F(moment4,4*2**m*c**4)
    assert float(lo)-1e-16<=e<=float(hi)+1e-16
    print('N=%4d d=%2d  no axis %.7g  Z given %.7g  ladder lower %.7g'%
          (n,r,1/(2*c),e,float(lo)))
# Independent complex-amplitude test, including a coherent finite common environment.
def ket(i,n):return np.eye(n,dtype=complex)[:,i]
def kron(*factors):
    a=factors[0]
    for b in factors[1:]:a=np.kron(a,b)
    return a
def evolve(H,t):
    w,U=np.linalg.eigh(H)
    return (U*np.exp(-1j*t*w))@U.conj().T
rng=np.random.default_rng(124)
X=np.array([[0,1],[1,0]])
Z=np.diag([1,-1])
I=np.eye(2)
# Two data spins, one mark. Internal three-valued selector.
m=3
P=[np.eye(8).reshape([2]*6).swapaxes(j,j+1).reshape(8,8) for j in range(2)]
D=np.diag([i.bit_count() for i in range(8)])
Jx=sum(kron(*(X if i==j else I for i in range(3))) for j in range(3))
background=kron(D@D,X)+kron(Jx,Z)+kron(np.eye(8),Z)
for a in P:assert np.linalg.norm(np.kron(a,I)@background-background@np.kron(a,I))<1e-12
F3=np.exp(2j*pi*np.outer(np.arange(3),np.arange(3))/3)/sqrt(3)
H=kron(F3,np.eye(16))
U=H.copy()
for j in (1,0):
    test=np.diag([int(l<=j) for l in range(3)])
    U=(kron(test,P[j],I)+kron(np.eye(3)-test,np.eye(16)))@U
U=H.conj().T@U
V=evolve(kron(np.eye(3),background),.725)
assert np.linalg.norm(V@U-U@V)<1e-12
for i in range(10):
    basis=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
    for sign in (0,1):
        a=basis[:,sign]
        b=basis[:,0]
        state=U@V@kron(ket(0,3),a,a,b,ket(0,2))
        assert abs(np.linalg.norm(state[:16])**2-[1,1/3][sign])<1e-12
print('20 tests of coherent comparison with a common noncommuting spin environment')
# A second small dense walk. One witness and one mark. Token selector and reporter.
# Full energy-conserving matrix, 7 clock positions, 4 spin basis states, 2 choices,
# 3 reporter states. The reader sees blank 0, same 1 or opposite 2.
l=6
swap=np.eye(4).reshape(2,2,2,2).swapaxes(0,1).reshape(4,4)
h=(X+Z)/sqrt(2)
mix=kron(h,np.eye(4),np.eye(3))
test=kron(np.diag([1,0]),swap,np.eye(3))+kron(np.diag([0,1]),np.eye(12))
tick=sum(kron(np.diag(ket(s,2)),np.eye(4),np.eye(3)[[s+1,0,2] if s==0 else [2,1,0]]) for s in range(2))
gates=[mix,test,np.eye(24),mix,tick,np.eye(24)]
host=kron(np.eye(l+1),I,np.diag([0,1,1,2]),np.eye(3))
walk=np.zeros_like(host,dtype=complex)
for i,gate in enumerate(gates):
    step=kron(np.outer(ket(i+1,l+1),ket(i,l+1)),gate)
    walk+=sqrt((i+1)*(l-i))*(step+step.conj().T)/2
assert np.linalg.norm(host@walk-walk@host)<1e-12
A=host+walk+l*np.eye(len(walk))/2
assert np.linalg.eigvalsh(A)[0]>-1e-11
for t in (.45,2*pi/3,pi,1.31*pi,2*pi):
    out=evolve(A,t)
    p=np.sin(t/2)**2
    ready=sum(comb(l,i)*p**i*(1-p)**(l-i) for i in range(5,l+1))
    for sign in (1,-1):
        plus=np.array([1,-1j])/sqrt(2)
        datum=plus if sign==1 else plus.conj()
        start=kron(ket(0,l+1),ket(0,2),datum,plus,ket(0,3))
        r=out@start
        stats=np.sum(abs(r.reshape(-1,3))**2,axis=0)
        a=1 if sign==1 else .5
        assert np.max(abs(stats-[1-ready,ready*a,ready*(1-a)]))<1e-12
print('Full 168-state autonomous Hamiltonian, 10 reporter distributions and recurrence passed')
# Encoded pair. First hop coherently copies the relative sign. The same reduced
# one-spin states cannot be distinguished. The fifth hop fills a remote reporter.
Y=np.array([[0,-1j],[1j,0]])
YL=(kron(Y,X)-kron(X,Y))/2
neg=(YL@YL+YL)/2
assert np.linalg.norm(neg@neg-neg)<1e-14
gates=[kron(I,np.eye(4)-neg,np.eye(3))+kron(X,neg,np.eye(3))]+[np.eye(24)]*3+[tick,np.eye(24)]
walk=np.zeros_like(host,dtype=complex)
for i,gate in enumerate(gates):
    step=kron(np.outer(ket(i+1,l+1),ket(i,l+1)),gate)
    walk+=sqrt((i+1)*(l-i))*(step+step.conj().T)/2
assert np.linalg.norm(host@walk-walk@host)<1e-12
for t in (pi,2*pi/3,2*pi):
    p=np.sin(t/2)**2
    ready=sum(comb(l,i)*p**i*(1-p)**(l-i) for i in range(5,l+1))
    out=evolve(host+walk+l*np.eye(len(walk))/2,t)
    for angle in (pi/2,1.14,.25):
        for sign in (1,-1):
            spin=(ket(1,4)+np.exp(-1j*angle*sign)*ket(2,4))/sqrt(2)
            red=spin.reshape(2,2)
            assert np.linalg.norm(red@red.conj().T-I/2)<1e-14
            assert np.linalg.norm(red.conj().T@red-I/2)<1e-14
            r=out@kron(ket(0,l+1),ket(0,2),spin,ket(0,3))
            stats=np.sum(abs(r.reshape(-1,3))**2,axis=0)
            a=(1+sign*np.sin(angle))/2
            assert np.max(abs(stats-[1-ready,ready*a,ready*(1-a)]))<1e-12
print('Encoded pair, blind separate spins and 18 autonomous remote distributions passed')
