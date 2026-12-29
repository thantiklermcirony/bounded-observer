"""R367. Common-time test from matched phase pairs in turns. Standard library."""
from math import sqrt,pi,floor,ceil
def merge(items):
    out=[]
    for lo,hi in sorted(items):
        if out and lo<=out[-1][1]:out[-1]=(out[-1][0],max(hi,out[-1][1]))
        else:out.append((lo,hi))
    return out

def feasible(pairs,err=1e-8,band=40/(2*pi),limits=(.5,3.)):
    """Union of closed intervals for positive second/first duration.
    Assumes the first-wait unwrapped phase magnitude is at most band.
    """
    assert 0<limits[0]<=limits[1] and err>=0 and band>0
    choices=[limits]
    for a,b in pairs:
        part=[]
        for n in range(ceil(-band-a-err),floor(band-a+err)+1):
            x=max(-band,a+n-err)
            y=min( band,a+n+err)
            for left,right in choices:
                # For some r in [left,right], [rx,ry] and [b+m-err,b+m+err] overlap.
                for m in range(ceil(min(x*left,x*right)-b-err),floor(max(y*left,y*right)-b+err)+1):
                    lo,hi=left,right
                    d,e=b+m-err,b+m+err
                    if x>0:hi=min(hi,e/x)
                    elif x<0:lo=max(lo,e/x)
                    elif e<0:continue
                    if y>0:lo=max(lo,d/y)
                    elif y<0:hi=min(hi,d/y)
                    elif d>0:continue
                    if lo<=hi:part.append((lo,hi))
        choices=merge(part)
        if not choices:break
    return choices

def phase(x):return x-floor(x+.5)
def data(xs,r):return [(phase(x),phase(r*x)) for x in xs]
def contains(out,x):return any(a<=x<=b for a,b in out)

def checks():
    # Gaps of (sqrt(2) XX + sqrt(3) YY + sqrt(5) ZZ) * pi/8.
    x,y,z=[sqrt(i) for i in (2,3,5)]
    xs=[(x+z)/8,(y+z)/8,(x+y)/8]
    r=sqrt(7)
    pairs=data(xs,r)
    p=feasible(pairs,1e-6)
    assert len(p)==1 and contains(p,r)
    print('Three independent gaps. Ratio interval: %.8f to %.8f'%p[0])
    bad=pairs[:-1]+[(pairs[-1][0],pairs[-1][1]+.001)]
    assert not feasible(bad,1e-6)
    print('One phase detuned by 0.001 turns. No solution inside bounds.')
    s=sqrt(2)
    xx=[s/(r-s),1/(r-s)]
    yy=[xx[0]+1,xx[1]]
    p=feasible(data(xx,r),1e-7)
    assert contains(p,s) and contains(p,r)
    assert all(abs(phase(a-b))<1e-12 and abs(phase(r*a-s*b))<1e-12 for a,b in zip(xx,yy))
    print('Two-gap ambiguity. Both sqrt(2) and sqrt(7) fit.')
    for r in (sqrt(2),sqrt(3),sqrt(7),1,2.75):
        pairs=data([-1.2,-.01,.0,.07,2.94],r)
        assert contains(feasible(pairs,1e-7),r)
    print('Sign, wrap and zero-frequency cases passed.')
if __name__=='__main__':checks()
