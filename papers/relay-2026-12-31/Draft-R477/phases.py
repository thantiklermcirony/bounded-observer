"""Integer certificate independent of the choice of trial durations."""
from fractions import Fraction as F
from math import isqrt
from itertools import product

pairs=((8,6,1),(8,2,3),(8,58,3),(6,6,1),(10,6,1))
U=1<<512


def cosine_inputs():
    for a,b,d in pairs:
        z=isqrt(b*U*U//d)
        assert z*z*d<b*U*U<(z+1)**2*d
        for y,w in [(z,z+1),(-z-1,-z)]:
            yield (a*U+y)//16,-((-a*U-w)//16)


def double(a,b,x):
    p=[i*j for i in a for j in b]
    return 2*(min(p)//U)-x[1], -2*((-max(p))//U)-x[0]


def trace(x,t):
    one=(U,U)
    a,b=one,x
    for i in bin(t)[2:]:
        mix=double(a,b,x)
        if i=='0':
            a,b=double(a,a,one),mix
        else:
            a,b=mix,double(b,b,one)
    assert a[0]<=a[1] and a[1]-a[0]<U>>128
    return a


def certificate(t):
    z=[trace(x,t) for x in cosine_inputs()]
    a=min(l for l,h in z[:2])
    b=min(l for l,h in z[2:6])
    c=min(-h for l,h in z[6:])
    # For ready signs ++, the two flip parities have equal weight.
    state=[max(F(0),F(a+w,2*U))**2 for w in (b,c)]
    uniform=min(a,b,c)
    return state,F(uniform,U)


def arithmetic():
    Q=[]
    for a,b,d in pairs:
        q=(a*a+F(b,d)-256)**2-4*a*a*F(b,d)
        Q.append(q)
        assert F(a*a-F(b,d),64).denominator>1
    assert Q==[33060,F(327940,9),F(223780,9),44932,20100]
    count=0
    for w in product([0,1],repeat=7):
        if not any(w):
            continue
        r=F(1)
        for k,e in zip(Q+[6,29],w):
            r*=k**e
        assert isqrt(r.numerator)**2!=r.numerator or isqrt(r.denominator)**2!=r.denominator
        count+=1
    print(count,'nonempty products checked')


if __name__=='__main__':
    arithmetic()
    print('ticks, positive and negative joint lower bounds, minimum signed cosine / 10^10')
    for t in [1888949559,8616312912518,21704728982929515,31566626058788559020,1970146800683321856552414]:
        s,c=certificate(t)
        print(t,*(int(x*10**10) for x in [*s,c]))
