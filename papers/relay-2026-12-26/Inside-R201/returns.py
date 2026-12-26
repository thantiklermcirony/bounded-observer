"""Scalar continuation, matrix tests and counterexamples. Model units."""
import cmath as cm
import math
import numpy as np

print("b      return energy Re       Im        p Re    tick modulus (time 1)")
for b in (-.99,-.6,-.25,0,.25,.5,.99,1.):
    if b==1:
        z=math.log(1.5*math.pi)/2+0.75j*math.pi
        w=cm.exp(2*z)
        E,p=(1+w)/2-z,(1-w)/2-z
        assert abs(E.imag+1.5*math.pi)<1e-13
    else:
        z=1j*math.pi
        f=cm.exp(b*z)
        E,p=f*cm.cosh(z),-f*cm.sinh(z)
        assert abs(E+cm.exp(1j*math.pi*b))<1e-13
    assert abs(p.imag)<1e-13
    assert (abs(cm.exp(-1j*E))-1)**2 > 1e-8 if b else abs(cm.exp(-1j*E))==1
    print(f"{b:5.2f}    {E.real:11.7f}  {E.imag:11.7f}  {p.real:9.5f}    {abs(cm.exp(-1j*E)):.8f}")

x=np.array([[0,1],[1,0]],dtype=complex)
y=np.array([[0,-1j],[1j,0]])
z=np.diag([1.,-1.])
A=np.array([np.kron(x,s) for s in (x,y,z)])
B=np.kron(z,np.eye(2))
rng=np.random.default_rng(201)
for p in rng.normal(size=(200,3)):
    H=B+np.einsum("j,jkl->kl",p,A)
    E=math.sqrt(1+p@p)
    assert np.max(np.abs(H@H-E*E*np.eye(4)))<1e-13
    assert np.max(np.abs(np.linalg.eigvalsh(H)-E*np.array([-1,-1,1,1])))<1e-13
    a,b,c=p
    K=np.array([[1,a-1j*b,c],[a+1j*b,-1,0],[c,0,-1]])
    assert np.max(np.abs(np.linalg.eigvalsh(K)-[-E,-1,E]))<1e-13
print("200 momenta checked for the four-component and three-component pencils")

# Local translations approximate a nonquadratic branch by tangents.
b=.5
T=np.linspace(-2,2,1201)
E=np.exp(b*T)*np.cosh(T)
p=-np.exp(b*T)*np.sinh(T)
print("tangent count   largest energy deficit on 1201 targets")
prev=math.inf
for n in (5,9,17,33,65,129,257):
    t=np.linspace(-2,2,n)
    v=-(np.tanh(t)+b)/(1+b*np.tanh(t))
    assert (abs(v)<1).all()
    d=np.exp(b*t)*(np.cosh(t)+v*np.sinh(t))
    error=E-(d[:,None]+v[:,None]*p).max(axis=0)
    assert -1e-12<error.min() and 0<error.max()<prev
    prev=error.max()
    print(f"{n:8d}                {prev:.8f}")
