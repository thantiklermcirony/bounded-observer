"""Exact univariate certificates for the two spatial tests. Standard library."""
from law import Q,evolve,columns,determinant
from math import prod
co=[255954352861412880856464897,-616033225857408702474594336,240044086163699811849573376,-32518093796281829879775232,1390257350641474747760640]
def poly(z):return sum(v*z**i for i,v in enumerate(co))
def trim(x):
    while x and not x[-1]:x.pop()
    return x
def remainder(x,y):
    r=x[:]
    while len(r)>=len(y):
        m=Q(r[-1],y[-1])
        for i,v in enumerate(y):
            r[len(r)-len(y)+i]-=m*v
        trim(r)
    return r
def sturm(x):
    seq=[x,[v*i for i,v in enumerate(x) if i]]
    while len(seq[-1])>1:
        r=remainder(seq[-2],seq[-1])
        assert r
        seq.append([-a for a in r])
    return seq
def changes(x):
    b=[v>0 for v in x if v]
    return sum(v!=w for v,w in zip(b,b[1:]))
def coprime(x,y):
    while y:x,y=y,remainder(x,y)
    return len(x)==1

def interpolate(samples):
    # Ordinary Newton differences on integer abscissas -17 through 18
    v=samples[:]
    a=[Q(0)]*len(v)
    p=[Q(1)]
    for j in range(len(v)):
        for l,r in enumerate(p):a[l]+=r*v[0]
        v=[(y-x)/(j+1) for x,y in zip(v,v[1:])]
        p=[(17-j)*x+y for x,y in zip(p+[0],[0]+p)]
    return trim(a)

def check():
    S=sturm(co)
    assert changes([p[0] for p in S])-changes([p[-1] for p in S])==2
    bounds=[('0.71413111','0.71413112'),('3.44985500','3.44985501')]
    for lo,hi in bounds:
        assert poly(Q(lo)**2)*poly(Q(hi)**2)<0
        print("Positive singular slope in",lo,hi)
    alt=[];minors=[];samples=[]
    for s in range(-17,19):
        bundle=evolve(s)
        A=columns(bundle)
        R,P=bundle[-2:]
        minor=R.d(1).val*P.d(2).val-R.d(2).val*P.d(1).val
        assert minor==1536*s**3 and P.val==48*s
        assert determinant(A)==Q(4096,9)*s**12*poly(s*s)
        minors.append(determinant([row[:1]+row[2:] for row in A[:1]+A[2:]]))
        samples.append(A)
        if s==0:
            # Only 0,1,2,5,9 can contribute. Column five is a linear combination of 0 and 9.
            assert all(not row[j] for row in A for j in (3,4,6,7,8))
            assert all(row[5]==Q(71289,4)*(row[0]-row[9]) for row in A)
            assert determinant([[A[i][j] for j in (0,1,2,9)] for i in (0,4,5,7)])
            print("Homogeneous central rank four.")
        alt.append(determinant(columns(evolve(s,Q(-1,2)))))
    even=[Q(0)]*9
    even[::2]=co
    B=interpolate(alt)
    C=interpolate(minors)
    assert all(sum(a*s**i for i,a in enumerate(B))==v for s,v in zip(range(-17,19),alt))
    print('Two 36-point identities and the origin curvature minor passed.')
    print('Offset determinant and central cofactor degrees',len(B)-1,len(C)-1)
    assert coprime(B,even) and coprime(C,even)
    print('Both gcds with the exceptional polynomial are constant.')
    mats=[[interpolate([A[i][j] for A in samples]) for j in range(10)] for i in range(10)]
    assert max(len(row[j]) for row in mats for j in range(10))<=8
    print('Thus central rank 9 and offset rank 10 at each nonzero central root.')
    return {'center':mats,'offset':B}
if __name__=='__main__':
    import sys,json
    obj=check()
    if '--plot' in sys.argv:print(json.dumps(obj,default=float,separators=(',',':')))
