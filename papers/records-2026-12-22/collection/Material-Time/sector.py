"""One homogeneous sector checks of the material reduction. Unit coordinate volume.
The pulse and switch are simplified. This is not the three-dimensional tail.
"""
from math import exp,sqrt
from scipy.integrate import solve_ivp
import numpy as np
H=.04
def switch(t):
    if abs(2*t-1)>=1:return 0.,0.
    h=1-(2*t-1)**2
    g=exp(1-1/h)
    return g,-4*(2*t-1)*g/h**2
def solve(fn,y0):
    out=solve_ivp(fn,(0,3),y0,rtol=3e-13,atol=2e-15,max_step=.01,method='DOP853',dense_output=True)
    assert out.success
    return out
def leading(s,y):
    l,u,p,d,v=y
    f,df=switch(s)
    return H*sqrt((1+exp(4*l))/2),p,-exp(6*l)*f*u,v,-.5*exp(6*l)*df*u*u
ref=solve(leading,[0,1,0,0,0])
d=ref.y[3,-1]
def full(s,y):
    l,P,t,b,u,p=y
    f,df=switch(t)
    k=exp(6*l)*f*u*u
    D=H**2*P**2/6-b*b-p*p-3*exp(4*l)-k
    assert D>0
    r=sqrt(2/D)
    return r*np.array([-H**2*P/6,-6*exp(4*l)-3*k,b,-.5*exp(6*l)*df*u*u,p,-exp(6*l)*f*u])
def launch(a=0):
    return np.array([0.,-6/H,0.,1.,a,0.])
def constraint(y):
    l,P,t,b,u,p=y
    return H**2*P*P/6-b*b-p*p-3*exp(4*l)-exp(6*l)*switch(t)[0]*u*u
print(f"Unit homogeneous quadrature coefficient at s=3  {d:.9f}")
print("a       (T-3)/a^2      error/a^2      max |Delta-2|")
for a in [.2,.1,.05,.025,.0125,.00625]:
    out=solve(full,launch(a))
    response=(out.y[2,-1]-3)/(a*a)
    drift=max(abs(constraint(y)-2) for y in out.y.T)
    e=abs(response-d)/(a*a)
    print(f"{a:<8g}{response: .9f}      {e:.6f}         {drift:.6f}")
    assert drift<1e-10 and e<5
assert abs(response-d)<2e-5
# Linear clock perturbation at zero signal. The reference kinetic lapse
# converts the Hamiltonian-response variation of P_S into initial speed.
direction=np.array([.1,.2,-.3,.4,0.,0.])
pred=direction[2]+3*(3*direction[0]+H*direction[1]/2+1.5*direction[3])
print("Linear response from the solved constraint",f"{pred:.8f}")
for eps in [.01,.005,.0025,.00125]:
    a,b=[solve(full,launch()+sign*eps*direction).y[2,-1] for sign in (1,-1)]
    val=(a-b)/(2*eps)
    print(f"{eps:<10g}{val:.9f}  error {abs(val-pred):.9f}")
assert abs(val-pred)<.00003
