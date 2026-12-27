"""Exact width-four certificates over the ring Z[sqrt(3)]."""
from itertools import permutations
def add(x,y):return x[0]+y[0],x[1]+y[1]
def scale(n,x):return n*x[0],n*x[1]
def mul(x,y):return x[0]*y[0]+3*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def sign(x):
    a,b=x
    if a<0:return -sign((-a,-b))
    if b>=0:return int(a+b>0)
    return (a*a>3*b*b)-(a*a<3*b*b)
def power(n):
    v=(1,0)
    for _ in range(n):v=mul(v,(2,1))
    return v
def det(U):
    v=(0,0)
    for p in permutations(range(len(U))):
        u=((-1)**sum(a>b for i,a in enumerate(p) for b in p[i+1:]),0)
        for i,j in enumerate(p):u=mul(u,U[i][j])
        v=add(v,u)
    return v
def counts(d,t):
    C=[[int(i==j) for j in range(d+1)] for i in range(d+1)]
    for _ in range(t):
        C=[[a+2*b+c for a,b,c in zip([0]+r,r,r[1:]+[0])] for r in C]
    return C
def minors(q,t):
    # W = 6 diag(h_i/h_(q-i))
    h=[(1,0),(0,1),(2,0),(0,1),(1,0)]
    inv=[(6,0),(0,2),(3,0),(0,2),(6,0)]
    W=[mul(h[i],inv[q-i]) for i in range(q+1)]
    L=range(q+1)
    A=counts(q,t)
    U=[]
    for i in L:
        row=[]
        for j in L:
            v=mul(W[i],power(2*t)) if i==j else (0,0)
            for k in L:v=add(v,scale(-20*A[k][i]*A[k][j],W[k]))
            row.append(v)
        U.append(row)
    return [sign(det([row[:j] for row in U[:j]])) for j in range(1,q+2)]
def gap(d,h,n):
    A=counts(d,n)
    B=counts(2*h,n)[h]
    return max(20*A[i][j]-B[h+i-j] for i in range(d+1) for j in range(d+1))
if __name__=='__main__':
    for t in (6,7):
        v=add(power(2*t),(-20*3**(2*t),0))
        print("Correct total, t =",t,"slack a+b sqrt(3)",v,"sign",sign(v))
        assert sign(v)==(1 if t==7 else -1)
    for t in (49,50):
        cert=[minors(q,t) for q in range(4)]
        print("Wrong totals, t =",t,"signs of all leading minors",cert)
        assert (min(map(min,cert))>0 if t==50 else -1 in cert[3])
    for h,b in [(8,67),(9,66)]:
        assert all(gap(4,h,t)>0 for t in range(1,b)) and gap(4,h,b)<=0
        print("Independent reader, rival width 4, reference width",2*h,"first 95% deadline",b)
