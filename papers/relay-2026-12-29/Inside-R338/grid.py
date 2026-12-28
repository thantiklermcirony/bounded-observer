"""Two-wait test on periodic finite-range families."""
import numpy as np
from numpy.linalg import eigvalsh,norm
from itertools import product
I=np.eye(2)
X=np.array([[0.,1],[1,0]])
Y=np.array([[0.,-1j],[1j,0]])
Z=np.diag([1.,-1.])
k=np.kron
def h(x,y):
    return .4*k(X,I)+np.sin(x)*k(Z,X)+np.sin(y)*k(Z,Y)+(.3+np.cos(x)+.5*np.cos(y))*k(Z,Z)
def read(A):
    a=eigvalsh(A)
    t=.2
    assert np.ptp(a)*t<np.pi/2
    w=np.exp(-1j*t*a)
    u=abs(w.mean())
    return (np.arccos(u)/t)**2,abs((w*w).mean())+1-2*u**2
grid=2*np.pi*np.arange(5)/5
K=np.fft.fftfreq(5)*5
obs=np.zeros((5,5))
for i,j in product(range(5),repeat=2):
    obs[i,j],gap=read(h(grid[i],grid[j]))
    assert abs(gap)<1.e-12
coeff=np.fft.fft2(obs)/25
for x,y in np.random.default_rng(338).uniform(-np.pi,np.pi,(300,2)):
    q=np.exp(1j*x*K)@coeff@np.exp(1j*y*K)
    assert norm(h(x,y)@h(x,y)-q*np.eye(4))<1.e-11
print("Two degree-one axes. 25 calibrated angles. 300 off-grid squares recovered.")
# A degree-three term fools a degree-one range assumption on the five-point grid.
def other(x,y):
    return h(x,y)+.1*(np.sin(3*x)+np.sin(2*x))*k(I,Z)
assert max(norm(h(x,y)-other(x,y)) for x,y in product(grid,repeat=2))<1.e-12
x,y=.65,.2
q,d=read(other(x,y))
assert d>1.e-6
print('Impostor agrees at all 25 matrices. Off-grid gap %.9f.'%d)
fine=2*np.pi*np.arange(13)/13
observed=max(read(other(x,y))[1] for x,y in product(fine,grid))
assert observed>0
print('Testing the true range 3 by 1. Largest gap %.9f on 65 settings.'%observed)
