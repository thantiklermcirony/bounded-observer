"""Sharp probability limits with exact rational moment checks."""
from fractions import Fraction as F
from math import sqrt
from random import Random

def bounds(u,v,T):
    assert 0<v<1 and u*v>1 and T>v
    return (1-v*v)/(1-2*v*T+T*T), T*(u*v-1)/(u*T*T-2*T+v)

def poles(u,v,s):
    assert v>0 and s>v*v and u*v>1
    P=(s-v*v)/(u*v-1)
    S=v+u*P
    assert v*v-S*v+P<0 and S*v-P==s and S-v==u*P
    return S,P

def residual(u,v,T,p):
    assert 0<=p<min(bounds(u,v,T))
    c=1-p
    m=(v-p*T)/c
    r=(u-p/T)/c
    s=(1-p*T*T)/c
    S,P=poles(r,m,s)
    assert c*(S*m-P)+p*T*T==1 and c*(S-m)/P+p/T==u and c*m+p*T==v
    h=(u*v-1)*T*T-(u-v)*T+1-v*v
    assert c*c*(r*m-1)*(T*T-S*T+P)==h
    return S,P,m

def two(u,v,s):
    S,P=poles(u,v,s)
    hi=(float(S)+sqrt(float(S*S-4*P)))/2
    lo=float(P)/hi
    w=(float(v)-lo)/(hi-lo)
    return [(lo,1-w),(hi,w)]

def witness(u,v,T,p):
    S,P,m=residual(u,v,T,p)
    row=two((S-m)/P,m,S*m-P)
    return [(t,float(1-p)*w) for t,w in row]+([(float(T),float(p))] if p else [])

def check(rows,u,v,T):
    assert all(t>0 and p>0 for t,p in rows)
    for j,x in [(-1,u),(0,1),(1,v),(2,1)]:
        assert abs(sum(p*t**j for t,p in rows)-float(x))<2.e-8*(1+float(x))
    tail=sum(p for t,p in rows if t>=float(T))
    assert tail<=float(min(bounds(u,v,T)))+1.e-9
    return tail

def run():
    u,v=F(2),F(4,5)
    for T in (F(13,10), F(2)):
        b=min(bounds(u,v,T))
        print(f'T={float(T):.2f}   sharp supremum {b}   static share {b/(T*u)}')
        for factor in (F(95,100),F(9999,10000)):
            rows=witness(u,v,T,factor*b)
            print(f'  planted {float(factor*b):.8f}, total tail {check(rows,u,v,T):.8f}')
    print('Decaying tail beyond 1.3 while meeting the same three moments')
    for h in [F(10),F(100),F(1000),F(10000)]:
        p=(1-v*v-1/h)/(h*h)
        rows=witness(u,v,h,p)
        tail=check(rows,u,v,F(13,10))
        assert abs(tail-float(p))<1.e-13
        print(f'  high energy {int(h):5d}, tail {tail:.8e}')
    rng=Random(256)
    counts=[0,0]
    for _ in range(3000):
        v=F(rng.randrange(10,96),100)
        u=(1+F(rng.randrange(1,400),100))/v
        T=v+F(rng.randrange(1,900),100)
        b=bounds(u,v,T)
        counts[int(b[0]>b[1])]+=1
        p=F(rng.randrange(1,1000),1000)*min(b)
        S,P,m=residual(u,v,T,p)
        assert T>m
        check(witness(u,v,T,p),u,v,T)
    print('3000 exact residual quadratics. Active second/inverse bounds',*counts)

if __name__=='__main__':run()
