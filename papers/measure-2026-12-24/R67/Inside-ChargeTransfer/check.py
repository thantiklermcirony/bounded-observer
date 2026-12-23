"""Finite graph. Charge moves during acquisition. Arm, energy and completion bounds."""
from flint import arb as A, ctx
from itertools import product
from math import sqrt
import numpy as np
ctx.prec=192
n=8192
h=A(1)/8
def J(k,t):
    f={-1:A.tanh,1:A.tan,0:lambda x:x}[k]
    return 2*(f(h*(t+A(3)/4))-f(h*t)) - (f(2*h)-f(h/2))
def both(t):return J(-1,t)+J(1,t)
lo,hi=A(1)/2,A(5)/4
assert both(lo)<0<both(hi)
for _ in range(84):
    t=(lo+hi)/2
    if both(t)>0:hi=t
    else:
        assert both(t)<0
        lo=t
root=lo.union(hi)
assert both(lo)<0<both(hi) and J(1,root)>0
gain=A.pi()/(3*n*J(1,root))
assert 0<gain<A(1)/5
print("Exact t and a enclosed at",root.str(18),gain.str(18))
a=A("0.194196295451")
t=A("1.013532743907")
assert a<A(1)/5 and t>A(1)/2 and t+A(3)/4<2
eta=max(abs(2*a*n*J(i,t)-2*i*A.pi()/3) for i in (-1,0,1))
print('Rounded gain',a.str(13),'switch',t.str(13),'maximum phase error',eta.str(8))
assert eta<A("1e-8")
drift=A(13)/4*(1-(A(23)/25).sqrt())
print('Midpoint coordinate correction at most',drift.str(9))
assert drift+A(1)/10<A(1)/4
e=A(6)/8
b=15*A.pi()
b1=b+e
b2=b1**2+e
b3=b1**3+3*e*b1+e
for power in (32,34,36,38,40):
    P=A(2)**power
    k=P*h
    delta=(3*b2+8*h*h+(b3+8*h*h*b1)/k)/k
    before=A(n).sqrt()*delta*9/2
    after=A(n).sqrt()*delta*9
    bound=(2*before+after+eta)**2
    print('P=2^%d, one-site residual'%power,delta.str(9),'whole decision loss ceiling',bound.str(9))
    if power==36: assert bound<A('0.000002')
# Charge exchange is a rotation in the charge-two subspace.
v=np.zeros(9)
v[4]=1
w=np.zeros(9)
w[2]=w[6]=1/sqrt(2)
S=np.eye(9)-np.outer(v,v)-np.outer(w,w)+np.outer(w,v)-np.outer(v,w)
q=np.array([i+j for i,j in product(range(3),repeat=2)])
assert np.max(abs(S@S.T-np.eye(9)))<1.e-14
assert np.max(abs(S*q[None,:]-q[:,None]*S))<1.e-14
assert np.linalg.norm(S@v-w)<1.e-14
for s in (.2,1.3,2.7):
    D=np.diag(np.exp(1j*s*q))
    assert np.max(abs(D@S-S@D))<1.e-14
    A1=np.diag(np.exp(1j*s*np.repeat(np.arange(3),3)))
    assert np.max(abs(A1@S-S@A1))>.01
print('One pair, nine charge states. Total charge conserved. Unequal angle shifts expose the exchange.')
print('Analytical bounds and matrix checks. This is not a full array simulation.')
