"""Integer enclosure for the best one-direction tidal gap. No optimizer required."""
from itertools import combinations
from fractions import Fraction as Q
from elastic import tensor,B,zero
def build():
    out=[]
    for b in B:
        v=[6*t for t in tensor(b,zero)]
        assert all(t.denominator==1 for t in v) and sum(v[:3])%2==0
        x,y,z,r,s,t=map(int,v)
        m=(x+y+z)//2
        out.append([[x-m,r,s],[r,y-m,t],[s,t,z-m]])
    return out
A=build()
def forms(v):
    return [sum(v[i]*S[i][j]*v[j] for i in range(3) for j in range(3)) for S in A]
def gap(v):
    vals=sorted(forms(v))
    return Q(min(b-a for a,b in zip(vals,vals[1:])),sum(x*x for x in v))
def polynomials(i,j,k):
    for X,Y in combinations(A,2):
        yield (X[i][i]-Y[i][i],2*(X[i][j]-Y[i][j]),2*(X[i][k]-Y[i][k]),
               X[j][j]-Y[j][j],2*(X[j][k]-Y[j][k]),X[k][k]-Y[k][k])
def outside(polys,x,y,m,p,q):
    # Chart (1,x/m,y/m), half-width 1/m on both free coordinates.
    # Drop a box when at least one pair stays strictly closer than p/q.
    low=m*m+max(abs(x)-1,0)**2+max(abs(y)-1,0)**2
    for a,b,c,d,e,f in polys:
        v=a*m*m+b*m*x+c*m*y+d*x*x+e*x*y+f*y*y
        hi=(abs(v)+abs(b*m+2*d*x+e*y)+abs(c*m+e*x+2*f*y)
                      +abs(d)+abs(e)+abs(f))
        if q*hi<p*low:return True
    return False
def certify(p,q):
    for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]:
        ps=list(polynomials(i,j,k))
        todo=[(0,0,1)]
        nr=depth=0
        while todo:
            x,y,m=todo.pop()
            nr+=1
            depth=max(depth,m.bit_length()-1)
            if outside(ps,x,y,m,p,q):continue
            assert m < 2**56 and nr<1000000
            todo.extend((2*x+a,2*y+b,m*2) for a in (-1,1) for b in (-1,1))
        print('Chart',i,'boxes',nr,'maximum depth',depth)
def main():
    v=(4,2,1)
    assert forms(v)==[17,153,66,-30,-126,-174,-247] and gap(v)==Q(47,21)
    print('Simple direction',v,'scores',forms(v),'gap in stress units',gap(v)/6)
    # Rational approach to a triple contact. Lower bound depends only on the final vector.
    l,r=Q(24,100),Q(25,100)
    for _ in range(60):
        y=(l+r)/2
        z=y/(1-2*y)
        if 3+4*y+3*y*y-5*z*z-24*y*z>0:l=y
        else:r=y
    h=10**12
    w=(h,round(l*h),round(l*h/(1-2*l)))
    lo=gap(w)
    print('Near-optimal direction',w,'scaled gap',lo)
    assert lo>Q(2261291606,10**9)
    certify(2261291607,10**9)
    print('Maximum gap times six strictly between 2.261291606 and 2.261291607')
    assert gap(v)*1000>Q(2261291607,10**9)*989
    print('Simple direction achieves more than 98.9 percent of the optimum')
if __name__=='__main__':main()
