"""Three schedule test. Rational positive-volume bounds, then numerical matrices."""
from fractions import Fraction as F
from math import comb
import numpy as np
import mpmath as mp
P=2**40
Q=1024
pi=F(22,7)
v=F(1415,1000)
lo=F(1414,1000)
J=F(20480,1001)
e=F(1,2**20)
l=16*pi*v/(17*P*e*J)
d=2*e+8*l
assert d < F(347,10**8)
g=pi*F(35,8)/(lo*P)
z1=max(12*d/15,24*g)
z2=max(120*d/225,480*g)
m=1-d-F(Q,2*P)
dot=100*z1
ddot=dot+10000*z2
assert m>dot and 4*m>5*dot+ddot and 8*m>2*dot+ddot
B=20*pi
project=2*((v*B+B*B/(4*P))/Q)**10
res=76*(z2/(4*m)+5*z1**2/(16*m**2)+(z1*F(101,10)+175)/m**2)/(4*P)
ctrl=8*pi*g/(4*(1-g)**2)
mix=128*pi/17*F(15,8)*d**2/(1-d)**4
delay=8*pi/(2*lo*P*(1-g)**2)+F(3,8)*(J/2)*d**2/(1-d)**3
err=res+project+ctrl+mix+delay*F(101,10)
assert err < F(5,10**9)
assert 100*d/m**2<F(1,1000)
print('Half-line norm bound %.10g, maximum mixed residual %.10g'%(float(err),float(mix)))
assert 2-2*F(5,10**9)**2>1+F(16,17)
print('Full Schmidt number threshold',1+F(16,17))
mp.mp.dps=70
eps=mp.mpf(2)**-20
lam=16*mp.pi*mp.sqrt(2)/(17*P*eps*(mp.mpf(20480)/1001))
def phase(z):
    return 60*mp.sqrt(2)*P*sum(mp.binomial(mp.mpf('.5'),k)*z**k*
        64**k/((6*k+1)*comb(6*k,3*k)) for k in range(2,16,2))
def calc(s,delta=0):
    # Same calibration at every setting. Unintended bank gain varies.
    def element(j,l):
        x=2*eps*int(j)/8
        y=lam*int(l)
        b=phase(x*(1+delta)+s*y) if s else phase(x*(1+delta))+phase(y)
        return complex(mp.exp(-1j*(b-phase(x)-phase(y))))
    return np.array([[element(j,l) for l in k] for j in k])/np.sqrt(n)
n=17
k=np.arange(-8,9)
W=np.exp(2j*np.pi*np.outer(k,k)/n)/np.sqrt(n)
# PZ and PX. Column-major convention fixed by consistent flattening.
uz=np.array([np.kron(a,a) for a in np.eye(n)]).T
ux=np.array([np.kron(a,a.conj()) for a in W.T]).T
Pz=uz@uz.conj().T
Px=ux@ux.conj().T
ideal=np.eye(n).ravel()/np.sqrt(n)
assert np.max(abs(Pz@Px-np.outer(ideal,ideal)))<1e-14
assert np.max(abs((Pz+Px)@ideal-2*ideal))<1e-14
def stats(s,drift):
    M=calc(s,drift)@W.conj().T
    decoded=k[np.argmax(abs(M)**2,axis=1)]
    if s<0:M=M[:,::-1]
    state=M/np.sqrt(n)
    assert abs(np.linalg.norm(state)-1)<1e-13
    success=np.mean(np.max(abs(M)**2,axis=1))
    score=np.real(np.vdot(state.ravel(),(Pz+Px)@state.ravel()))
    return decoded,success,score,np.linalg.svd(state,compute_uv=False)
for s in [1,-1,0]:
    code,acc,score,sv=stats(s,0.)
    assert np.array_equal(s*k,code)
    assert abs(acc-1)<1e-13
    assert abs(score-(2 if s else 2/n))<1e-13
    assert np.count_nonzero(sv>1e-9)==(17 if s else 1)
    print('Schedule %+d  j=5 yields %2d  two-basis score %.9f'%(s,code[13],score))
for drift in [.001,.01,.02,.03,.04,.05]:
    code,acc,score,sv=stats(1,drift)
    print('Bank gain +%4.1f%%   score %.8f   certified rank >= %2d'%(drift*100,score,max(1,min(17,int(np.ceil(n*(score-1)-1e-10))))))
print('PASS')
