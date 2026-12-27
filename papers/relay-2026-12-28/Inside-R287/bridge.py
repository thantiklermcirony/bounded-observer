"""A finite operational certificate. Thresholds use integer arithmetic.
Every recorded cell enters one of the three regions. No postselection.
"""
from fractions import Fraction as F
from itertools import product


def eye(n):return [[int(i==j) for j in range(n)] for i in range(n)]
def power(s,n):
    if s<0:return []
    A=eye(s+1)
    for _ in range(n):A=step(A)
    return A

def step(A):
    return [[x+2*y+z for x,y,z in zip([0]+row,row,row[1:]+[0])] for row in A]

def fringe_ok(A,B,target):
    # One fringe misses an edge with probability at most two entry ratios.
    return all(2*target.denominator*b<=target.numerator*a
               for row,col in zip(A,B) for a,b in zip(row,col))

def spread(A):
    # Cross ratio for the two extreme rows of the path table.
    x,y=A[0][0],A[0][-1]
    return F(x*x-y*y,x*x+y*y)

def design(s,k,eta=F(1,100),fail=F(1,40000)):
    g=m=0
    A=eye(s+1)
    while spread(A)>eta:A=step(A);g+=1
    G=A
    A=eye(s+1)
    B=eye(s)
    while not fringe_ok(A,B,fail/2):
        A,B=step(A),step(B)
        m+=1
    # Union bound over two ends of the tape.
    err=max(F(4*b,a) for row,col in zip(A,B) for a,b in zip(row,col) if a)
    assert err<=fail and spread(G)<=eta
    return [m,g,2*m+2*g+k,float(err),float(spread(G))]

def verify_paths(s,m,g,k):
    # Independent enumeration of declared rays and their exact norms.
    from records import key
    import numpy as np
    h=np.sin(np.pi*np.arange(1,s+2)/(s+2))*np.sqrt(2/(s+2))
    lam=4*np.cos(np.pi/(2*(s+2)))**2
    t=2*g+k
    F=power(s,m)
    A=power(s,t)
    short=power(s,k)
    buf=power(s,g)
    words=[''.join(x) for x in product('hkud',repeat=m)]
    M=np.zeros((s+1,s+1))
    for x in words:
        r,j=key(x)
        if len(r)==s:M[r.count('d'),j]+=1
    # Inclusion-exclusion over endpoint walls, with both missing subtracted once.
    C=np.array(F,dtype=float)
    for i in (0,1):C[i:i+s,i:i+s]-=np.array(power(s-1,m))
    if s>=2:C[1:s,1:s]+=np.array(power(s-2,m))
    assert np.array_equal(M,C)
    p=h@M@np.array(A,dtype=float)@M@h/lam**(2*m+t)
    W=np.zeros_like(M)
    for x in product('hkud',repeat=t):
        r,j=key(x)
        for a in range(s+1):
            if a>=r.count('d') and a+r.count('u')<=s:
                W[a,a+j-r.count('d')]+=1
    assert np.array_equal(W,A)
    base=np.array(short)*np.outer(h,h)/lam**k
    worst=0.
    for a,b in product(range(s+1),repeat=2):
        if A[a][b]==0:continue
        law=np.array(short)*np.outer(buf[a],buf[b])/A[a][b]
        assert abs(law.sum()-1)<1.e-12
        worst=max(worst,np.abs(law-base).sum()/2)
    assert worst<=float(spread(buf))+1.e-12
    return p,worst

if __name__=='__main__':
    print('Walk enumeration, target success and maximum endpoint TV on small instances')
    for s in (1,2,3):
        p,r=verify_paths(s,6,s,2)
        print(s,'%.9f %.9f'%(p,r))
    q=F(3,2000)
    assert (1-q)**2000<F(1,20)
    assert q<(F(1,20)-F(1,100))**2
    print('All-pass rule with 2000 independent preparations, failure boundary 3/2000.')
    print('S   fringe m    buffer g  cells for k=100   ideal fail bound     buffer TV bound')
    for s in (1,2,3,4,5,6,8,10):
        m,g,n,f,b=design(s,100)
        print('%2d %9d %11d %15d %19.10g %17.10g'%(s,m,g,n,f,b))
