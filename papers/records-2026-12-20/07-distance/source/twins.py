"""Two 64-label families. Only Gram values from overlap measurements
enter the reconstruction. Coordinates parametrize the preparations.
No geodesic distances are supplied to the reconstruction."""
import csv,math,itertools
import numpy as np


def direct(v):
    # Veronese embedding of a direction into traceless symmetric 3x3 matrices
    x,y,z=v
    return np.array([(x*x+y*y-2*z*z)/2,math.sqrt(3)*(x*x-y*y)/2,
                     math.sqrt(3)*x*y,math.sqrt(3)*x*z,math.sqrt(3)*y*z])

def walsh(n):
    return np.array([[(-1.)**((i&j).bit_count()) for j in range(n)] for i in range(n)])/math.sqrt(n)

W=walsh(8)
def distribution(x,world):
    r=np.linalg.norm(x)
    visible=np.array([1.])
    for xi in x:
        visible=np.kron(visible,np.sqrt((1.+np.array([1.,-1.])*math.sin(xi))/2))
    if world=="visible":return visible
    n=direct(x/r) if r else direct([1.,0.,0.])
    if world=="plus":n=direct([1.,0.,0.])
    z=r*r/4
    hidden=W@np.r_[math.cos(z),math.sin(z)*n,0.,0.]
    assert min(hidden)>0 and abs(hidden@hidden-1)<1.e-12
    return np.kron(visible,hidden)

def design():
    for i in range(3):
        for s in (1.,-1.):yield s*np.eye(3)[i],1/15
    for u in itertools.product((-1.,1.),repeat=3):
        yield np.array(u)/math.sqrt(3),3/40

def overlaps(points,world):
    psi=np.stack([distribution(x,world) for x in points])
    # B=positive sqrt of echo probability for the chosen real-positive lift.
    return np.sqrt((psi@psi.T)**2)

def compare(t,world):
    directions,masses=zip(*design())
    w=np.array(masses)
    grid=[np.zeros(3)]+[t*u for u in directions]
    vis=overlaps(grid,"visible")
    full=overlaps(grid,world)
    loss=4*(vis-full)/t**4
    a=w@loss[0,1:]
    pair=w@loss[1:,1:]@w
    return a,a-pair/2,24*a-27*pair

def stencil(t):
    # 19 samples, central finite differences for a 3D chart.
    basis=np.eye(3)
    points=[np.zeros(3)]
    for v in basis:points.extend([t*v,-t*v])
    first=np.zeros((3,19))
    second=np.zeros((3,3,19))
    for i in range(3):
        first[i,1+2*i:3+2*i]=[.5,-.5]
        second[i,i,0]=-2
        second[i,i,1+2*i:3+2*i]=1
        for j in range(i):
            for s,q in itertools.product((1.,-1.),repeat=2):
                second[i,j,len(points)]=second[j,i,len(points)]=s*q/4
                points.append(t*(s*basis[i]+q*basis[j]))
    return points,np.vstack((first/t,second.reshape(9,19)/t**2))


def jets(gram,coef):
    # Tangent projection and Gauss equation on the embedding 2*sqrt(p).
    D=4*coef@gram@coef.T
    g=D[:3,:3]
    ig=np.linalg.inv(g)
    B=(D[3:,3:]-D[3:,:3]@ig@D[:3,3:]).reshape((3,)*4)
    j=(np.einsum('ij,kl,ijkl',ig,ig,B)-np.einsum('ik,jl,ijkl',ig,ig,B))/2
    return g,j

def length(t):
    return (t*math.sqrt(1+t*t)+math.asinh(t))/2

nodes,weights=np.polynomial.legendre.leggauss(48)
def area(fixed,world):
    # Independently compute area at the same proper volume from polar metrics.
    def R2(r):return r*r+(12*np.sin(r*r/4)**2 if world=="minus" else 0)
    lo,hi=0.,fixed
    for _ in range(62):
        r=(lo+hi)/2
        s=r*(1+nodes)/2
        volper4pi=r/2*(weights@(R2(s)*np.sqrt(1+s*s)))
        if volper4pi>fixed**3/3:hi=r
        else:lo=r
    return 15*(fixed*fixed-R2((lo+hi)/2))/fixed**4


if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    data=[]
    rng=np.random.default_rng(97)
    mismatch=[]
    for _ in range(1000):
        u=rng.normal(size=3); u/=np.linalg.norm(u)
        x=rng.uniform(0,.9)*u
        mismatch.append(abs(overlaps([np.zeros(3),x],"plus")[0,1]-overlaps([np.zeros(3),x],"minus")[0,1]))
        v=rng.normal(size=3); v/=np.linalg.norm(v)
        assert abs(direct(u)@direct(v)-(1.5*(u@v)**2-.5))<2.e-15
    assert max(mismatch)<2.e-15
    print("largest centre affinity mismatch across 1000 pairs",max(mismatch))
    for t in [.4,.2,.1,.05,.025,.0125]:
        pts,c=stencil(t)
        for world,truth in [("plus",3.),("minus",-3.75)]:
            gram=overlaps(pts,world)
            g,j=jets(gram,c)
            a,m,jd=compare(t,world)
            ja=area(t,world)
            print(world,t,'Gram',round(j,7),'separate',round(a,7),'pooled',round(m,7),'design',round(jd,7),'area',round(ja,7))
            if t<=.025:
                assert abs(j-truth)<.005 and abs(jd-truth)<.005 and abs(ja-truth)<.006
            data.append(dict(step=t,world=world,length=length(t),truth=truth,gram=j,
                g_error=np.linalg.norm(g-np.eye(3)),a=a,m=m,design=jd,area=ja))
            if t==.05:
                with open(world+"-overlap.csv","w",newline="") as f:
                    w=csv.writer(f)
                    w.writerow(["x","y","z"]+["B"+str(i) for i in range(19)])
                    for x,row in zip(pts,gram):w.writerow([*x,*row])
    with open("twins.csv","w",newline="") as f:
        w=csv.DictWriter(f,list(data[0]))
        w.writeheader()
        w.writerows(data)
    print("PASS  Two reconstructions from affinities and an independent fixed-volume check.")
