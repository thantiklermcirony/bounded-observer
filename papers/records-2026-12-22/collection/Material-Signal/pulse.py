"""Outward estimates for the coasting solution, material gate and first variation."""
from fractions import Fraction as Q
from math import factorial,isqrt
root=Q(isqrt(2*10**44),10**22)
rt=(root,root+Q(1,10**22))
assert rt[0]**2<2<rt[1]**2
def times(x,y):return x[0]*y[0],x[1]*y[1]
def plus(x,y):return x[0]+y[0],x[1]+y[1]
def mul(x,y):return x[0]*y,x[1]*y
def inv(x):return 1/x[1],1/x[0]
def pos_series(x,k):
    # sinh or cosh at x>0, sum through degree 32/33
    l,u=x
    assert 0<l<=u<3 and k in (0,1)
    def total(v):return sum(v**j/factorial(j) for j in range(k,34,2))
    i=34+k
    return total(l),total(u)+2*u**i/factorial(i)
def pair(t):
    x=mul(rt,Q(t)/5)
    c,s=pos_series(x,0),pos_series(x,1)
    y=plus(c,times(rt,s))
    z=plus(s,times(rt,c))
    return y,times(y,inv(plus(z,(1,1))))
def clock(u):
    x=mul(rt,Q(u)/5)
    return times((rt[0]-1,rt[1]-1),plus(pos_series(x,0),pos_series(x,1)))
def certify():
    # sign +1 iff T0(eta)>level
    for t,val,sign in [(Q(15,4),210,-1),(Q(31,8),213,1),(Q(33,8),220,-1),
                       (Q(17,4),223,1),(5,240,1),(6,258,-1),(8,281,1)]:
        y,d=pair(t)
        u=clock(Q(val,100))
        if sign>0:assert d[0]>u[1]
        else:assert d[1]<u[0]
        print('T at',str(t),'>' if sign>0 else '<',str(Q(val,100)))
    assert clock(Q(311,100))[1]<1<clock(Q(312,100))[0]
    # At late times a needed bootstrap joining surface has T>3 by convergence
    lower=pair(Q(15,4))[0][0]
    upper=pair(Q(17,4))[0][1]
    assert lower>Q(34,10) and upper<4 and pair(6)[0][1]<Q(13,5)**2
    H2=Q(1,25)
    W=H2/2*(1-Q(5,17)**2)
    assert W>Q(18,1000)
    b=Q(1,500)
    assert W-2*b*4>Q(2,1000)
    print('a^2 in (3.4,4) throughout switch, W above 0.018, W-2ba^2 above 0.002')
    incoming=(Q(1,4)-Q(1,16))/(4*Q(33,8))
    assert incoming==Q(1,88)
    piL,piU=Q(3),Q(22,7)
    volume=4*piL/3*Q(1,8)**3
    J=volume*Q(1,4)*3*b*incoming
    after=Q(18,1000)*J/(8*piU*Q(13,5))
    final=Q(9,5)*J*Q(88,100)/16**3
    charge=Q(9,5)*J
    assert (Q(9,5))**2<lower
    assert after>Q(36,10**12) and final>Q(50,10**12)
    for name,val in [('integrated drive',J),('late local reading',after),('frozen reading',final),('stored charge',charge)]:
        print(name,'first variation strictly above',val,'about %.8e'%val)
if __name__=='__main__':certify()
