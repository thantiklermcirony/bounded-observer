"""Rational enclosures of the estimates in Inside, Guards and Window."""
from fractions import Fraction as F
pi=F(22,7)
def below(label,x,u):
    assert x<F(u),(label,float(x),u)
    print(label,'<',u)
    return F(u)

# Radical and gap comparisons by squaring positive numbers.
lo,hi=F(1732,1000),F(1733,1000)
assert lo*lo<3<hi*hi
assert 6<F(5,2)**2
assert 1/(1-hi/3)<F('1.54')**2<3
r=F('1.12')
assert all(z>r*r for z in (6/(3+hi),(3+lo)/3,3/(3-lo)))
assert F('6.01')/r<F('5.5') and F('5.99')*r>F('6.5')
assert 6*(3+hi)<F('5.5')**2
assert F(2,9)+2<F(5,2)
print('All tone separations and port norm comparisons passed.')
d=512
e=F(1,10**9)
T=54*pi*(d-1)/e
eta=5*e
delta=below('Long amplitude error',2*e*T*eta,'0.00087')
assert F(1,d)<F('.0442')**2
below('Long false rejection, mean',4*((F('.0442')+delta)**2+eta**2)+12*eta**2,'0.0082')
below('Long false rejection, middle half',4*(F(2,d)+delta)**2+16*eta**2,'0.0001')
dp=below('Long mark probability difference',4*delta+2*eta**2,'0.004')
below('Long false acceptance, alias',(F(1,4)+dp)**4,'0.0042')
below('Long far from tones',(F(20,9)*100*e)**2,'0.00000000000005')
e=F(1,10000)
g=F('1.54')
assert g*F(20,9)<F('3.5') and F(20,9)<F('2.23')
assert F(6,36)<F('.41')**2 and g/9<F('.41')
q=F('3.5')*e
q0=F('2.23')*e
ds=below('Short amplitude error at aliases',54*pi*F('.41')*q,'0.0244')
dz=below('Short amplitude error at equality',54*pi*q0/6,'0.00631')
diff=below('Short mark probability difference',4*ds+2*q**2,'0.098')
below('Short false acceptance, alias',((1+diff)/2)**8,'0.0083')
below('Short far from tones',(g*F(10,9)*100*e)**2,'0.0003')
def miss(blank):
    return 4*((blank+dz)**2+q0**2)+12*q**2
below('Short false rejection in window',miss(F('.04')),'0.0086')
assert pi/130<F('.0242')
below('Short false rejection with accepted clock',miss(F('.0242')),'0.0038')
print('Four independent groups. Accepted clock fraction 1/64 for the short conditional test.')
