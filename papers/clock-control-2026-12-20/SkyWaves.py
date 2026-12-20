"""Rational dust pair and inverse conditioning for the expansion a=t^2."""
from fractions import Fraction as Q
from itertools import combinations, product

models=[(Q(0), Q(1,100)), (Q(28,775), Q(1,200))]
def trial(t,C,d):
    B=1+d-C
    assert 4*C+32*d<B and C>=0 and d>0 and Q(1,2)<=t<=1
    H,R,rd,rho=2/t,36/t**2,-72/t**3,24*d/t**6
    f=-36*C*t**2+24*B/t**3-12*d/t**6
    fd=-72*C*t-72*B/t**4+72*d/t**7
    F=C*t**4+B/t-d/t**4
    Fd=4*C*t**3-B/t**2+4*d/t**5
    Fdd=12*C*t**2+2*B/t**3-20*d/t**6
    assert F>0 and Fd/rd>0 and F-R*Fd/rd>0
    assert fd==F*rd
    assert 3*F*H**2==rho+(F*R-f)/2-3*H*Fd
    assert Fdd-H*Fd-4*F/t**2==-rho
    return F

def dot(x,y):return sum(a*b for a,b in zip(x,y))
def cross(x,y):
    return [x[i-2]*y[i-1]-x[i-1]*y[i-2] for i in range(3)]
def weights(ts):
    C,B,D=zip(*[(t**4,1/t,-1/t**4) for t in ts])
    w=cross(C,B)
    scale=dot(w,D)
    result=[24*r/scale for r in w]
    assert [dot(result,v) for v in (C,B,D)]==[0,0,24]
    return result
grid=[Q(i,100) for i in range(50,101)]
data=[[trial(t,*model) for t in grid] for model in models]
for col in data:assert col[0]==Q(93,50) and col[-1]==1
assert all(data[0][i]!=data[1][i] for i in range(1,50))
print('Both models agree at endpoints. F at t=3/4:',*(c[25] for c in data))
count=0
for idx in combinations(range(0,51,2),3):
    w=weights([grid[i] for i in idx])
    for col,(_,d) in zip(data,models):
        assert dot(w,[col[i] for i in idx])==24*d
    count+=1
print(count,'three-epoch designs recovered the density of both dust histories.')
def norm(t):
    w=weights([grid[0],t,grid[-1]])
    bound=sum(map(abs,w))
    assert max(dot(w,v) for v in product((-1,1),repeat=3))==bound
    return bound
best,t=min((norm(t),t) for t in grid[1:-1])
print('Least absolute-error amplification on the 49 interior settings:',t, float(best).__format__('.8f'))
print('At 3/4:', norm(Q(3,4)), '  At 99/100:',format(float(norm(Q(99,100))),'.8f'))
print('Chosen time units, independently bounded F readings, fixed expansion. No event fit.')
