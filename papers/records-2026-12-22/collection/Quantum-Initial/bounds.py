"""Integer outward bounds for the six-mode model. See Model.md."""
from fractions import Fraction as F
S=10**40
def num(p,q=1): return p*S//q,-((-p*S)//q)
def add(*vv):return sum(a for a,b in vv),sum(b for a,b in vv)
def mul(x,y):
    a,b=x
    c,d=y
    p=(a*c,a*d,b*c,b*d)
    return min(p)//S,-((-max(p))//S)
def times(x,k,m=1):
    assert m>0
    a,b=x
    return min(k*a,k*b)//m,-((-max(k*a,k*b))//m)
def inv(x):
    a,b=x
    assert a>0
    return S*S//b,-((-S*S)//a)
def sub(x,y):return x[0]-y[1],x[1]-y[0]
def show(x,n=10):
    unit=10**(40-n)
    return str(x[0]//unit)+" "+str(-((-x[1])//unit))
def bracket(x,a,b):return x[0]>=a*S and x[1]<=b*S
def at(z):return [num(1)]*4+[z,num(1),num(0)]
def step(state,mode="proper",N=24,dt=F(1,100)):
    B,C=(2,8) if mode=="proper" else (1,6)
    assert all(bracket(x,-B,B) for x in state[:-1])
    data=[[x] for x in state[:-1]]+[[num(0)]]
    h,b,x,y,z,d,s=data
    for n in range(N):
        def conv(v,w):
            lo=hi=0
            for i in range(n+1):
                a,b=v[i]
                c,d=w[n-i]
                products=a*c,a*d,b*c,b*d
                lo+=min(products)
                hi+=max(products)
            return lo//S,-((-hi)//S)
        if mode=="proper":
            # H, b=1/a, X, Y, Z, dust density, conformal time
            bz=conv(b,z)
            deriv=(times(add(x[n],times(y[n],3),d[n]),-3,8),
                   times(conv(h,b),-1),
                   times(sub(bz,conv(h,x)),2),
                   times(add(times(conv(h,y),3),bz),-2),
                   sub(conv(b,[sub(y[i],x[i]) for i in range(n+1)]),times(conv(h,z),4)),
                   times(conv(h,d),-3),b[n])
        else:
            # h=aH, b=1/a, u, v, z, a, proper time
            assert mode=="conformal"
            deriv=(times(add(times(y[n],6),b[n]),-1,8),
                   times(conv(h,b),-1),
                   times(z[n],2),
                   times(add(times(conv(h,y),2),z[n]),-2),
                   sub(sub(y[n],x[n]),times(conv(h,z),2)),
                   conv(h,d),d[n])
        for lst,r in zip(data,deriv,strict=True):
            lst.append(times(r,dt.numerator,(n+1)*dt.denominator))
    ratio=B*C*dt
    assert 0<ratio<1
    rem=B*ratio**(N+1)/(1-ratio)
    e=num(rem.numerator,rem.denominator)[1]
    result=[add(*v,(-e,e)) for v in data]
    result[-1]=add(result[-1],state[-1])
    return result

def record(state):
    h,b,x,y,z,d,s=state
    a=inv(b)
    a2=mul(a,a)
    a4=mul(a2,a2)
    return mul(x,a2),mul(y,mul(a2,a4)),mul(z,a4)
def determinant(p):
    x,y,z=p
    return sub(mul(x,y),mul(z,z))
def longtest():
    r=[at(num(e,5)) for e in (4,-4)]
    for i in range(1,543):
        r=[step(v) for v in r]
        if i in (400,449,450,541,542):
            print(i,"s+ and s- times 10^10",show(r[0][-1]),show(r[1][-1]))
        if i==400:
            p,q=map(record,r)
            for v in (p,q): assert determinant(v)[0]<=S*9//25<=determinant(v)[1]
            D=determinant([add(u,v) for u,v in zip(p,q)])
            print("determinant times 10^10",show(D))
            assert D[0]>6*S
        if i in (449,541): assert r[int(i==449)][-1][1]<21*S//10
        if i in (450,542): assert r[int(i==450)][-1][0]>21*S//10
def shorttest():
    print("s=1/25 time and frequency times 10^12")
    for z in (num(4,5),num(-4,5),(-2*S//5,2*S//5)):
        R=step(at(z),"conformal",32,F(1,25))
        print(show(R[-1],12),show(R[1],12))
if __name__=="__main__":
    shorttest()
    longtest()
