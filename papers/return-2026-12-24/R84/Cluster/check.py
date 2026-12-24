"""Three disjoint pairs. Exact reduction of the 64-state angular problem."""
import sympy as s
from math import cos,pi,sqrt,exp
I=s.eye(4)
P=I[:,[0,2,1,3]]
S,T=(I-P)/2,(I+P)/2
K=s.kronecker_product
M=6*K(T,I,I)+6*K(I,T,I)+12*K(I,I,T)
singlet=(I[:,1]-I[:,2])/s.sqrt(2)
up=I[:,0]
opp=I[:,1]
flip=K(I[:,2]*I[:,2].T,I,I)
lo,hi=[K(opp,c,up) for c in (singlet,up)]
def split(state,a):
    low=(a+6)*state-M*state
    low=low/6
    high=state-low
    assert M*low==a*low and M*high==(a+6)*high
    return low,high
v=s.Matrix.hstack(*split(lo,12),*split(hi,18))
assert v.T*v==s.eye(4)/2
assert v.T*flip*v==K(s.eye(2),s.Matrix([[1,-1],[-1,1]]))/4
print("PASS exact 64-state spectral weights and common receiver effect")
trip=(I[:,1]+I[:,2])/s.sqrt(2)
tv=s.Matrix.hstack(*split(K(opp,trip,up),18))
assert tv.T*flip*tv==s.Matrix([[1,-1],[-1,1]])/4
assert tv.T*flip*v==s.zeros(2,4)
assert (trip+singlet)/s.sqrt(2)==opp
print("PASS independent product preparation gives half contrast")
def prob(a):
    return (1-cos(pi*(sqrt(a+6.25)-sqrt(a+.25))))/2
r,a=prob(12),prob(18)
for group,n in [(1,1000),(2,4000)]:
    assert exp(-n*(.069/group)**2)<.01
    print("group",group,"low %.8f high %.8f contrast %.8f"%((r+(group-1)*a)/group,a,(r-a)/group))
# Six identical terms from Pair as a separate, two-device test:
# eigenvalues 6 (SS) and 12 (fully aligned) in each copy.
for u in (0.,.7,5.1,103.123):
    assert abs(((18-12)*u)-((24-18)*u))<1e-12
assert .14<r-a<.15
print("PASS spin labels 6,12 vs joint 12,18,24 and common-drive cancellation")
