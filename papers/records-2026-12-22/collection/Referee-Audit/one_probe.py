"""Joint metric and optical response. Exact rational arithmetic; no data fit.
Run beside the pinned JointLaw.py with Python 3.10+.
"""
import JointLaw as jl
from itertools import product, combinations
from fractions import Fraction as Q

D, F, RC, S = jl.D, jl.F, jl.RC, jl.S
g=jl.sg
def make(k,h,l,a):
    # Lower indices. First 80 entries of the pair store covariant gradient of
    # curvature in the 20 independent slots per derivative. Last 24 store dF.
    R=jl.gravity_jet(k,h)
    X=[l[i]*a[j]-l[j]*a[i] for i,j in F]
    return [c*x for c in k for x in R]+[c*x for c in l for x in X]
def action(u,r,t):
    # Lie derivative of each covariant tensor index under the r,t generator.
    # Plane rotations r,t spatial. Boost when r=0.
    def read(m,a,b,c,d):
        return jl.rc(u[20*m:20*m+20],a,b,c,d)
    def field(m,a,b):
        return jl.read((a,b),u[80+6*m:86+6*m])
    def L(fn,word):
        return sum((1 if i==r else -g[r]*g[t])*fn(*(word[:p]+((t if i==r else r),)+word[p+1:]))
                   for p,i in enumerate(word) if i in (r,t))
    return ([L(read,(m,*F[i],*F[j])) for m in D for i,j in RC]+
            [L(field,(m,*slot)) for m in D for slot in F])
def sparse(u):return {j:x for j,x in enumerate(u) if x}
def span(start,gens):
    # Iterated Lie derivatives of a single tensor. Use *original* generated
    # vectors as the next inputs to keep the entries integral.
    layer=[start]
    piv={}
    profile=[]
    while layer:
        keep=[]
        for u in layer:
            row=sparse(u)
            while row:
                i=min(row); x=row[i]
                if i not in piv:
                    piv[i]={j:Q(y,x) for j,y in row.items()}
                    keep.append(u);break
                for j,b in piv[i].items():
                    v=row.get(j,0)-x*b
                    if v:row[j]=v
                    else:row.pop(j,None)
        if not keep:break
        profile.append(len(piv))
        layer=[action(u,r,t) for u in keep for r,t in gens]
    return list(piv.values()),profile

def equations(basis):
    # k_mu DP_R[Q]^(mu nu) + ell_mu DP_F[X]^(mu nu)
    for v in basis:
        for nu in D:
            row={}
            for ix,val in v.items():
                a,i=divmod(ix,20) if ix<80 else divmod(ix-80,6)
                if ix>=80:i+=20
                j=10*i+S.index(jl.pair(a,nu))
                row[j]=row.get(j,0)+val
            yield row
def compare():
    t=(1,0,0,0); l=(1,0,0,1); a=(0,1,0,0)
    seed=make(t,(1,1),l,a)
    orbit,r=span(seed,F)
    print('Mixed probe. Cumulative ranks by derivative order',r)
    print('Separate ranks in first 80 and last 24 columns',
            len(jl.reduce_rows({j:x for j,x in row.items() if j<80} for row in orbit)),
            len(jl.reduce_rows({j:x for j,x in row.items() if j>=80} for row in orbit)))
    mat=list(equations(orbit))
    gm=list(jl.grows())
    em=[{j+200:x for j,x in row.items()} for row in jl.rows(jl.vec,1)]
    ranks=[len(jl.reduce_rows(eq)) for eq in (gm,em,mat,gm+em,gm+em+mat)]
    print('Row ranks. Original curvature, optical, new joint, old joint, stacked',ranks)
    print('Hessian rank and unknown count',len(jl.reduce_rows(jl.mixed(jl.K,26))),len(jl.K)*26)
    for name,v,gens in [('rotations only',seed,F[3:]),
             ('no optical part',seed[:80]+[0]*24,F),
             ('no curvature part',[0]*80+seed[80:],F),
             ('null metric normal',make(l,(1,1),l,a),F)]:
        o,pr=span(v,gens)
        print(name,pr[-1],'jet dimensions, response rank',len(jl.reduce_rows(equations(o))))
    assert r==[1,7,27,60,73,76]
    assert ranks==[190,54,244,244,244]
    assert len(jl.reduce_rows(jl.mixed(jl.K,26)))==415
    for speed in [Q(1,2),Q(99,100),Q(1),Q(101,100),Q(2)]:
        seed=make(t,(1,1),(speed,0,0,1),a)
        o,pr=span(seed,F)
        rank=len(jl.reduce_rows(equations(o)))
        print('Speed',speed,'tensor span',len(o),'response rank',rank)
        assert (len(o),rank)==((76,244) if speed==1 else (80,250))
    # Check the closure map for derivative-of-F slots. Every symmetric
    # second derivative of a potential is a combination of square directions.
    def symbol(l,a):
        return [c*(l[i]*a[j]-l[j]*a[i]) for c in l for i,j in F]
    H=[symbol(k,jl.unit(4,i)) for k in jl.ks for i in D]
    assert len(jl.reduce_rows(map(sparse,H)))==20
    # A field-selected polarization can conceal the quadratic correction.
    # In the local frame take a purely electric background in the x direction.
    bg=[1,0,0,0,0,0]
    for pol in (jl.unit(4,1),jl.unit(4,2)):
        x=[l[i]*pol[j]-l[j]*pol[i] for i,j in F]
        dq=sum(g[i]*g[j]*bg[b]*x[b] for b,(i,j) in enumerate(F))
        q=sum(g[i]*g[j]*bg[b]**2 for b,(i,j) in enumerate(F))*Q(1,2)
        def raised(z,i,j):return g[i]*g[j]*jl.read((i,j),z)
        # f(q)=q+q^2/4. Rate of change of current under delta H = l tensor x.
        delta=[sum(l[i]*((1+q/2)*raised(x,i,j)+Q(1,2)*dq*raised(bg,i,j)) for i in D) for j in D]
        print('Polarization',pol,'change in invariant',dq,'change in current',list(map(str,delta)))
        assert delta==([0,Q(1,2),0,0] if pol[1] else [0]*4)
if __name__=='__main__':
    compare()
    jl.main()
