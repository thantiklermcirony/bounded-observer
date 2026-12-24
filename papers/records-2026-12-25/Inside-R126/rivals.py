"""High precision forward comparisons. No derivative assumption on reflected waves."""
import mpmath as m
m.mp.dps=65
P=2**40
v=m.sqrt(2)
e=m.mpf(2)**-20
J=m.mpf(20480)/1001
l=16*m.pi*v/(17*P*e*J)
def k(q):return 2*P*m.sqrt(2+q/P)
def k1(q):return 1/m.sqrt(2+q/P)
def packet(q,x):
    return 60*P*m.sqrt(2+q/P)*sum(m.binomial(m.mpf('.5'),j)*(x/(1+q/(2*P)))**j*
        64**j*m.beta(3*j+1,3*j+1) for j in range(2,16,2))
def phase(q,j,lvl,s):
    x=2*e*j/8
    y=l*lvl
    return packet(q,x+s*y)-packet(q,x)-packet(q,s*y)
for s in (-1,0,1):
    for j in range(-8,9):
        for n in range(-8,9):
            assert abs(phase(0,j,n,s)+2*m.pi*j*n*s/17)<m.mpf("5.34e-10")

def original(q):return 2*(packet(q,e+8*l)-packet(q,e)-packet(q,8*l))
delay=m.diff(original,0)
def forward(q,z):return k(q+2*P*z)-k(q)
def linear(q,z):return 2*P*z/v
def mimic(q,z):return 2*P*v*(m.sqrt(1+z)-1)
for z in (e,-e,8*l,e+8*l):
    assert abs(forward(0,z)-mimic(0,z))<m.mpf('1e-50')
    assert abs(m.diff(lambda q:mimic(q,z),0))<m.mpf('1e-50')
assert abs(m.diff(lambda x:mimic(0,x),0)-m.diff(lambda x:linear(0,x),0))<m.mpf('1e-40')
def d(z):
    a=lambda t:z*64*t**3*(1-t)**3
    return 30*m.quad(lambda t:k1(2*P*a(t))+k1(-2*P*a(t))-2*k1(0),[0,1])
assert abs(delay-(d(e+8*l)-d(e)-d(8*l)))<m.mpf('1e-53')
assert abs(delay/original(0)+m.mpf(3)/(4*P))<m.mpf('1e-22')
print('867 scheduled phases within the forward comparison bound.')
print('Extreme original action and delay',m.nstr(original(0),10),m.nstr(delay,10))
print('Offset-independent direct mimic delay',0)
print('Single-width squared ratio',m.nstr((m.mpf('.00177')/delay)**2,7))
print('PASS')
