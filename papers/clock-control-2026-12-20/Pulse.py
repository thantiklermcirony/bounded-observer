"""Finite-duration checks on transverse specializations. See Pulse.md.
Use only the standard library. Exact rational arithmetic throughout.
"""
from fractions import Fraction as R

def trim(a):
    while a and not a[-1]:a.pop()
    return a

def add(*u):
    a=[R(0)]*max(map(len,u))
    for v in u:
        for j,q in enumerate(v):a[j]+=q
    return trim(a)

def scale(q,u):return trim([q*p for p in u])

def times(*u):
    a=[R(1)]
    for v in u:
        if not a or not v:return []
        h=[R(0)]*(len(a)+len(v)-1)
        for i,c in enumerate(a):
            for j,d in enumerate(v):h[i+j]+=c*d
        a=trim(h)
    return a

def divmodp(a,b):
    a=a[:]
    u=[R(0)]*(len(a)-len(b)+1)
    while len(a)>=len(b):
        k=len(a)-len(b)
        q=a[-1]/b[-1]
        u[k]=q
        for i,c in enumerate(b):a[i+k]-=q*c
        trim(a)
    return trim(u),a

def val(p,x):return sum(v*x**i for i,v in enumerate(p))

X=[R(0),R(1)]
XX=[R(0),R(0),R(1)]
one=[R(1)]
def trial(g,y,z,r):
    # Calibrated cubic family. d = X D, a = X^2 A, b = X^2 B, c = X^2 C.
    d=[R(1,4),(y+1/y+z+1/z-6)/4,R(1,4)]
    A=add(one,scale(-g*y*z,d))
    a=times(XX,A)
    b=add(scale(-2,XX),scale(-1+2*g,times(X,d)))
    c=add(XX,scale(-g/(y*z),d))
    if g:
        assert len(A)==3 and A[0] and len(c)==3
        assert add(A,scale(-(y*z)**2,c))==add(one,scale(-(y*z)**2,XX))
        assert val(A,1/(y*z)) and val(A,-1/(y*z))
        assert val(b,-1)**2<4*val(a,-1)*val(c,-1)
    # The columns span all initial pairs of degree at most r. At step n
    # store X^(2n) f_n and X^(2n+2) f_(n+1), hence the extra XX on c.
    basis=[]
    for i in range(r+1):
        p=[R(0)]*i+one
        basis.extend([(p,[]),([],times(XX,p))])
    dims=[len(basis)]
    for _ in range(r+3):
        rows=[]
        for u,v in basis:
            q,m=divmodp(scale(-1,add(times(b,v),times(XX,c,u))),A)
            rows.append((v,q,m))
        # Keep the kernel of the polynomial remainder on these columns.
        for j in range(len(A)-1):
            col=lambda m: m[j] if len(m)>j else R(0)
            k=next((k for k,(_,_,m) in enumerate(rows) if col(m)),None)
            if k is None:continue
            pivot=rows.pop(k)
            rows=[tuple(add(x,scale(-col(row[2])/col(pivot[2]),y0))
                        for x,y0 in zip(row,pivot)) for row in rows]
        assert all(not m for _,_,m in rows)
        basis=[(v,q) for v,q,m in rows]
        dims.append(len(basis))
    if g:assert dims[-1]==0
    else:assert len(set(dims))==1
    return dims

if __name__=='__main__':
    if not __debug__:raise SystemExit("Enable assertions.")
    for g in [R(0),-R(1,24),R(1,16),-R(1,16)]:
        print('Shift',g,'initial span 5. Dimensions as updates accumulate:',
              *trial(g,R(-1),R(-1),5))
        for y,z in [(R(-1),R(-1)),(R(-9,10),R(-10,11))]:
            for r in (0,1,2,3,4,5,6):trial(g,y,z,r)
    print('56 rational trials. All nonzero shifts lose every compact pair by the proved bound.')
    # At the shifted example a compact trial response with radius R
    # must leave squared l1 residual at least 96^2/97^(R+3).
    for radius in (1,3,5):
        print('Radius',radius,'l1 error at least',R(96,97**((radius+3)//2)))
