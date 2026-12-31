"""The finite template. Scalar entry is real and each of the last three entries is imaginary."""
from itertools import product
from math import isqrt, factorial
from fractions import Fraction as F
import numpy as np
S=10**8
L=10**9
N=128
table={
(0,0,0):(-72271962,0,0,0),
(0,0,1):(11119178,0,0,-22904331),
(0,0,2):(520986,0,0,-3595526),
(0,1,1):(5253710,0,-3807212,-3807212),
(0,1,2):(674365,0,-972588,-417787),
(0,2,2):(-154485,0,-71496,-71496),
(1,1,1):(2620124,-689479,-689479,-689479),
(1,1,2):(387231,-201966,-201966,393962),
(1,2,2):(-123854,-79815,203746,203746),
(2,2,2):(-213558,95512,95512,95512)}
def template():
    for n in product(range(-2,3),repeat=3):
        v=tuple(sorted(map(abs,n)))
        a,*b=table[v]
        yield n,(a,*(b[v.index(abs(k))]*(1 if k>=0 else -1) for k in n))

def roots():
    # Machin series and a Taylor polynomial for cosine. Every tabulated
    # entry is within 1/L of the corresponding root component.
    def atan(r):
        return sum((-1)**j*F(1,(2*j+1)*r**(2*j+1)) for j in range(18))
    pi=16*atan(5)-4*atan(239)
    assert 20*F(1,37*5**37)<F(1,10**24)
    pi=F(round(pi*10**19),10**19)
    assert F(2**28,factorial(28))<F(1,10**18)
    C=[]
    for k in range(33):
        x=pi*k/64
        val=sum((-1)**j*x**(2*j)/factorial(2*j) for j in range(14))
        C.append(round(L*val))
    c=np.array([C[k] if k<=32 else -C[64-k] for k in list(range(65))+list(range(63,0,-1))],dtype=np.int64)
    return c,np.roll(c,32)

def grid(c,s,count):
    # Rounded unnormalized target, scale S. Integers certify all square roots.
    i=np.ogrid[:count,:count,:count]
    a=[sum((c[j]+5)//10 for j in i)-2*S]+[(s[j]+5)//10 for j in i]
    b=sum(k*k for k in a)
    d=np.sqrt(b).astype(np.int64)
    assert np.all(d*d<=b) and np.all(b<(d+1)**2) and d.min()>=S-5
    return a,d

def envelope():
    E=D=F(0)
    d2=[F(0)]*3
    for n,v in template():
        q=sum(k*k for k in n)
        norm=isqrt(sum(k*k for k in v))
        E+=q*F(isqrt(q*S*S),S)*max(F(0),F(norm,S)-F(1,10000))**2
        D+=q*F(isqrt(q*S*S)+1,S)*F(norm+1,S)
        for i in range(3):
            d2[i]+=n[i]**2*F(norm+1,S)
    assert E>F(741,1000) and D<17 and max(d2)<3
    print("block E lower %.8f   cubic l1 %.8f   max second %.8f"%(float(E),float(D),float(max(d2))))

def transform_tail():
    # Aggregate exactly by squared radius through a cube. For exp(x), use
    # a positive partial sum. Round upper bounds up before accumulation.
    h=48
    freq=np.arange(-h,h+1,dtype=np.int64)**2
    count=np.bincount((freq[:,None,None]+freq[None,:,None]+freq[None,None,:]).ravel())
    for n,v in template():
        count[sum(k*k for k in n)]-=1
    assert count.sum()==(2*h+1)**3-125 and count.min()>=0
    top=0
    for q,num in enumerate(count):
        if not num:continue
        r=F(isqrt(q*10**6),1000)
        x=r*F(7,50)
        a=F(1)
        for j in range(24,0,-1):
            a=1+a*(2*x)/j
        w=(1+x)**2/(r**3*a)
        top+=int(num)*(-(-w*10**14//1))
    # Sup-norm shells j>=49. exp(.28)>1.32. successive ratio <=(50/49)^2/1.32
    tail=F(26,49)*(1+49*F(7,50))**2/F(132,100)**49/(1-F(50,49)**2/F(132,100))
    W=F(top,10**14)+tail
    assert W<F(114,10)
    print("tail dual squared below %.8f (infinite remainder %.8f)"%(float(W),float(tail)))

def compare():
    c,s=roots()
    a,d=grid(c,s,65)
    # Real synthesis from symmetry in opposite frequencies, scaled by S.
    # Dot products use componentwise integer sums with a checked absolute bound.
    x,y,z=np.ogrid[:65,:65,:65]
    for filtered in (False,True):
        p=np.zeros((4,65,65,65),dtype=np.int64)
        bound=[0]*4
        for n,v in template():
            angle=(n[0]*x+n[1]*y+n[2]*z)%128
            q=sum(k*k for k in n)
            for j in range(4):
                k=v[j] if not filtered else round(v[j]*F(5000-49*q,5000))
                bound[j]+=abs(k)
                p[j]+=k*(c[angle] if j==0 else -s[angle])
        assert max(bound)<4*S
        p=(p+L//2)//L
        err=sum((p[j]-(a[j]*S+d//2)//d)**2 for j in range(4))
        limit=110 if filtered else 94
        assert int(err.max())<((limit*S//1000)-500)**2
        print("quadratic filter" if filtered else "unfiltered","grid maximum %.8f"%((int(err.max()))**.5/S))
if __name__=="__main__":
    envelope()
    transform_tail()
    compare()