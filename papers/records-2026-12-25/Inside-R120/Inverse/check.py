"""R120. Gravitating directional pulses on a three-torus. No measured data."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as Rat
from itertools import combinations_with_replacement as cwr
from math import comb, factorial
from random import Random
getcontext().prec=55
zero,one=D(0),D(1)
def dec(s):return [D(i) for i in s.split()]
kap,lam,mass,initial_speed,amp=dec('.8 .7 .9 1.7 .10')
mix=dec('.15 .2 .25 .30 .35 .40')
# Compressed symmetric forms in order aa, bb, cc, ab, ac, bc.
dirs=[(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1),(1,-2,1)]
def quadratics(B):
    a,b,c,d,e,f=B
    return [a,b,c,a+b+2*d,a+c+2*e,b+c+2*f,a+4*b+c-4*d+2*e-4*f]
def dyads(k):
    a,b,c,d,e,f,g=k
    return [a+d+e+g,b+d+f+4*g,c+e+f+g,d-2*g,e+g,f-2*g]
def mat(B):
    a,b,c,d,e,f=B
    return ((a,d,e),(d,b,f),(e,f,c))
def pack(M):
    return [M[i][j] for i,j in ((0,0),(1,1),(2,2),(0,1),(0,2),(1,2))]
def prod(A,B):
    return [[a*u+b*v+c*w for u,v,w in zip(*B)] for a,b,c in A]
def trace(M):
    return M[0][0]+M[1][1]+M[2][2]
def inverse(B):
    a,b,c,d,e,f=B
    A=b*c-f*f; k=e*f-c*d; h=d*f-b*e
    det=a*A+d*k+e*h
    assert det>0 and a>0 and a*b>d*d
    return [v/det for v in (A,a*c-e*e,a*b-d*d,k,h,d*e-a*f)],det

def pulses(s,width):
    # One additional simultaneous combination after the six basis controls.
    u=s/width
    i=int((u+D('1.5'))//3)
    if not 1<=i<=7:return [zero]*7
    t=D('1.5')-abs(u-3*i)
    p=amp if t>=1 else amp*t**3*(10-15*t+6*t*t)
    return ([a*p for a in mix] if i==7 else [p if j==i else zero for j in range(1,7)])+[zero]

def start():
    B=dec('1.10 .90 1.25 .09 -.07 .06')
    w=dec('.19 .18 .22 .20 .17 .16 .14')
    v=dec('-.05 .08 .07 -.12 .08 -.07 .02')
    z,dz=dec('.12 -.06')
    b=quadratics(B)
    mN2=mass**2*lam*inverse(B)[1].sqrt()
    cost=one+initial_speed**2+sum(vi*vi+bi*(wi*wi+D('.02')) for vi,bi,wi in zip(v,b,w))+dz**2+z*z*mN2
    rate=(kap*cost/6).sqrt()
    return B+[4*rate*x for x in B]+w+v+[z,dz,zero,initial_speed**2/2]

def rhs(state,width,ncopy,audit=False):
    B,V,w,v=state[:6],state[6:12],state[12:19],state[19:26]
    z,dz,s,energy=state[26:]
    inv,det=inverse(B)
    mn=mass**2*lam*det.sqrt()
    b=quadratics(B)
    u=pulses(s,width)
    speed2=2*energy-sum(x*y for x,y in zip(u,b))
    assert speed2>2
    # ncopy-1 passive copies carry the unpulsed fields.
    J=[wi*wi+D('.02')+ui/ncopy for wi,ui in zip(w,u)]
    C=[kap*(t+mn*z*z*iv/2) for t,iv in zip(dyads(J),inv)]
    BC=prod(mat(B),mat(C))
    Vinv=prod(mat(V),mat(inv))
    if audit:
        L=[[trace(Vinv)/4*(i==j)-Vinv[i][j]/2 for j in range(3)] for i in range(3)]
        rho=one+(speed2+(ncopy-1)*initial_speed**2)/ncopy+dz*dz+mn*z*z
        rho+=sum(x*x+y*t for x,y,t in zip(v,b,J))
        return abs(trace(L)**2-trace(prod(L,L))-kap*rho),speed2.sqrt()
    acceleration=[2*(trace(BC)*x-y)+z0 for x,y,z0 in
                  zip(B,pack(prod(BC,mat(B))),pack(prod(Vinv,mat(V))))]
    return V+acceleration+v+[-x*y for x,y in zip(b,w)]+[dz,-mn*z,speed2.sqrt(),
                sum(x*y for x,y in zip(quadratics(V),u))/2]

def advance(y,h,width,ncopy):
    def shift(v,t):return [a+t*b for a,b in zip(y,v)]
    a=rhs(y,width,ncopy)
    b=rhs(shift(a,h/2),width,ncopy)
    c=rhs(shift(b,h/2),width,ncopy)
    d=rhs(shift(c,h),width,ncopy)
    return [a+h*(i+2*j+2*k+l)/6 for a,i,j,k,l in zip(y,a,b,c,d)]

def simulate(width,ncopy,steps=48):
    h=width/steps
    stride=steps//12
    state=start()
    records={}; centers=[0]
    next_pulse=1
    target=D(3)*width
    maxerr=zero
    slowest=initial_speed
    for j in range(1,2*stride+1):
        state=advance(state,-h,width,ncopy)
        records[-j]=state[12:18]+[state[26],state[28]]
    state=start()
    for j in range(18*steps):
        records[j]=state[12:18]+[state[26],state[28]]
        if j%12==0:
            err,speed=rhs(state,width,ncopy,True)
            maxerr=max(err,maxerr)
            slowest=min(speed,slowest)
        if next_pulse<8 and state[28]>=target:
            centers.append(j)
            next_pulse+=1
            target+=3*width
        if next_pulse==8 and j>=centers[-1]+2*stride:break
        state=advance(state,h,width,ncopy)
    assert len(centers)==8
    # Check calibration and nonoverlap using only the trigger readings.
    for i,j in enumerate(centers):
        assert all(abs(records[k][-1]/width-3*i)<D('.5') for k in range(j-2*stride,j+2*stride+1))
    return records,centers,h,stride,maxerr,slowest

def infer(rows,centers,h,d):
    step=d*h
    def second(i):
        return -(rows[d][i]+rows[-d][i]-2*rows[0][i])/step**2/rows[0][i]
    def fourth(j,i):
        return (rows[j-2*d][i]-4*rows[j-d][i]+6*rows[j][i]-4*rows[j+d][i]+rows[j+2*d][i])/step**4
    a,b,c,x,y,z,mN2=map(second,range(7))
    B=[a,b,c,(x-a-b)/2,(y-a-c)/2,(z-b-c)/2]
    inferred_lam=mN2/(mass**2*inverse(B)[1].sqrt())
    def pair(i,j):
        u,v=dirs[i],dirs[j]
        return sum(u[k]*v[l]*mat(B)[k][l] for k in range(3) for l in range(3))
    area=[[pair(i,i)*pair(j,j)-pair(i,j)**2 for j in range(6)] for i in range(6)]
    measured=[[(fourth(0,i)-fourth(j,i))/(2*amp*rows[0][i]) for j in centers[1:]] for i in range(6)]
    # Fit from one transverse entry. Withhold 35 entries and six simultaneous loads.
    ratio=measured[0][1]/area[0][1]
    silence=max(abs(measured[i][i]) for i in range(6))
    miss=max(abs(measured[i][j]-ratio*area[i][j]) for i in range(6) for j in range(6))
    test=max(abs(row[-1]-sum(a*b for a,b in zip(row,mix))) for row in measured)
    return ratio,inferred_lam,silence,miss,test

def trajectories():
    print('Finite autonomous pulses. All figures from simulated fields.')
    print(' copies  width     kappa       Lambda     diagonal    array       held-out     constraint')
    passive={}
    for n in (1,2):
        prev=None
        for width in dec('4e-6 2e-6 1e-6'):
            rows,centers,h,d,error,slow=simulate(width,n)
            k,scale,sil,miss,test=infer(rows,centers,h,d)
            print(f'{n:5}  {width:.0E}  {k:.8f}  {scale:.8f}   {sil:.2E}     {miss:.2E}     {test:.2E}    {error:.1E}')
            if n==1:passive[width]={i:v for i,v in rows.items() if i<=0}
            else:assert {i:v for i,v in rows.items() if i<=0}==passive[width]
            assert slow>D('1.4') and abs(k-kap/n)<D('.002') and abs(scale-lam)<D('1e-10')
            assert error<D('1e-20') and max(sil,miss,test)<D('.012')
            err=max(abs(k-kap/n),sil,miss,test)
            if prev is not None:assert D('1.8')<prev/err<D('2.2')
            prev=err


def late():
    width=D('.01')
    print('Raw wave v=(1,0,1) after seven finite pulses, at r=0.5.')
    prev=None
    for steps in (24,48):
        values=[]
        for n in (1,2):
            state=start()
            for _ in range(50*steps):
                state=advance(state,width/steps,width,n)
            assert rhs(state,width,n,True)[0]<D('1e-11')
            values.append(state[16])
        if prev:
            assert max(abs(a-b) for a,b in zip(prev,values))<D('2e-10')
        assert D('9.8e-5')<values[1]-values[0]<D('9.9e-5')
        print(f'grid {steps}, one sector {values[0]:.11f}, two {values[1]:.11f}, gap {values[1]-values[0]:.10f}')
        prev=values

def rank(rows):
    pivot={}
    for raw in rows:
        a={k:Rat(v) for k,v in raw.items() if v}
        while a:
            j=min(a)
            if j not in pivot:
                pivot[j]={k:x/a[j] for k,x in a.items()}
                break
            x=a[j]
            for k,v in pivot[j].items():
                value=a.get(k,0)-x*v
                if value:a[k]=value
                else:a.pop(k,None)
    return len(pivot)

def nullity():
    # Independent tokens for symmetric tensors of rank t on six coordinates.
    dy=list(cwr(range(3),2))
    for k,target in ((2,6),(3,1),(4,0)):
        rows=[]
        for tail in cwr(range(6),k-2):
            # Coefficients of T[uu^T,uu^T,remaining basis elements].
            table={}
            for i,x in enumerate(dy):
                for j,y in enumerate(dy):
                    row=table.setdefault(tuple(sorted(x+y)),{})
                    index=tuple(sorted((i,j)+tail))
                    row[index]=row.get(index,0)+1
            rows.extend(table.values())
        size=comb(k+5,k)
        r=rank(rows)
        assert size-r==target
        print('Order %d, %d symmetric components, rank %d, kernel %d'%(k,size,r,size-r))
    assert rank([{(k,l):i**k*j**l for k in range(5) for l in range(5-k)}
                 for i in range(5) for j in range(5-i)])==15
    assert rank([{i:x[a]*x[b] for i,(a,b) in enumerate(dy)} for x in dirs[:6]])==6
    print('Fifteen quartic evaluations and six dyads are independent.')

def area():
    rng=Random(120001)
    def zeroed(M,x,y):
        i,j,k=x
        a,b,c=y
        return [M[0]+i*i+a*a,M[1]+j*j+b*b,M[2]+k*k+c*c,
                M[3]+i*j+a*b,M[4]+i*k+a*c,M[5]+j*k+b*c]
    def potential(M,A,c):
        a,b,d,e,f,g=M
        det=a*b*d+2*e*f*g-a*g*g-b*f*f-d*e*e
        adj=[b*d-g*g,a*d-f*f,a*b-e*e,f*g-d*e,e*g-b*f,e*f-a*g]
        return trace(prod(mat(A),mat(adj)))+c*det
    def dot(a,b):return sum(x*y for x,y in zip(a,b))
    def vec(n):return [rng.randint(-6,6) for _ in range(n)]
    zero3=[0]*3
    for _ in range(200):
        X,A,c=vec(6),vec(6),vec(1)[0]
        v,w=vec(3),vec(3)
        t=[v[(i+1)%3]*w[(i+2)%3]-w[(i+1)%3]*v[(i+2)%3] for i in range(3)]
        mixed=sum(a*potential(zeroed(X,u,k),A,c) for a,u,k in
             ((1,v,w),(-1,v,zero3),(-1,zero3,w),(1,zero3,zero3)))
        assert mixed==dot(t,[dot(t,r) for r in mat([a+c*x for a,x in zip(A,X)])])
        assert dot(t,t)==dot(v,v)*dot(w,w)-dot(v,w)**2
        assert potential(zeroed(X,v,v),A,c)+potential(X,A,c)==2*potential(zeroed(X,v,zero3),A,c)
    print('200 exact cofactor, cubic, transverse-area and same-direction identities passed.')

if __name__=='__main__':
    nullity()
    area()
    trajectories()
    late()
