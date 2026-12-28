"""Construct a two-observer schedule. Print all tests with --list. Standard library."""
import itertools, sys
from math import sqrt, ceil, log
A=range(1,5)
pairs=list(itertools.combinations(A,2))
# Each digit is a gate played in chronological order. Signs on whole rays do not matter.
def route(a,b):
    return ''.join(str(i)*2 for i in (range(a,b) if a<b else range(a-1,b-1,-1)))
def pair(i,a,b):
    return (route(i,a)+str(a)+route(a+1,b), route(a,b-1)+str(b-1)+route(b,i))
def trans(a,b):
    t=route(a,b-1)
    return t+str(b-1)*2+t[::-1]
signs=['1111','22'+'1111'+'222222']
def script():
    for i in (1,2):
        for k in A:
            w=route(i,k)
            for l in A:
                yield i,w+route(l,i),int(k==l)
            for d in signs:
                yield i,w+d+route(k,i),1
            for a,b in pairs:
                r=b if k==a else a if k==b else k
                yield i,w+trans(a,b)+route(r,i),1
        for a,b in pairs:
            w,l=pair(i,a,b)
            d=signs[int((a<3)==(b<3))]
            yield i,w+l,1
            yield i,w+d+l,0
            for k in (a,b):
                yield i,w+route(k,i),0.5

def ideal(i,word):
    # Store each coordinate as integer coefficients of 1 and sqrt(2)
    # divided by 2**k. Each step evaluates (x+-y)*sqrt(2)/2.
    v=[(int(i==j),0) for j in A]
    for s in word:
        k=int(s)-1
        (a,b),(c,d)=v[k:k+2]
        v=[(2*x,2*y) for x,y in v]
        v[k:k+2]=[(2*(b-d),a-c),(2*(b+d),a+c)]
    a,b=v[i-1]
    assert a*b==0
    return (2*(a*a+2*b*b))//(4**len(word)), (2*(a*a+2*b*b))%(4**len(word))

def bound(eps,lower=.47):
    eta=sqrt(eps)
    delta=2*eta
    alpha=sqrt(2)*delta
    a=1-3*delta
    r=sqrt(lower)-sqrt(2)*eta
    assert a>0 and r>0
    E=sqrt(1-2*r*r/(1+delta))
    gap=(sqrt(2-2*delta)-2*E-alpha*sqrt(2/(1-delta)))*sqrt((1-delta)/(1+delta))
    assert gap>0
    beta=alpha*(4/gap+2)
    b=alpha*(1+2/sqrt(a))
    z=b*(6/gap+1)
    t=3*(beta+delta)**2/a
    return gap,beta,z,1-t,1-t-z*z

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Run with assertions enabled.')
    tests={}
    for i,w,p in script():
        assert ideal(i,w)==(2*p,0)
        assert tests.setdefault((i,w),p)==p
    assert ideal(1,"11")== (0,0)
    if '--list' in sys.argv:
        for (i,w),p in sorted(tests.items()):
            print(i,w or '-',p)
    N=len(tests)
    h=sum(p==0.5 for p in tests.values())
    print(f'{N} distinct private questions / {N-h} extremes / {h} lower bounds / longest {max(len(w) for i,w in tests)} gates')
    print('epsilon  | phase separation | off-axis | leakage |  p in d=4 |  p in d=4..7  | launches')
    logerror=log(1/.01)
    m=ceil(logerror/(2*.02**2))
    for e in [1e-5,1.7e-6,1e-6,1e-7,1e-8]:
        gap,beta,z,t,q=bound(e)
        n=ceil(logerror/e)
        print('%8.2g   %.6f           %.6f   %.6f   %.8f   %.8f    %d'%(e,gap,beta,z,t,q,(N-h)*n+h*m))
        if e==1e-6: print(f'At 1e-6 use {n} trials per extreme and {m} per lower bound.')
    print('d>=8: no positive lower bound even for perfect private statistics.')
