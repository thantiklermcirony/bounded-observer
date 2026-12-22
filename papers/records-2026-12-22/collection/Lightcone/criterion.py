"""From 17 exact angular covariance derivatives to a positive wave residual.
No fit to the input spectrum. Fractions only. See Criterion.md."""
from math import comb
from fractions import Fraction as Q
from functools import lru_cache

def K(l):return Q(4*(l-3),5*l)
def L2(l,t):return 2*t-Q(6,7)+Q(4*l,21)
def L3(l,t):return (l-8)*(6*t-Q(4,3)+Q(2*l,9))
def weight(l,t):return 21*(3*t+1)*L2(l,t)+2*L3(l,t)

@lru_cache(None)
def jet(p,q,s,c):
    # Derivatives of cos(x)^p sin(x)^q through order three.
    terms={(p,q):1}
    out=[]
    for _ in range(4):
        out.append(sum(val*c**a*s**b for (a,b),val in terms.items()))
        nxt={}
        for (a,b),val in terms.items():
            if a:nxt[a-1,b+1]=nxt.get((a-1,b+1),0)-a*val
            if b:nxt[a+1,b-1]=nxt.get((a+1,b-1),0)+b*val
        terms=nxt
    return out

@lru_cache(None)
def geometry(n,s,c):
    # Direct expansion in powers of mu, the sky dot product.
    # Each term has the same radial factor at either end.
    l=n*(n+2)
    out=[[Q(0)]*6 for _ in range(5)]
    for i in range(n//2+1):
        k=n-2*i
        coef=Q((-1)**i*2**k*comb(n-i,i),n+1)
        for q in range(k+1):
            y,yp,d,dp=jet(k-q,q,s,c)
            b=d+Q(l,3)*y
            bp=dp+Q(l,3)*yp
            row=(b*b,b*bp,bp*bp,y*y,b*y,bp*y)
            a=coef*comb(k,q)
            for j in range(min(q,4)+1):
                for m in range(6):out[j][m]+=a*row[m]
                a*=q-j
    return out
def observe(modes,s,c):
    # Inputs are (n,v,u,A,variance). No wave equation used.
    arr=[[Q(0)]*d for d in (4,3,3,3,2,2)]
    for n,v,u,a,p in modes:
        l=n*(n+2)
        for j,(f,h,i,w,y,d) in enumerate(geometry(n,s,c)):
            values=(9*v*v*f,9*(v*v*h-u*v*f),9*(u*u*f-2*u*v*h+v*v*i),
                    a*a*w,-3*v*a*y,3*a*(u*y-v*d))
            for m in range(6):
                k=j if m<3 else j-2
                if 0<=k<len(arr[m]):arr[m][k]+=p*values[m]/(l*l)
    return arr
def solve(M,b):
    n=len(M)
    rows=[list(a)+[t] for a,t in zip(M,b)]
    for i in range(n):
        x=rows[i][i]
        assert x
        rows[i]=[r/x for r in rows[i]]
        for j in range(n):
            if j!=i:rows[j]=[u-rows[j][i]*v for u,v in zip(rows[j],rows[i])]
    return [r[-1] for r in rows]
def functional(polys,values):
    # Express any polynomial of degree below len(polys) in this basis.
    grid=[n*(n+2) for n in range(2,2+len(polys))]
    coords=solve([[f(l) for l in grid] for f in polys],values)
    return lambda f:sum(x*f(l) for x,l in zip(coords,grid))
def recover(data,s,c,h):
    assert s>0 and s*s+c*c==1
    t=(c/s)**2
    gg,gb,bb,ww,gw,bw=data
    # Interpolated geometry requires only n=2,3,4,5. The polynomial
    # evaluated by a functional is needed solely at these same nodes.
    lookup={n*(n+2):geometry(n,s,c) for n in range(2,6)}
    def poly(j,i):
        return lambda l:Q(9,l*l)*lookup[l][j][i]/K(l)
    G=[poly(j,0) for j in range(4)]
    V=functional(G,gg)
    U=functional(G[:3],[V(poly(j,1))-gb[j] for j in range(3)])
    R=functional(G[:3],[bb[j]+2*U(poly(j,1))-V(poly(j,2)) for j in range(3)])
    A=functional([lambda l,j=j:poly(j,3)(l)/9 for j in range(2,5)],ww)
    w=lambda l:weight(l,t)
    a=21*(3*t+1)
    gv=[-4*gw[0]/s**4,-28*gw[1]/s**6]
    uv=[4*bw[0]/s**4,28*bw[1]/s**6]
    av=a*gv[0]+2*gv[1]
    au=a*uv[0]+2*uv[1]-(c/s)*84*gv[0]
    return A(w)+4*R(w)+4*h*h*V(w)-4*au+4*h*av-8*h*U(w)

def run():
    tests=0
    h=Q(89,3)
    for s,c in ((Q(3,5),Q(4,5)),(Q(1),Q(0)),(Q(4,5),Q(-3,5)),
                (Q(1000,250001),Q(249999,250001))):
        t=(c/s)**2
        def verify(modes):
            data=observe(modes,s,c)
            r=recover(data,s,c,h)
            total=0
            for n,v,u,a,p in modes:
                l=n*(n+2)
                total+=K(l)*p*weight(l,t)*(a-2*u+2*h*v)**2
            assert r==total and r>=0
            return r
        modes=[]
        for n in (2,3,4,5,6,9,12,17,28,41):
            for v,u,a in ((1,0,0),(0,1,0),(0,0,1),(2,-1,4),(-2,3,1),(1,3,-4)):
                verify([(n,Q(v),Q(u),Q(a),Q(1))])
                tests+=1
            v=Q(3-n,n+1)
            u=Q(5-n,7)
            modes.append((n,v,u,2*u-2*h*v,Q(1,n)))
        assert verify(modes)==0
        # A pair of equal and opposite errors at the same degree.
        bad=modes+[(6,Q(1),Q(0),-2*h+e,Q(1,2)) for e in (-1,1)]
        r=verify(bad)
        assert r>0
        print('sin=%s cos=%s: mixture 0, opposite errors %.9g'%(s,c,float(r)))
    print(tests,'exact individual jets, 4 null mixtures, 4 opposing-error mixtures.')
    print('17 angular derivatives per shell. All reconstructions equal direct squares.')
if __name__=='__main__':run()
