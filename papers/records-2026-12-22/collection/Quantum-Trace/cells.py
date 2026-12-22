"""Finite bounds for the distributed memory variant."""
from fractions import Fraction as F
def dec(x): return format(float(x),'.11g')
pi=F(22,7)
s,M,d=F('1e-40'),10**80,F('1e-18')
sigma=11*s
assert s*s+F(20**2,4)/(M*M*s*s)<sigma*sigma
B=28*10**12
assert 729*(10**12)**2+2*(2*10**8)**2 < B*B
assert F(27,10)**45>20/d
N=30_000_000
assert F('.0009')+2*pi/24*F('26.4')/N<F('.001')
assert 9505*(F('2.15')*F('.153e-3')+F('26.4')/N**2)<4
time=(6*pi+180)*B*sigma/d
field=27*10**15*(F('1e-22')+F('.001')*d)+2*10**11*(F('4e-19')+4*d)
print('Integrated timing and field norm bounds',dec(time),dec(field))
assert time+field<F('.00004')
q=27*pi/(2*10**15*F('1.6e-11'))
m=pi/(2*10**11*F('5e-8'))
loss=(q+2*m+F('.00004'))**2
assert loss<F('.000012')
print('Charge and individual probe bad-event amplitudes',dec(q),dec(m))
print('Joint failure ceiling',dec(loss))
print('Timer mean kinetic energy sum',dec(729*(F(M,2)+1/(8*M*s*s))))
print('Interaction norm cap',dec(2*(729*10**12+2*2*10**8)/d))
print('Field background energy',dec(2*48**3*10**80))
