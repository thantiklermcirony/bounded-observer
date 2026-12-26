"""Determinant and operational stability checks for the single-phase family."""
from patch import *
from math import comb
import json

def addpoly(a,b):return [x+y for x,y in zip(a+[Q()]*(len(b)-len(a)),b+[Q()]*(len(a)-len(b)))]
def mul(a,b):
    c=[Q()]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c
def interpolate(xs,ys):
    p=[Q()]
    for i,x in enumerate(xs):
        term=[ys[i]]
        for j,y in enumerate(xs):
            if i!=j:term=mul(term,[Q(-y,x-y),Q(1,x-y)])
        p=addpoly(p,term)
    while len(p)>1 and p[-1]==0:p.pop()
    return p
def val(p,s):return sum(x*s**i for i,x in enumerate(p))
def bernstein(p,L,H):
    q=[sum(c*comb(i,j)*L**(i-j)*(H-L)**j for i,c in enumerate(p) if i>=j)
       for j in range(len(p))]
    return [sum(q[j]*Q(comb(k,j),comb(len(p)-1,j)) for j in range(k+1)) for k in range(len(p))]
def certificate(p,L,H,level=0):
    b=bernstein(p,L,H)
    if all(x>0 for x in b) or all(x<0 for x in b):return [level]
    assert level<25,(L,H)
    m=(L+H)/2
    return certificate(p,L,m,level+1)+certificate(p,m,H,level+1)

def experiment():
    e0=event(0)
    base=block(e0)
    deriv=lambda e:[[v.d(i).val for i in I] for v in invariants(e)]
    grad0=deriv(e0)
    rows=[[[v] for v in r] for r in base]
    wp=[];cp=[]
    for j in (1,2,3):
        ep,em=event(j),event(j,-1)
        for a,b,c in zip(base,block(ep),block(em)):
            rows.append([[x,(y-z)/2,(y+z)/2-x] for x,y,z in zip(a,b,c)])
        delta=[[v-w for v,w in zip(r,s)] for r,s in zip(deriv(ep),grad0)]
        def dc(t):
            return determinant([[v+t*w for v,w in zip(r,s)] for r,s in zip(grad0,delta)])
        assert dc(-1)==determinant(deriv(em))
        cp.append(interpolate(range(-2,3),[dc(x) for x in range(-2,3)]))
        wp.append(interpolate(range(-1,2),[rankwaves(*prepare(j,x)[1:3]) for x in range(-1,2)]))
    def reduced(t):
        return determinant(base+[[v[1]+t*v[2] for v in r] for r in rows[8:]])
    p=interpolate(range(-12,13),[reduced(x) for x in range(-12,13)])
    assert val(p,15)==reduced(15)
    def matrix(t):return [[val(v,t) for v in row] for row in rows]
    assert determinant(matrix(2))==val(p,2)*2**24
    print('Wave determinant polynomials',wp)
    print('Curvature Jacobian polynomials',cp)
    print('Response determinant = s^24 p(s), degree of p',len(p)-1)
    print('Coefficients from s^0')
    print(*p,sep='\n')
    return rows,wp,cp,p,matrix

def rank(A):
    a=[list(row) for row in A]
    r=0
    for j in range(len(a[0])):
        k=next((l for l in range(r,len(a)) if a[l][j]),None)
        if k is None:continue
        a[r],a[k]=a[k],a[r]
        fac=a[r][j]
        a[r]=[v/fac for v in a[r]]
        for k in range(r+1,len(a)):
            a[k]=[x-a[k][j]*y for x,y in zip(a[k],a[r])]
        r+=1
    return r

def sensitivity(m):
    scales=[max(map(abs,c)) for c in zip(*m)]
    inv=invert([[x/s for x,s in zip(row,scales)] for row in m])
    return max(sum(map(abs,r)) for r in inv)
def main():
    rows,wp,cp,p,matrix=experiment()
    assert len(p)==24 and p[0]
    assert rank(matrix(0))==8
    # Bending at the fifth mark is -s X^2.
    def extra(t):
        n=matrix(t)
        n[8:16]=matrix(-t)[8:16]
        return n
    L,H=Q(60,1000),Q(61,1000)
    for poly in wp+cp:certificate(poly,Q(0),Q(1))
    certificate(cp[0],-H,-L)
    certificate(p,Q(0),L)
    certificate(p,H,Q(1))
    certificate([i*v for i,v in enumerate(p)][1:],L,H)
    assert val(p,L)>0>val(p,H)
    for _ in range(45):
        mid=(L+H)/2
        if val(p,mid)>0:L=mid
        else:H=mid
    print('Unique exceptional positive s through 1',L,H,float(L))
    print('Positive derivative magnitude proved on initial bracket.')
    def reduced2(t):
        d=rows[8:]
        return determinant(matrix(0)[:8]+[[(-a if j<8 else a)+t*b for x,a,b in r] for j,r in enumerate(d)])
    p2=interpolate(range(-12,13),[reduced2(x) for x in range(-12,13)])
    certificate(p2,Q(60,1000),Q(61,1000))
    assert val(p2,1)==determinant(extra(1))!=0
    print('Switched minor regular over entire bracket, curvature and wave tests passed.')
    print('Scaled inverse norm in fixed event frames')
    norm=[]
    for t in [Q(1,100),Q(1,20),Q(3,50),Q(61,1000),Q(1,10),Q(1,2),Q(1)]:
        x=sensitivity(matrix(t));y=sensitivity(extra(t))
        norm.append([float(t),float(x),float(y)])
        print(t,format(float(x),'.6f'),format(float(y),'.6f'))
    import sys
    if '--plot' in sys.argv:
        print(json.dumps({'names':[name(k) for k in keys], 'entries':[[list(map(float,c)) for c in r] for r in rows],
                          'p':[float(x/p[0]) for x in p], 'alt':[float(x/p[0]) for x in p2], 'norm':norm,
                          'root':float(L)},separators=(',',':')))
if __name__=='__main__':main()
