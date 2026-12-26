"""R223 numerical and exact witnesses. Synthetic examples only."""
import itertools
import math
import numpy as np
from fractions import Fraction

u=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1.]])
def harmonic(v):
    x,y,z=v
    return [x*(2*x*x-3*y*y-3*z*z),y*(2*y*y-3*z*z-3*x*x),
            z*(2*z*z-3*x*x-3*y*y),x*(y*y-z*z),y*(z*z-x*x),z*(x*x-y*y),x*y*z]

def exact_rank(rows):
    a=[list(map(Fraction,r)) for r in rows]
    k=0
    for j in range(len(rows[0])):
        i=next((i for i in range(k,len(a)) if a[i][j]),None)
        if i is None: continue
        a[i],a[k]=a[k],a[i]
        for i in range(k+1,len(a)):
            f=a[i][j]/a[k][j]
            a[i]=[r-f*t for r,t in zip(a[i],a[k])]
        k+=1
    return k

def product():
    dirs=[(1,0,0),(0,1,0),(0,0,1),(-2,-1,0),(-1,0,-1),(0,-1,-1),(1,1,1)]
    assert not (np.array([3,2,2,1,1,1])@np.array(dirs[:6])).any()
    for count in (6,7):
        assert exact_rank([harmonic(v) for v in dirs[:count]])==count
    for i,k in enumerate(dirs):
        y=np.exp(.3*(u@k))
        found=any(np.linalg.norm(y*y[list(s)]-1)<1e-10 for s in itertools.permutations(range(4)))
        assert found==(i<6)
    t=(4.5+math.sqrt(4.5**2-4))/2
    x,y,z=np.array([t,1/t,1,1]),np.array([1/t,t,1,1]),np.array([1.5,1.5,2/3,2/3])
    assert np.max(abs(x+y-3*z))<1e-12
    assert all(abs(np.prod(r)-1)<1e-12 for r in [x,y,z])
    print("Harmonic ranks 6 and 7 exact. Six product swaps passed, seventh impossible.")
    print("Product 2-to-3 totals match. Angular cold deficit",4*3*2/24)
    h=.3
    a=np.exp([3*h,-h,-h,-h])
    gap=(a-1/a).mean()
    assert abs(gap-2*np.sinh(h)**3)<1e-14
    print('h=0.3 signed tangent imbalance %.9f'%gap)

eta=np.diag([1.,-1.,-1.,-1.])
def lift(p):return np.r_[math.sqrt(1+p@p),p]
def exchange():
    gen=np.random.default_rng(1223)
    rest=np.array([1.,0,0,0])
    w=np.array([0.,1,0,0])
    obs=[]
    for _ in range(50):
        other=lift(gen.normal(size=3))
        v=rest-other
        L=np.eye(4)-2*np.outer(v,v@eta)/(v@eta@v)
        assert np.linalg.norm(L@rest-other)+np.linalg.norm(L@other-rest)<1e-12
        assert np.linalg.norm(L.T@eta@L-eta)<1e-11
        obs.append(L@w)
        # Compare two massive particles exchanging the same transfer, independent masses.
        for mass in (1.,3.7):
            p=np.array([.5,0.,0.])
            U,V=mass*lift(p/mass),mass*lift(-p/mass)
            assert np.linalg.norm(L@U-L@V-L@w)<1e-12
    assert np.linalg.matrix_rank(obs)==4
    print("50 hyperboloid swaps and two masses. Orbit of one exchange spans four dimensions.")

def band(p,extra):
    E=math.sqrt(1+p@p)
    h=math.sqrt(4+p[0]**2)
    return E+extra*h,p/E+extra*np.array([p[0]/h,0,0])
def cycle(extra,n=None):
    pts=[np.array(v) for v in ((0.,0.,0.),(1.,0.,0.),(1.,2.,0.))]
    def D(p,q):
        a,g=band(p,extra)
        b=band(q,extra)[0]
        if n is not None:return n*a+b-(n+1)*band((n*p+q)/(n+1),extra)[0]
        return b-a-g@(q-p)
    return sum(math.log(D(p,q)/D(q,p)) for p,q in zip(pts,pts[1:]+pts[:1]))
def cycles():
    for extra in (0,1):
        vals=[cycle(extra,n) for n in (1,8,64,4096,None)]
        assert abs(vals[0])<1e-12 and abs(vals[-2]-vals[-1])<.001
        assert (abs(vals[-1])<1e-11)==(extra==0)
        print("Cycle log ratios n=1,8,64,4096,limit. Extra",extra,
              ' '.join('%.7f'%(x if abs(x)>1e-10 else 0.) for x in vals))
    # A reconstruction test at two anchors for a tilted spatial metric.
    gen=np.random.default_rng(672)
    for _ in range(64):
        A=gen.normal(size=(3,3))
        G=A@A.T+np.eye(3)
        a,b,p=gen.normal(size=(3,3))
        m=gen.uniform(.5,4)
        def state(x):
            e=math.sqrt(m*m+x@G@x)
            return e,G@x/e
        ea,va=state(a)
        eb,vb=state(b)
        H=(G-np.outer(va,va))/ea
        h=b-a
        D=eb-ea-va@h
        Dp=ea-eb+vb@h
        ell=(va-vb)/Dp+H@h/D
        c=2/Dp-h@H@h/D**2
        q=p-a
        t=1+ell@q
        pred=ea+va@q+(math.sqrt(t*t+c*(q@H@q))-t)/c
        assert abs(pred-state(p)[0])<1e-10
    print("64 held-out two-anchor energies matched within 1e-10.")
if __name__=='__main__':
    product()
    exchange()
    cycles()
