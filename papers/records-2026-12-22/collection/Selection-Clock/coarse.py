"""Finite enclosures for count memories. Requires python-flint 0.9.0."""
from math import comb
from flint import arb, ctx

ctx.prec=92
ln2=arb(2).log()
n=450
C=[arb(comb(n,k)) for k in range(n+1)]
cuts=[[224],[173,276],[155,225,294],[147,189,259,302],
      [141,172,224,276,308],[137,163,199,250,286,312],
      [133,156,184,225,265,293,316]]

def entropy(v):
    return -sum(t*t.log() for t in v)/ln2

def four_bound(row,pi):
    D=arb(1024)/1000
    # Work on the lower half of the y grid, splitting the centre equally.
    half=arb(1)/2
    mu=pi[:225]+[pi[225]*half]
    assert sum(mu).contains(half)
    left=[];right=[];med=[]
    for v in row[:226]:
        a=[];b=[]
        s=t=arb(0)
        for j in range(n+1):
            a.append(s)
            b.append(t)
            s=s+v[j]
            t=t+v[n-j]
        left.append(a)
        right.append(b[::-1])
        # Median choices may tie exactly. Enclose every median instead.
        med.append((max(k for k in range(n+1) if a[k]<half),
                    min(k for k in range(n+1) if b[n-k]<half)))
    # A central crossing gives at least 1/4 bit of conditional entropy.
    lo=med[104][0]
    hi=med[120][1]
    for cut in range(lo-1,hi+1):
        cost=sum(w*entropy((left[i][cut+1],right[i][cut])) for i,w in enumerate(mu))
        assert cost>D/4
    print('central entropy checked for cuts',lo-1,'to',hi)
    # If there is no central crossing, let j be the first grid point
    # where the oriented posterior exceeds 1/2, on either ray.
    tests=0
    for direction,ray in [(-1,range(110,-1,-1)),(1,range(111,226))]:
        for j in ray:
            if 104<=j<=120:continue
            lo=med[min(j,j-direction)][0]
            hi=med[max(j,j-direction)][1]
            excess=arb(0)
            for i in ray:
                r=left[i][lo].min(right[i][hi])
                assert r>0 and r<half
                e=entropy((r,1-r))
                if (i-j)*direction>=0:
                    excess+=mu[i]*(e+D*(r-1))
                else:
                    excess+=mu[i]*(e-D*r).min(1-D*half)
            assert excess>0,(j,excess)
            tests+=1
    print('tail crossing tests',tests)
    # Bound each label contribution by an affine expression.
    beta=arb(587)/1000
    alpha=arb(248)/1000
    assert (-1-(beta+D*half)*ln2).exp()/ln2<alpha
    assert (-1-(beta-D*half)*ln2).exp()/ln2-D/4<alpha
    assert half-beta/2<alpha
    assert 4*alpha+beta<arb(159)/100
    assert 3*alpha+beta<arb(13315)/10000
    print('three- and four-label upper bounds 1.331 and 1.579 bits at 1.1025')

def certify(label,A,lo,hi,uplim):
    # Joint count weights. Factor out the row-dependent common multiplier.
    weights=[]
    row=[]
    for j in range(n+1):
        h=A*(2*j-n)/n
        u=(-h*n).exp()
        ratio=(2*h).exp()
        a=[]
        for c in C:
            a.append(c*u)
            u=u*ratio
        total=sum(a)
        weights.append(C[j]*total)
        row.append([v/total for v in a])
    norm=sum(weights)
    pi=[v/norm for v in weights]
    assert sum(pi).contains(1)
    full=entropy(pi)-sum(w*entropy(v) for w,v in zip(pi,row))
    j0,k0=(135,132) if label=='1.0500' else (100,97)
    # Central crossing excludes extreme thresholds.
    assert sum(pi[j0:n+1-j0])>arb(2)/3
    assert sum(row[j0][:k0])<arb(1)/2
    assert sum(row[n-j0][-k0:])<arb(1)/2
    assert entropy([arb(1)/3,arb(2)/3])<arb(92)/100
    values=[arb(0) for _ in range(n)]
    for j,v in enumerate(row):
        a=[]
        b=[]
        s=t=arb(0)
        for i in range(n):
            s=s+v[i]
            t=t+v[n-i]
            a.append(s)
            b.append(t)
        for i in range(k0-1,n-k0+1):
            values[i]+=pi[j]*entropy((a[i],b[n-1-i]))
    cap=arb(uplim)/10**12
    assert all(1-values[i]<cap for i in range(k0-1,n-k0+1))
    def bins(v,cuts):
        return [sum(v[i+1:j+1]) for i,j in zip([-1]+cuts,cuts+[n])]
    def info(cuts):
        return entropy(bins(pi,cuts))-sum(w*entropy(bins(v,cuts)) for w,v in zip(pi,row))
    sign=info(cuts[0])
    assert arb(lo)/10**12<sign<arb(hi)/10**12
    assert pi[225]>0
    print(label,'one-bit lower and upper in trillionths',lo,uplim)
    print('full information %.9f bits'%float(full))
    if label=='1.0500':
        for k,det in enumerate(cuts[1:],3):
            v=info(det)
            claim=[13315,16003,17742,19023,19961,20676][k-3]
            assert v>arb(claim)/10000
            print('states',k,'cuts',det,'bits %.9f'%float(v))
    if label=='1.1025':
        assert full < arb(19029)/10000
        four_bound(row,pi)

if __name__=='__main__':
    certify('1.0500',arb(21)/20,959846818395,959846818397,959848328980)
    certify('1.1025',arb(441)/400,999467903968,999467903970,999467904232)
