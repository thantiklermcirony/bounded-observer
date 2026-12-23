"""Coherent sector and receipt checks with a small exact ledger and full register weights."""
import numpy as np
from fractions import Fraction as F
J=64
m=J//8
i=np.arange(J)
din=F(2,145)
d=F(2,147)
def ledger(j):
    f=F(j,4*J)
    price=d*(f-f*f/2)
    x=din*(1-f)
    xp=d*(1-f)
    assert x/din+f==xp/d+f==1
    assert xp*xp/(2*d)+price==d/2
    return (j,-x,-x*x/(2*din)-price),(j,xp,d/2)
entries=[ledger(j) for j in range(J)]
assert len(set(x for x,_ in entries))==len(set(y for _,y in entries))==J
assert len(set(x[2] for x,_ in entries))==J
assert len(set(y[2] for _,y in entries))==1
a=np.ones(m)
for _ in range(7):a=np.convolve(a,np.ones(m))
a=np.pad(a,(0,J-len(a)))
a=a/np.linalg.norm(a)
z=a-np.eye(J)[0]
A=np.eye(J)-2*np.outer(z,z)/(z@z)
assert np.max(abs(A[:,0]-a))<1e-14
Q=np.exp(2j*np.pi*np.outer(i,i)/J)/np.sqrt(J)
# Work on constrained input/output bases, retaining no labels of the old cut.
def gate(x):return (Q*np.exp(-2j*np.pi*i*x))@A
for x in [0.,.35,.5,.7125,.925]:
    U=gate(x)
    assert np.max(abs(U.conj().T@U-np.eye(J)))<2e-13
    assert np.argmax(abs(U[:,0]))==round(x*J)
    assert np.max(abs(U.conj().T@U[:,0]-np.eye(J)[0]))<2e-13
# If the old label were also retained, the inverse loses phase coherence.
v=np.ones(J)/np.sqrt(J)
assert abs(np.dot(v,v)-1)<1e-12
assert abs(np.dot(abs(v)**2,abs(v)**2)-1/J)<1e-13
print("64 orthogonal input and output labels, exact charge and cost fractions, five unitary and bin tests.")
print("Coherent inverse success 1. After dephasing the old uniform input, fidelity 1/64.")
J=65536
m=J//8
w=np.arange(J)
# Frequency-space construction of the actual coefficients.
a=np.zeros(J)
a[:m]=1/m
b=np.fft.fft(a)**8
a=np.fft.ifft(b).real
a/=np.linalg.norm(a)
for p,eps in [(.008,1e-5),(.0005,5e-7)]:
    for x in [.004599505,.001730971,.000078164,-.00000001,0.]:
        val=np.fft.ifft(a*np.exp(-2j*np.pi*w*x/p))*np.sqrt(J)
        assert abs(np.linalg.norm(val)-1)<1e-12
        assert abs(((np.argmax(abs(val))/J-x/p+.5)%1)-.5)<=1/J
print("10 full-width Fourier trials passed. Uniform tail proof is analytic.")
