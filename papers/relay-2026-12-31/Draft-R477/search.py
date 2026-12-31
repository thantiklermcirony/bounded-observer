"""Design search only. Exact verification uses phases.py."""
from decimal import Decimal as D, localcontext, ROUND_HALF_EVEN


def small_atan(y):
    a=term=y
    for j in range(1,150):
        term*=-y*y
        b=a+term/(2*j+1)
        if a==b:
            return b
        a=b
    raise ValueError("atan")


def frequencies():
    pi=16*small_atan(D(1)/5)-4*small_atan(D(1)/239)
    vals=[]
    for a,b in ((8,6),(8,D(2)/3),(8,D(58)/3),(6,6),(10,6)):
        for s in (1,-1):
            x=(a+s*D(b).sqrt())/16
            y=((1-x)/(1+x)).sqrt()
            for _ in range(3):
                y=y/(1+(1+y*y).sqrt())
            vals.append(8*small_atan(y)/pi)
    return vals


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def near(a):
    return int(a.to_integral_value(rounding=ROUND_HALF_EVEN))


def closest(freq,scale):
    n=len(freq)+1
    basis=[[1]+[near(scale*x) for x in freq]]
    basis+=[[scale*int(i==j) for j in range(n)] for i in range(1,n)]
    ortho=[None]*n
    norm=[None]*n
    def gs(i):
        v=list(map(D,basis[i]))
        for j in range(i):
            q=dot(v,ortho[j])/norm[j]
            v=[a-q*b for a,b in zip(v,ortho[j])]
        ortho[i]=v
        norm[i]=dot(v,v)
        assert norm[i]>0
    gs(0)
    i=1
    while i<n:
        for j in range(i-1,-1,-1):
            a=near(dot(basis[i],ortho[j])/norm[j])
            if a:
                basis[i]=[x-a*y for x,y in zip(basis[i],basis[j])]
        gs(i)
        q=dot(basis[i],ortho[i-1])/norm[i-1]
        if norm[i]>=(D('0.9')-q*q)*norm[i-1]:
            i+=1
        else:
            basis[i],basis[i-1]=basis[i-1],basis[i]
            gs(i-1)
            i=max(1,i-1)
    v=[0]*7+[scale//2]*4
    for j in range(n-1,-1,-1):
        a=near(dot(v,ortho[j])/norm[j])
        v=[x-a*y for x,y in zip(v,basis[j])]
    return abs(v[0])


def design(powers):
    with localcontext() as c:
        c.prec=max(90,2*max(powers)+30)
        f=frequencies()
        for p in powers:
            yield p,closest(f,10**p)


if __name__=='__main__':
    for p,t in design([11,15,19,23,29]):
        print("grid exponent",p,"duration",t)
