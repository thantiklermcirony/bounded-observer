"""R127 positive-volume returns and an internal trigger. Python + NumPy.
Rational estimates prove the stated budgets. The matrix computations separately
check the ideal finite-dimensional design and its failure after the horizon.
"""
from fractions import Fraction as F
from math import comb
import numpy as np

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled.")
P=2**40
Q=1024
v,lo,pi=F(1415,1000),F(1414,1000),F(22,7)
assert lo**2<2<v**2
J=F(60*64**2,13*comb(12,6))
assert J==F(20480,1001)
eps=F(1,2**20)
lam=16*pi*v/(17*P*eps*J)
delta=eps+8*lam
g=pi*F(35,8)/(lo*P)
z=max(g,delta)
z1=max(24*g,12*delta/30)
z2=max(480*g,120*delta/900)
m=1-z-F(Q,2*P)
dot=128*z1
ddot=dot+128**2*z2
assert m>dot and 4*m>5*dot+ddot and 8*m>2*dot+ddot
print('Stress inequalities through scale 128 and frequency band passed.')
B1=F(101,10)
B2=F(175)
assert pi**2*400/39<B1**2 and pi**4*20**3*56/(39*37)<B2**2
B=20*pi
leak=((v*B+B**2/(4*P))/Q)**10
r=(z2/(4*m)+5*z1**2/(16*m**2)+z1*B1/m**2+B2/m)/(4*P)
shift=8*pi/(2*lo*P*(1-g)**2)+F(3,8)*J*delta**2/(1-delta)**3
phase=8*pi*g/(4*(1-g)**2)+128*pi/17*F(15,8)*delta**2/(1-delta)**4
e=shift*B1+phase
assert 128*z/m**2+10001*shift<F(1,1000)
assert 2*leak<F(5,10**11) and r<F(4,10**11) and e<F(95,10**11)
# During the first central pulse compare to the monotone cumulative profile.
dg=pi/(2*lo*P*(1-g)**2)
amp=g/(4*(1-g)**2)
phaseg=pi*g/(4*(1-g)**2)
part=amp+phaseg+dg*B1/(1-g)
assert part<F(3,10**11)
assert F(225,100)**2>5 and v*r*72+2*leak+F(225,100)*(e+part)<F(1,10**8)
tleft=(F(299,3)-F(501,1000)-1)/lo
tright=(F(301,3)+F(501,1000)-1)/lo
assert tleft<tright<72
print('First trigger partial slot discrepancy below 3e-11; transition probability error below 2e-8.')
for name,value in [('projection',2*leak),('residual per unit',r),('phase per pass',phase),
                   ('full shift per pass',shift),('profile error per pass',e)]:
    print(name, format(float(value),'.10g'))
print('Visits   Shift sum       Endpoint error    Hold error        Hold failure')
for n in [1,2,100,10000]:
    a=2*leak+128*n*r
    end=a+n*e
    hold=a+2*n*e
    assert end<F(62*n,10**10) and hold<F(71*n,10**10)
    print('%5d    %.6e    %.6e      %.6e      %.6e'%(n,float(n*shift),float(end),float(hold),float(hold**2)))

# Ideal mirror-symmetric circuit with n hidden ages per answer.
def shift_root(n,t=1):
    k=np.arange(n)
    basis=np.exp(2j*np.pi*np.outer(k,k)/n)/np.sqrt(n)
    phase=np.angle(np.exp(-2j*np.pi*k/n))
    return (basis*np.exp(.5j*phase*t))@basis.conj().T

def tap(y,n,t=1):
    size=1+17*n
    diff=np.zeros(size,dtype=complex)
    diff[0],diff[1+y*n]=1,-1
    return np.eye(size)+(np.exp(-1j*np.pi*t)-1)*np.outer(diff,diff)/2

def half(n,t=1):
    a=np.eye(1+17*n,dtype=complex)
    a[1:,1:]=np.kron(np.eye(17),shift_root(n,t))
    return a

def close(a,b):
    np.testing.assert_allclose(a,b,atol=2e-12,rtol=2e-12)
for n in (1,2,3,5):
    H=half(n)
    S=np.roll(np.eye(n),1,axis=0)
    close(shift_root(n)@shift_root(n),S)
    eye=np.eye(1+17*n)
    expected=H[:,1:].reshape(1+17*n,17,n)
    initial=eye[:,0]
    for y in range(17):
        gate=H@tap(y,n)@H
        close(gate.conj().T@gate,eye)
        close(gate@initial,expected[:,y,0])
        close(gate@expected[:,y,-1],initial)
        if n==1:continue
        incoming=expected[:,:,:-1].reshape(len(H),-1)
        goal=expected[:,:,1:].reshape(len(H),-1)
        close(gate@incoming,goal)
        # All pairs of first symbol and new symbol, all eligible ages.
        for t in (.11,.5,.79):
            a=half(n,t)
            p=tap(y,n,t)
            close(p@H@incoming,H@incoming)
            for output in (a@incoming,a@tap(y,n)@H@incoming):
                tensor=output[1:].reshape(17,n,17,n-1)
                keep=np.sum(abs(tensor)**2,axis=1)
                close(keep,np.repeat(np.eye(17)[:,:,None],n-1,axis=2))
    print(f'N={n} dimension {1+17*n}: all 17 first labels, age advances, return reset and partial gates passed.')

# First reading and return. Forward R126 sign to meter, and the same pulse axes
# reversed. A subsequent touch can see a different meter without changing memory.
n=4
s=np.arange(-8,9)
W=np.exp(2j*np.pi*np.outer(s,s)/17)/np.sqrt(17)
D=np.diag(np.exp(1j*.317*s*s))
H=half(n)
gates=[H@tap(k,n)@H for k in range(17)]
I=np.eye(17)
failed_inverse=0
for j in range(17):
    linear=np.diag(np.exp(2j*np.pi*s[j]*s/17))
    f=[W,linear@D,W.conj().T@D.conj().T]
    state=np.zeros((17,len(H)),complex)
    state[8,0]=1
    for i in range(n):
        if i%2==0:
            for op in f:state=op@state
        recovered=np.array([g@col for g,col in zip(gates,state)])
        fidelity=np.linalg.norm(recovered[:,1+j*n:1+(j+1)*n])**2
        close(fidelity,1)
        if i%2==1:
            for op in f[::-1]:recovered=op@recovered
            if i==1 and np.linalg.norm(recovered[8])**2<.99:failed_inverse+=1
        state=recovered
assert failed_inverse>0
print('Synthetic local phase, 4 visits: memory retains every first input.')
print('Returning meter outside 99% blank fidelity:',failed_inverse,'of 17')
print('PASS')
