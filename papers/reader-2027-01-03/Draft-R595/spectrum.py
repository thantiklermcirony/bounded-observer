"""Integer and rational minimax bounds for the six material phases."""
from fluid import I,Q,U
from itertools import combinations
from pathlib import Path
import re
LOW=Q(1756404,100000)
HIGH=Q(1756406,100000)
COEFF=[17919423030, -264580590626, 2239041730454210, -6811811172493256, 6933537260776935, -2361340304911288, 975487035577, -350198895552, 10350238861963, -18590778664838, 8442620943339, -14389258360, 64643280268, -57519926687, -955297615]
NODES=[0, 1220, 1229, 2749, 2756, 2788, 3400, 4211, 4241, 5220, 5229, 6622, 6626, 8213, 8215, 10000]

def phases():
    txt=Path(__file__).with_name('fluid.txt').read_text(encoding='utf8')
    data=[I(int(a),int(b)) for a,b in re.findall(r'(?m)^Fluid .*\[(\d+),(\d+)\]$',txt)]
    assert len(data)==6
    return data
def freq():
    w=sorted([(b-a)*10**6 for a,b in combinations(phases(),2)],key=lambda x:x.a)
    assert w[0].a>0 and all(x.b<y.a for x,y in zip(w,w[1:]))
    return w

def mag(u):return max(-u.a,u.b)
# Fixed point at 10^32. Only reduced arguments of absolute value <= 1/2.
def trig(z):
    from math import factorial
    t=z*Q(1,128)
    assert mag(t)*2<=U and 2**27*factorial(27)>U
    x=t*t
    c=I(1);s=I(1)
    for j in range(13,0,-1):
        c=1-c*x*Q(1,(2*j)*(2*j-1))
        s=1-s*x*Q(1,(2*j)*(2*j+1))
    # Taylor polynomials through degree 26 and 27. Absolute remainders < 1/U.
    c=c+I(-1,1);s=s*t+I(-1,1)
    for _ in range(7):s,c=2*s*c,c*c-s*s
    return s,c
def trig_mid(z):
    # Evaluate midpoint and bound argument uncertainty using |cos'|,|sin'| <= 1.
    s,c=trig(I(z.mid()))
    size=(z.b-z.a+1)//2
    return s+I(-size,size),c+I(-size,size)

def inverse(M):
    n=len(M)
    m=[row[:]+[Q(j==i) for j in range(n)] for i,row in enumerate(M)]
    for i in range(n):
        j=next(j for j in range(i,n) if m[j][i])
        m[i],m[j]=m[j],m[i]
        m[i]=[v/m[i][i] for v in m[i]]
        for j in range(n):
            if i!=j and m[j][i]:
                z=m[j][i]
                m[j]=[x-z*y for x,y in zip(m[j],m[i])]
    return [row[n:] for row in m]

def witness():
    nodes=[HIGH*j/10000 for j in NODES]
    n=len(nodes)
    B=[[I(1)]*n]+[[trig_mid(d*r)[1] for r in nodes] for d in freq()]
    mid=[[x.mid() for x in row] for row in B]
    P=inverse(mid)
    w=[row[0] for row in P]
    assert min(w)>0 and sum(w)==1
    # Bound all perturbations of the true matrix about its rational midpoint.
    err=[[Q(x.b-x.a,2*U) for x in row] for row in B]
    rowerr=[sum(row) for row in err]
    res=[sum(a*b for a,b in zip(row,w)) for row in err]
    def maxbound(x):return max(sum(abs(p)*f for p,f in zip(row,x)) for row in P)
    radius=maxbound(rowerr)
    resid=maxbound(res)
    print('Nominal minimum weight %.9g, inverse residual factor %.9g'%(min(w),radius))
    assert radius<1
    move=resid/(1-radius)
    print('Worst absolute weight correction %.9g, certified remaining minimum %.9g'%(move,min(w)-move))
    assert move<min(w)
    print('Positive symmetric spectral levels',2*n-1)
    print('Conditional pair overlap with midpoint weights below %.9g'%max(res))
    assert max(res)<Q(4,10**13)
    return nodes,w

def separate():
    fs=freq()
    co=[Q(i,10**12) for i in COEFF]
    assert len(co)==len(fs)
    fourth=sum(abs(c)*Q(mag(d),U)**4 for c,d in zip(co,fs))
    # Derivative factors in the local Taylor polynomial.
    factors=[[(d*c if k==1 else c if k==0 else d*d*(-c)*Q(1,2)
             if k==2 else d*d*d*(-c)*Q(1,6)) for c,d in zip(co,fs)] for k in range(4)]
    # For the odd derivatives the signs above are reversed; only absolute values enter.
    active=[(Q(0),LOW)]
    boxes=0;least=Q(1)
    while active:
        a,b=active.pop()
        r=(a+b)/2;h=(b-a)/2
        pairs=[trig_mid(d*r) for d in fs]
        mixed=[sum(p[1-i%2]*c for p,c in zip(pairs,row)) for i,row in enumerate(factors)]
        bound=Q(mixed[0].a,U)-sum(Q(mag(mixed[i]),U)*h**i for i in (1,2,3))-fourth*h**4/24
        if bound<=0:
            assert b-a>Q(1,10**9),(float(r),float(bound))
            active.extend([(a,r),(r,b)])
        else:
            boxes+=1
            least=min(least,bound)
    print('Positive separating cosine sum on',boxes,'closed boxes. Lower margin %.9g'%least)
    return least
def main():
    lower=separate()
    nodes,w=witness()
    print('Optimal half range strictly above',LOW,'and at most',HIGH,'in million radians per action unit')
    print('Certified relative bracket below %.9g'%(HIGH/LOW-1))
    print('Nominal design, offset in millions, combined probability of both signs')
    for r,p in zip(nodes,w):print('%.9f %.15f'%(r,p))
    assert lower>0 and HIGH/LOW-1<Q(12,10**7)
if __name__=='__main__':main()
