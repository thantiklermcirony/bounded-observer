"""Rational bounds in Joint and Decision. No field simulation."""
from fractions import Fraction as F
from math import factorial
def dec(x): return format(float(x), '.11g')
def exp_hi(x):
    return sum(x**k/factorial(k) for k in range(60))+x**60/factorial(60)/(1-x/61)
pi=F(22,7)
V,N,L=48**3,30_000_000,10**33
a,K,x=F('2.6'),F('.022'),F('.0009')
j1,j2=F('12.1'),3230
assert 1+F('.56')**2<(F('1.707')-F('.56'))**2
assert F('6.3')**2+F('3.15')**2<F('7.05')**2
assert F('1.707')*F('7.05')<j1
assert (1590**2+2*180**2+400**2)*F('1.707')**2<(j2-8*F('7.05')**2)**2
sob2=(F(1+26*sum(j*j for j in range(1,21)))/a**4+F(26*8**4,20))/V
assert sob2<F('.09')
b=F('.003')
c=j1*F('1.01')/(2*a**2)
d=a+(j1*b+j2*b**2/2)/a
rate=F('3.7')
assert c<=F('.904') and d<=F('2.62')
assert F('.904')**2+F('2.62')**2 < (rate-F('.00363')-F('.904'))**2
assert exp_hi(rate*3/2)<260 and exp_hi(rate*2)<1700
print('Upper bounds c d squared Sobolev coefficient',*(dec(t) for t in (c,d,sob2)))
assert 60*(exp_hi(F(3))-1)<1200 and 60*(exp_hi(F(4))-1)<3300
assert exp_hi(F(8,3))*F(3,4)<F('10.8')
u4=(1+4*F('1.03')*F('.106'))**2+2*(F('1.03')*F('10.8')*F('.153'))**2
assert u4<F('2.81')**2
assert N>5000**2 and K/5000+F('.12')*3300*K/(N*5000)<F('.00019')
assert F('.000013')+3300*K/N**2+F('.176')/N<F('.001')
cutM=9501*1260*K/N**2
cutQ=(18*1200*K+241*F('.0009')*60)/N**2
cutC=14*3360*K/N**2
assert cutM<F('1e-8') and cutQ<F('1e-12') and cutC<F('2e-12')
print('Cutoff errors M Q C',*(dec(t) for t in (cutM,cutQ,cutC)))
assert 216*pi*14<9505
count=7*(2*N+1)**3
omega=7_000_000
assert a**2+1+3*(pi*N/24)**2<omega**2
r3,r4=F('1e-15'),F('6e-15')
assert 260**2*count*omega<(L*r3)**2
assert 1700**2*count*omega<(L*r4)**2
assert 9505*r3/a<F('4e-12') and 18*r3==F('1.8e-14') and 14*r4/a<F('4e-14')
print('Real field coordinates',count)
delta=F('1e-5')
assert (2*V*L**2+F(count*omega,2)+6*pi/delta)<F('2.212e71')
print('Mean energy of centres',dec(2*V*L**2),'field fluctuation allowance',dec(F(count*omega,2)))
assert 4*F('.14')*F('1.09e-3')*F(4,3)*pi*F('1.01')**3*F('1.03')<F('.003')
assert 2*delta*F('.003')==F('6e-8')
assert F('.000096')+F('12e-8')/x<F('.0003')
assert F('.000096')+F('6e-8')/x<F('.0002')
assert x*F('.9997')>F('.0008')
lo=(F('.00468')-F('.00465')*F('1.0003')**2)*x*x
hi=(F('.00465')*F('.9997')**2-F('.00462'))*x*x
print('Design margins before charge errors',dec(lo),dec(hi))
assert min(lo,hi)>F('1.8e-11')
m=F('4e-12')/F('5e-8')
q=F('1.8e-14')/F('1.6e-11')
joint=3*m+q
assert joint==F('.001365')
assert F(27,10)**13>4/delta
near=36*pi*pi*F('2.1e-12')/delta
far=12*pi*F('4e-14')*26/delta
err=near+far+4*joint
print('State norm errors near far gate total',*(dec(t) for t in (near,far,4*joint,err)))
assert err<F('.00555')
p=(F('.00555')+joint)**2
assert p<F('.000048')
print('Register failure ceiling',dec(F('.00555')**2))
print('Joint failure ceiling',dec(p),'guaranteed success percent',dec(100*(1-p)))
print('Bounds only. No field simulation or laboratory data.')
