"""Integer examples and exact combinatorial sizes for Tight.md."""
from fractions import Fraction as F
from itertools import product
from math import comb, log2


def joint(m,q):
    """Largest possible mean for a common decoder with q dividing 2^m."""
    assert (1<<m)%q == 0
    left = q
    errors = 0
    for j in range(m+1):
        take = min(left,comb(m,j)*3**j)
        errors += j*take
        left -= take
        if not left:
            return 1-F(errors,m*q)
    raise AssertionError


def pair_test():
    # Three qubits in order O1, O2, D. Values include sqrt(6).
    bits = list(product(range(2),repeat=3))
    W = [{(x,y,z):int(x==z and y==b)+int(y==z and x==b)
          for x,y,z in bits} for b in range(2)]
    def inner(u,v):
        return sum(u[t]*v[t] for t in bits)
    def twice_bell(w,j):
        P = {}
        for t in bits:
            P[t] = 0
            if t[j] == t[2]:
                for u in range(2):
                    y = list(t)
                    y[2] = y[j] = u
                    P[t] += w[tuple(y)]
        return P
    for b,w in enumerate(W):
        for c,v in enumerate(W):
            assert inner(w,v)==6*(b==c)
            for i in range(2):
                assert inner(w,twice_bell(v,i))==9*(b==c)
        A,B = [twice_bell(w,j) for j in range(2)]
        assert all(A[t]+B[t]==3*w[t] for t in bits)
    assert joint(2,4)==F(5,8)
    print('Two outputs, four body dimensions, alternative 3/4, joint mean 5/8.')


def nontrivial_joint():
    # m=4, q=8 lowest errors, labels 0,1,2,3 are I,X,Z,XZ.
    m,q = 4,8
    d = 2**m
    s = d*d//q
    words = sorted(product(range(4),repeat=m),key=lambda u:sum(bool(j) for j in u))[:q]
    def pauli(u,x):
        y,sign = x,1
        for i,b in enumerate(u):
            y ^= (b & 1)<<i
            if (b & 2) and ((x>>i)&1):
                sign *= -1
        return y,sign
    for u in words:
        for v in words:
            dot = 0
            for x in range(d):
                a,b = pauli(u,x)
                c,e = pauli(v,x)
                dot += (a==c)*b*e
            assert dot == d*(u==v)
    score = F(sum(u.count(0) for u in words),m*q)
    assert score == joint(m,q)
    assert s==32 and q*(s//d)==d
    assert F(1,q)==F(s,d*d)
    print('Four outputs, 32 body dimensions, mean',score,
          'joint Bell',F(1,q),'feedback gap',1-F(1,q))


def common_cost(m):
    # Largest number of lowest-weight strings with average weight <= m/10.
    count = error = 0
    layer = 1
    for j in range(m+1):
        if 10*(error+j*layer)>m*(count+layer):
            maxq = 10*(j*count-error)//(10*j-m)
            assert count <= maxq < count+layer
            logq = min(m,maxq.bit_length()-1)
            if m<=256:
                assert joint(m,1<<logq)>=F(9,10)
                assert logq==m or joint(m,2<<logq)<F(9,10)
            return 2*m-logq
        count += layer
        error += j*layer
        layer = 3*layer*(m-j)//(j+1)
    raise AssertionError


def shell(m):
    # Largest odd error count at most ten percent.
    k = (m//10-1)//2*2+1
    assert 0<k<m and k%2 and (m & (m-1))==0
    total = comb(m,k)*3**k
    logq = total.bit_length()-1
    q = 1<<logq
    assert q<=total<2*q and total%m==0 and q%m==0 and logq<=m
    assert F(q*k,m).denominator==1
    cost = 2*m-logq
    assert m-k >= F(9*m,10)
    minimal = common_cost(m)
    assert minimal<=cost
    print('%6d  %5d  %5d  %5d  %.7f  %.7f  %5d'%(
          m,k,logq,cost,1-k/m,cost/m,minimal))


if __name__=='__main__':
    pair_test()
    nontrivial_joint()
    print('     m      k   logq   bits  min_score  bits/output  exact_common_bits_90pct')
    for m in (16,32,64,256,1024,4096,65536):
        shell(m)
    print('90 percent limiting cost %.9f'%(2+.9*log2(.9)+.1*log2(.1/3)))
