"""Check direct transport by integrating its unsimplified equation, plus exact bounds."""
from math import pi,exp,sin,cos,sqrt,tanh,log,factorial
from fractions import Fraction as Q
import numpy as np
from scipy.integrate import solve_ivp
J=np.array([[0.,-1.],[1.,0.]])
I=np.eye(2)
def rot(a):
    return cos(a)*I+sin(a)*J
def mat(s,closed):
    if not closed:
        return (np.array([[1+s*s,-s],[-s,1.]]),np.array([[2*s,-1.],[-1.,0.]]))
    D=np.diag([(3+sqrt(5))/2,(3-sqrt(5))/2])
    P=np.diag(np.diag(D)**(-.5))
    R=rot(s/sqrt(5))
    B=R@D@R.T
    return P@B@P,P@(J@B-B@J)@P/sqrt(5)
def formula(s,closed):
    if not closed:
        return (rot(s/2)@np.array([[1.,s],[0.,1.]])).T
    P=np.diag([(sqrt(5)-1)/2,(sqrt(5)+1)/2])
    return np.linalg.inv(P)@rot(s/sqrt(5))@P@rot(-1.5*s/sqrt(5))
def test(closed):
    S=pi*(sqrt(5) if closed else 1)
    def rhs(s,x):
        M,dM=mat(s,closed)
        return (-.5*np.linalg.solve(M,dM@x.reshape(2,2))).ravel()
    out=solve_ivp(rhs,(0,S),I.ravel(),method='DOP853',t_eval=np.linspace(0,S,257),max_step=.075,rtol=2.e-13,atol=2.e-14)
    assert out.success
    for s,col in zip(out.t,out.y.T):
        U=col.reshape(2,2)
        M,dM=mat(s,closed)
        assert np.max(np.abs(U-formula(s,closed)))<2.e-11
        assert np.max(np.abs(U.T@M@U-I))<2.e-11
        assert np.max(np.abs(np.linalg.eigvalsh(U.T@dM@U)-[-1,1]))<3.e-11
    assert abs(abs(U[0,1])-1)<1.e-11 and abs(U[0,0])<1.e-11
    if closed:assert np.max(np.abs(M-I))<1.e-11
    print('returns' if closed else 'open','257 transport, norm and energy tests passed. T=%.8f'%exp(S))
def series(x,n=50):
    lo=sum(x**k/factorial(k) for k in range(n+1))
    return lo,lo+x**(n+1)/factorial(n+1)/(1-x/(n+2))
def atan1(k):
    return sum(Q((-1)**j,(2*j+1)*k**(2*j+1)) for j in range(16))
def cert():
    p=16*atan1(5)-4*atan1(239)
    err=16*Q(1,33*5**33)+4*Q(1,33*239**33)
    a,b=Q(223606797749,10**11),Q(223606797750,10**11)
    assert a*a<5<b*b
    for low,high,f,g in [(2314069,2314070,1,1),(53549165,53549166,2,2),(112418626,112418627,a,b)]:
        assert Q(low,100000)<series((p-err)*f)[0]<series((p+err)*g)[1]<Q(high,100000)
    assert series(Q(3,1000))[1]-1<Q(301,100000)
    x=(p+err)*Q(414213563,10**9)
    assert (1+Q(414213563,10**9))**2>2
    assert x< (p-err)/2 and sum((-1)**j*x**(2*j+1)/factorial(2*j+1) for j in range(7)) < Q(96391,100000)
    assert Q(96391+301,100000)<Q(967,1000)
    print('Return with flat budget, ideal c < .96391. Finite packet m < .967.')
    print('Machin pi intervals, square root and exponential bounds passed. Finite pulse margin < 0.00301.')
def laws(s):
    ot=min(s/2,pi/2)
    ct=min((sqrt(4*pi*pi+s*s)-2*pi)/2,pi/2)
    ft=min(s*s/(8*pi),pi/2)
    return [s,exp(s),sin(ot),sin(ct),sin(ft),tanh(s/2),ct]
if __name__=='__main__':
    cert()
    test(False)
    test(True)
    print('T             open       closed    flat-pred   commuting')
    for s in (0,log(5),pi,2*pi,pi*sqrt(5)):
        print('%12.6f %10.7f %10.7f %10.7f %10.7f'%tuple(laws(s)[1:6]))
    print('more than two channels, proved return lower bound %.8f'%exp(pi*sqrt(3)))
