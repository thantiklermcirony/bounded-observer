"""Exact dual witness for the three phases. Shifted units x in [0,22/7]."""
from fractions import Fraction as Q
from math import comb
from bands import best,half

def solve(A,b):
    q=[list(map(Q,row))+[Q(y)] for row,y in zip(A,b)]
    assert len(q)==len(A[0])
    for j in range(len(q)):
        row=next(i for i in range(j,len(q)) if q[i][j])
        q[j],q[row]=q[row],q[j]
        q[j]=[x/q[j][j] for x in q[j]]
        for i in range(len(q)):
            if i!=j:q[i]=[x-q[i][j]*y for x,y in zip(q[i],q[j])]
    return [r[-1] for r in q]

def horner(p,x):return sum(a*x**j for j,a in enumerate(p))

def polys():
    # First two polynomials vanish on their four nodes. The third is c-p0-p1.
    points=[(a,j,Q(2*(7*j+a)-22,22)) for a in (0,1,3) for j in range(4) if 7*j+a<=22]
    A=[];b=[]
    for a,j,u in points:
        v=[u**k for k in range(5)]
        A.append([(int(a==g)-int(a==3))*x for g in [0,1] for x in v]+[int(a==3)])
        b.append((-1)**j*int(a==3))
    coeff=solve(A,b)
    p0=coeff[:5];p1=coeff[5:10];c=coeff[-1]
    p2=[c*int(k==0)-x-y for k,(x,y) in enumerate(zip(p0,p1))]
    for a,j,u in points:assert horner({0:p0,1:p1,3:p2}[a],u)==(-1)**j*int(a==3)
    return p0,p1,p2,c

def derivative_bound(p):
    # Triangle bound after expanding about each of 100 equal cell centres.
    halves=100
    def bound(u):
        return sum(abs(sum(p[j]*j*comb(j-1,i)*u**(j-1-i) for j in range(i+1,5)))/halves**i
                   for i in range(4))
    return max(bound(Q(2*i+1,halves)-1) for i in range(halves))*Q(7,11)

def audit():
    p0,p1,p2,c=polys()
    K=[derivative_bound(p) for p in (p0,p1,p2)]
    for p,t in zip([p0,p1,p2],K):print('Coefficients',*[str(v) for v in p],'derivative certificate',str(t),round(float(t),6))
    _,D=best([Q(0),Q(1,7),Q(3,7)],5)
    assert c==half(Q(3,7),D[Q(3,7)])==Q(-12,49)
    print('Predicted real amplitude',c)
    C=(K[0]+K[1])/4+5*K[2]/8
    L=sum(abs(x) for p in (p0,p1) for x in p[1:])
    print('Error coefficients',float(C),float(L))
    return C,L

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    u,v=audit()
    assert u<16 and v<40
    C,L= (Q(16),Q(40))
    eps=Q(1,1000); err=Q(1,10000)
    radius=C*eps+L*err+2*eps**2
    lo=(Q(12,49)-radius)**2
    hi=(Q(12,49)+radius)**2+(eps/2)**2
    assert Q(5057,100000)<lo<hi<Q(7018,100000)
    print('Vector error',eps,'moment error',err,'amplitude radius',radius)
    print('Halfway probability interval. Outward rounded 0.05057 to 0.07018.')
    print('Unprotected direct diagonal motion gives 1 on the three eigenvectors.')
