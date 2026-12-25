"""R187 three groups. Integer and rational enclosures, Python standard library."""
from fractions import Fraction as F
from math import factorial

lam=768768
eta=F(1,36)
N=3
def B(k):return F(4**(3*k)*factorial(3*k)**2,factorial(6*k+1))
def binom(x,k):
    u=F(1)
    for i in range(k):u*=F(x-i,i+1)
    return u

def bound(x,l,h,err):
    assert F(l)<x-err<=x+err<F(h),(float(x),l,h)
def atan(q):
    return sum(F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(24))
pi=16*atan(5)-4*atan(239)
pie=F(16,49*5**49)+F(4,49*239**49)
bound(pi,'3.14159265358979','3.14159265358980',pie)
def centered(x,err):
    k=round(x/(2*pi))
    return x-2*k*pi,err+abs(2*k)*pie
def around(x,err):
    n=int(x*10**8)
    assert abs(x-F(n,10**8))+err<F(1,10**8)
    def show(j):return ('-' if j<0 else '')+str(abs(j)//10**8)+'.'+str(abs(j)%10**8).zfill(8)
    return '('+show(n-1)+','+show(n+1)+')'

order=18
tail=eta**(order+1)/(1-eta)
def phi(m):
    u=eta*m/N
    return -2*N*lam*sum(binom(F(1,2),k)*B(k)*u**k for k in range(1,order+1))
def d(m):return phi(m+1)-phi(m-1)
def common(m):
    u=eta*m/N
    return -2*lam*eta*sum(binom(F(-1,2),k)*B(k+1)*u**k for k in range(order+1))
ed=4*N*lam*tail
ec=2*lam*eta*tail
for m in (2,0,-2):
    print("BC sum",m,"reduced",around(*centered(d(m),ed)),"mean",around(*centered(common(m),ec)))
T=d(2)-2*d(0)+d(-2)
M=common(2)-2*common(0)+common(-2)
r=F(1,43)
R=common(r)-common(-r)
bound(T,'-3.11815','-3.11814',4*ed)
bound(M,'-3.11815','-3.116',4*ec)
bound(R,'3.135','3.137',2*ec)
print("Third difference reduced",around(T,4*ed),"mean",around(M,4*ec))
print("Mean population phase split",around(R,2*ec))
# Inactive alternatives are also in the energy account.
for rho,s in ((F(2),F(1,100000)),(F(3,2),eta),(F(4),F(1,100000))):
    assert 4>s*(4+16*rho+24*rho*rho)
    assert 8>s*(8+4*rho+24*rho*rho)
    assert 1>s*(1+4*rho)
small=F(1,100000)
# arccos(-r)/2 < .81 since sin(1.62-pi/2)>r
t=F('1.62')-(pi+pie)/2
assert t-t**3/6>r
assert F('3.24')/(lam*B(1))<small
assert (1-small/N)**3*F('1.001')**2>1
unit=F('1.001')*lam*B(2)*small**2/(8*N)
assert (1+F(1,2))*unit<F('0.000002')
assert 2*F('1.415')*F('0.000002')<F('0.000006')
assert 1-F('0.026')**2/2>F('0.9996')
assert (1-r*r)*(1-F('0.007')**2/2)>F('0.999')
assert 1-r*r>F('0.999')
# Simultaneous radius for 12 settings, plus control errors and optional systematics.
radius=F('0.08')*F('1.415')+F('0.000006')+F('0.005')
assert 4*radius<F('0.48')
assert F('0.9996')-4*radius>F(1,2)
assert F('0.999')-2*radius>F(1,2)
exponent=F(2816)*F('0.08')**2/2
assert 24/sum(exponent**j/factorial(j) for j in range(36))<F('0.003')
print("Vector errors <2e-6. Twelve settings x 2816. Joint statistical error <0.003.")
# Unknown common calibration factor h in [0.999,1.001], fixed over runs.
lo=F('0.999')
hi=F('1.001')
assert hi*F('3.11815')<pi-pie and pi+pie-lo*F('3.11814')<F('0.027')
assert hi*F('3.24')/(lam*B(1))<small
angle=(pi+pie)/2000
assert 2*angle**2<F('0.000005')
# reference visibility at population zero, and both tilted populations
assert (1-angle**2/2)**4*(1-F('0.027')**2/2)>F('0.999')
assert r+angle<F('0.025')
assert F('0.024')-F('0.024')**3/6>r
assert (1-angle**2/2)*(1-F('0.000024')/r)>F('0.9989')
assert 1+F('0.000024')/r<F('1.0011')
d0=lam*eta**2*B(2)/3
u=eta*F('0.025')/3
assert F('1.0004')**2*(1-u)**3>1
assert F('0.9996')**2*(1+u)**3<1
assert lo*2*r*F('0.9989')*d0*F('0.9996')>F('3.12')
assert hi*2*r*F('1.0011')*d0*F('1.0004')<F('3.15')
assert (1-F('0.025')**2)*(1-F('0.022')**2/2)>F('0.999')
assert (pi-pie)/2>F('0.00008045')*(abs(d(0))+ed)
assert (pi+pie)/2<F('0.00008046')*(abs(d(0))-ed)
# WDW-style channels with vanishing derivatives at the joins.
assert (F('0.98'))**2<1-eta
assert 4*eta/2<F('0.056') and 24*eta/4<F('0.167')
assert F('0.056')/(2*F('0.98'))<F('0.03')
assert F('0.167')/(2*F('0.98'))+F('0.056')**2/(4*F('0.98')**3)<F('0.09')
assert F('0.09')/(2*F('0.98'))+F(3,4)*(F('0.03')/F('0.98'))**2<F('0.05')
D=F('1.05')*F(7,2)/(lo*N*lam*F('0.98'))
assert D<F('0.0000017')
# product 1/(1-D_i) <= 1/(1-sum D_i)
delta=D/(1-D)
assert 4*delta<F('0.000007')
assert hi*unit*F(3,2)<F('0.000002')
assert 2*F('1.415')*(F('0.000002')+4*delta+angle**2)<F('0.00004')
assert 4*(F('0.08')*F('1.415')+F('0.00004')+F('0.005'))<F('0.48')
print("Common 0.1% offset preserves decisive signs. Two-point middle jitter can erase one contrast at 80.45 to 80.46 ppm.")
print("Two second-order readouts through three windows, norm budget <0.000007.")
print("PASS")
