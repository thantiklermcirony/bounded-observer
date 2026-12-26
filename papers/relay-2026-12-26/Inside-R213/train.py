"""Compare exact transfer powering, matrix eigenvalues, and a full oscillator solve."""
from pulse import lab,transfer,profile
from math import pi,cos,sin
import numpy as np
from scipy.integrate import solve_ivp
s,area,T,M,k,h=lab(1.5,1,1,1,1,2,.25)
a,b=transfer(k,T,M)
def cell(offset):
    gap=((np.angle(a)-offset)%(2*pi))/k
    phase=np.exp(-1j*k*gap)
    return gap,np.array([[phase*a,phase*b.conjugate()],[phase.conjugate()*b,phase.conjugate()*a.conjugate()]])
gap,W=cell(0.)
other,U=cell(pi/2)
r=abs(a)+abs(b)
assert np.allclose(sorted(abs(np.linalg.eigvals(W))),[1/r,r])
assert np.max(abs(U@U+np.eye(2)))<1.e-11
print('rapid gain gap %.7f  cancelled two-cell gap %.7f  growing multiplier %.7f'%(gap,other,r))
for n in [1,2,4,8,16]:
    V=np.linalg.matrix_power(W,n)
    a1,b1=V[:,0]
    assert abs(abs(b1)-(r**n-r**-n)/2)<1.e-8
    print('cells %2d   travelling-input energy ratio %.7f  growing quadrature %.7f'%(n,abs(a1)**2+abs(b1)**2,r**(2*n)))
for n,g,W0 in [(4,gap,W),(2,other,U)]:
    def ode(t,Y):
        t=t%(T+g)
        v=M/T*profile('sine',t/T) if t<=T else 0.
        return [Y[1],-(k*k+v)*Y[0]]
    sol=solve_ivp(ode,(0,n*(T+g)),[1+0j,-1j*k],max_step=T/16,method='DOP853',rtol=2e-11,atol=1e-13)
    assert sol.success
    f,p=sol.y[:,-1]
    assert np.max(abs(np.array([(f+1j*p/k)/2,(f-1j*p/k)/2])-np.linalg.matrix_power(W0,n)[:,0]))<2.e-8
print('Direct integration confirmed both repeated growth and cancellation.')
