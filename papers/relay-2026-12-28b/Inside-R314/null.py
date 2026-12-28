"""R314. Direct mixed derivatives by rational two-variable differentiation.
The variables u and v obey u^2=v^2=0. No photon mode sum is used here.
"""
from fractions import Fraction as F
from random import Random
assert __debug__

class Jet:
    def __init__(self,x=0,u=0,v=0,t=0):
        self.x,self.u,self.v,self.t=map(F,(x,u,v,t))
    def __add__(self,b):
        if b==0: return self
        return Jet(self.x+b.x,self.u+b.u,self.v+b.v,self.t+b.t)
    __radd__=__add__
    def __mul__(self,b):
        return Jet(self.x*b.x,self.x*b.u+self.u*b.x,self.x*b.v+self.v*b.x,
                   self.x*b.t+self.u*b.v+self.v*b.u+self.t*b.x)
    def inverse(self):
        return Jet(1/self.x,-self.u/self.x**2,-self.v/self.x**2,
                   2*self.u*self.v/self.x**3-self.t/self.x**2)
    def __truediv__(self,b):
        return self*(b if isinstance(b,Jet) else Jet(b)).inverse()
    def __pow__(self,n):
        if n<0: return self.inverse()**(-n)
        z=Jet(1)
        for _ in range(n):
            z=z*self
        return z

def cell(xs,i,j,power,tilt):
    # S changes all lapse and length inputs equally. v squeezes axis j.
    N=[Jet(1,x) for x in xs]
    l=[[Jet(1,x,-x if a==j else 0) for a in range(3)] for x in xs]
    V=[x*y*z for x,y,z in l]
    weight=[v**power*t[i]**tilt for v,t in zip(V,l)]
    lapse=sum(n*g for n,g in zip(N,weight))/sum(weight)
    A=[sum(y)/len(xs) for y in zip(*l)]
    y=lapse*A[i]**2/(A[0]*A[1]*A[2])
    assert y.u==0
    return y.t

def experiment(profile,p,t_edge,t_face):
    # Average the actual two endpoints or four face vertices along a row.
    # The other two coordinates are uniform. Normalize the flat term energy to one.
    m=len(profile)
    var=sum(F((y-x)**2,4*m) for x,y in zip(profile,profile[1:]+profile[:1]))
    out=[]
    for j in range(3):
        val=F(0)
        for x,y in zip(profile,profile[1:]+profile[:1]):
            for i in range(3):
                edge=[x,y] if i==0 else [x,x]
                face=[x,x,x,x] if i==0 else [x,x,y,y]
                val+=cell(edge,i,j,p,t_edge)+cell(face,i,j,p,t_face)
                val-=x*x*(cell([1,1],i,j,p,t_edge)+cell([1]*4,i,j,p,t_face))
        out.append(val/m)
    assert out[1]==out[2]
    assert sum(out)-3*out[0]==2*(t_edge-t_face)*var
    return out

def replay():
    rng=Random(314)
    for _ in range(15):
        row=[rng.randint(-4,4) for _ in range(rng.randint(3,8))]
        p=rng.randint(-2,2)
        t=rng.randint(-3,3)
        same=experiment(row,p,t,t)
        assert same[0]==same[1]==same[2]
        experiment(row,p,t,t+1)
    print("15 shared and 15 unequal rules. All rational contrasts passed.")
    for a,b in [(0,0),(-2,-2),(-2,0),(0,2),(0,-2)]:
        out=experiment([1,-1,1,-1],-1,a,b)
        print("Edge and face tilts",a,b,"three S readings",*map(str,out),"shape",sum(out)-3*out[0])
    for _ in range(512):
        B,delta=map(F,[rng.randint(-50,50),rng.randint(-50,50)])
        z=(2*B+delta)/8
        A,D,X,Y=B-z,z-B,z,-z
        assert 3*(X-Y)-(A-D)==delta
        assert max(abs(A-B),abs(D+B),abs(X),abs(Y))==abs(z)
    print("512 signed minimax witnesses passed.")
if __name__=="__main__":
    replay()
