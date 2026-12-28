"""Independent polynomial checks, no scientific Python required."""
from math import factorial as f, comb, ceil, sqrt
from fractions import Fraction as F
from itertools import product

def c(j):
    return F(comb(2*j,j),4**j)

def P(n):
    # Rodrigues formula
    return {n-2*j:F((-1)**j*f(2*n-2*j),2**n*f(j)*f(n-j)*f(n-2*j))
            for j in range(n//2+1)}

def moment(p,k):
    # Integrate every monomial after direct differentiation.
    return sum(v*f(i)/f(i-2*k)*(-1)**j*comb(k,j)*2/(i-2*k+2*j+1)
               for i,v in p.items() if i>=2*k for j in range(k+1))

def evaluate(a,x):
    return sum(v*x**j for j,v in a.items())

def cheb(n,x):
    a,b = F(1),x
    for _ in range(n):
        a,b = b,2*x*b-a
    return a

checks=0
for n in range(2,43,2):
    p,m = P(n),n//2
    A = 16/((n-1)*n*(n+1)*(n+2)*c(m-1)*c(m+1))
    assert A>=F(8,3*n**3)
    assert p[0]==(-1)**m*c(m) and p[0]<=F(3,8)
    weights=[]
    for k in range(1,m+1):
        I = moment(p,k)
        assert I==(4 if k==1 else prev*k*(n-2*k+2)*(n+2*k-1)/(k-1))
        prev=I
        W = I**2*f(n-2*k)/f(n+2*k)/k**2
        assert W==A*c(m-k)*c(m+k)
        weights.append(W)
    # More points than the polynomial degree.
    for i in range(n+1):
        x = F(2*i-n,n)
        lhs = 2*sum(w*(1-cheb(2*k,x)) for k,w in enumerate(weights,1))
        assert lhs==A*(1-evaluate(p,x))
        checks+=1
q=P(4)
value=sum(v*F(3,7)**(j//2) for j,v in q.items())
assert value==-F(3,7) and (1-value)/(1-q[0])==F(16,7)
print("even degrees 2 through 42, exact moment checks",sum(range(1,22)))
print("exact separation identity checks",checks,"quartic ratio", (1-value)/(1-q[0]))
for M in [1,2,6,24,96,384,1536]:
    L=ceil(2*sqrt(M))-1
    assert (L+1)**2>=4*M and L*L<4*M
    print("axes",M,"degree limit",2*L,"lower bound times pi^2", F(5,24*(2*L)**3))

# Squared distance Gram test by exact determinant of anchored inner products.
def det(a):
    if not a:return 1
    return sum((-1)**i*u*det([r[:i]+r[i+1:] for r in a[1:]])
               for i,u in enumerate(a[0]))
count=0
for a in product(map(F,[1,2,4,12]),repeat=4):
    for I in (F(1,2),F(3,4),F(1)):
        def D(i,j):
            return 0 if i==j else a[i]**2+a[j]**2+2*I*a[i]*a[j]
        g=[[ (D(0,i)+D(0,j)-D(i,j))/2 for i in range(1,4)] for j in range(1,4)]
        test=I*(4-sum(1/x for x in a)**2/sum(1/x**2 for x in a))
        assert (det(g)>=0)==(test<=1+I)
        count+=1
print("four-point Gram tests",count)
