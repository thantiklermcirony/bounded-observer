"""R576. Exact return clocks, two hidden states, and a Delaunay control.

Only standard Python is needed. Run from an empty working directory using
python -B clock.py with assertions enabled. No network or input files.
"""
from fractions import Fraction as F
from itertools import product, combinations
from math import comb
from collections import defaultdict


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def add(x,y):
    return tuple(a+b for a,b in zip(x,y))


def sub(x,y):
    return tuple(a-b for a,b in zip(x,y))


def scale(a,x):
    return tuple(a*r for r in x)


def norm(x):
    return dot(x,x)


def eye(n):
    return [[F(i==j) for j in range(n)] for i in range(n)]


def inv(a):
    n=len(a)
    m=[list(row)+r for row,r in zip(a,eye(n))]
    for i in range(n):
        k=next(j for j in range(i,n) if m[j][i])
        m[i],m[k]=m[k],m[i]
        m[i]=scale(F(1)/m[i][i],m[i])
        for j in range(n):
            if j!=i:
                m[j]=sub(m[j],scale(m[j][i],m[i]))
    return [list(row[n:]) for row in m]


def tr(a):
    return list(zip(*a))


def mul(a,b):
    return [[dot(x,y) for y in tr(b)] for x in a]


def diag(v):
    return [list(scale(x,r)) for x,r in zip(v,eye(len(v)))]


def plus(a,b):
    return [list(add(x,y)) for x,y in zip(a,b)]


def dense(n):
    return [[F(0)]*n for _ in range(n)]


zero=(0,0)
basis=((1,0),(0,1),(1,1))
def outgoing(C,m):
    for z,M in C.items():
        for i,row in enumerate(M):
            for j,c in enumerate(row):
                if c:
                    assert c>0 and c==C[scale(-1,z)][j][i]
                    yield i,j,z,c/m[i]


def trans(n,J):
    P=dense(n)
    for i,j,z,p in J:
        P[i][j]+=p
    assert all(sum(row)==1 for row in P)
    return P


def solve_moments(J,P,o,xi):
    # Exact killed-chain recursion for E[T**a * (xi.Z)**b].
    n=len(P)
    h=[i for i in range(n) if i!=o]
    R=inv([[F(i==j)-P[i][j] for j in h] for i in h])
    u={(0,0):[F(1)]*n}
    now={}
    for a,b in [(0,1),(0,2),(0,3),(0,4),(1,0),(1,1),(1,2),(2,0)]:
        rhs=[F(0)]*n
        for i,j,z,p in J:
            for c,d in product(range(a+1),range(b+1)):
                if (c,d)!=(a,b):
                    rhs[i]+=p*comb(a,c)*comb(b,d)*dot(xi,z)**(b-d)*u[c,d][j]
        v=[F(0)]*n
        for i,row in zip(h,R):
            v[i]=dot(row,[rhs[k] for k in h])
        now[a,b]=rhs[o]+dot(P[o],v)
        u[a,b]=v
    assert now[0,1]==now[0,3]==now[1,1]==0
    return now[1,0],now[2,0],now[0,2],now[0,4],now[1,2]


def directional(J,P,m,Y,xi):
    n=len(m)
    pi=[x/sum(m) for x in m]
    D,fourth=[F(0)]*n,F(0)
    for i,j,z,p in J:
        x=dot(xi,add(sub(Y[j],Y[i]),z))
        D[i]+=p*x*x/2
        fourth+=pi[i]*p*x**4/24
    alpha=dot(pi,D)
    assert alpha>0
    A=[]; S=[]; C=[]; B=[]
    for o in range(n):
        t,t2,z2,z4,joint=solve_moments(J,P,o,xi)
        assert t*pi[o]==1 and z2==2*alpha*t
        A.append((joint/2-alpha*t2)/t)
        S.append(z4/(24*t))
        C.append((t2-t)/(2*t))
        B.append(S[-1]-alpha*A[-1]-alpha**2*C[-1])
    assert dot(pi,A)==0 and len(set(B))==1
    assert all(2*(D[i]-alpha)==dot(P[i],A)-A[i] for i in range(n))
    # Separate full-operator Rayleigh perturbation about the constant.
    rhs=[[F(i==j)-P[i][j]+pi[j] for j in range(n)] for i in range(n)]
    g=[x-alpha for x in D]
    phi=[dot(row,g) for row in inv(rhs)]
    assert all(-2*r==v for r,v in zip(phi,A))
    assert B[0]==fourth+dot(pi,[f*x for f,x in zip(phi,g)])
    assert B[0]==dot(pi,[s-alpha**2*c for s,c in zip(S,C)])
    return alpha,A,S,C,B[0],D


def audit(C,m,Y):
    J=list(outgoing(C,m));P=trans(len(m),J)
    for i in range(len(m)):
        inc=[scale(p,add(sub(Y[j],Y[i]),z)) for a,j,z,p in J if a==i]
        assert tuple(map(sum,zip(*inc)))==zero
    data=[directional(J,P,m,Y,xi) for xi in basis+((1,-1),)]
    h=data[0][0]
    assert [e[0] for e in data]==[h,h,2*h,2*h]
    ret=[(x+y)/h for x,y in zip(data[0][1],data[1][1])]
    defect=[(x+y)/h-2 for x,y in zip(data[0][-1],data[1][-1])]
    # Four directions integrate homogeneous quartics exactly on the circle.
    corrected=[sum(e[2][i]/e[0]**2 for e in data)/4-data[0][3][i]
               for i in range(len(m))]
    band=sum(e[4]/e[0]**2 for e in data)/4
    assert all(w==band+a/2 for w,a in zip(corrected,ret))
    assert (not any(defect)) == (not any(ret)) == (len(set(corrected))==1)
    return data,ret,defect,corrected


def bisectors():
    # A square period of side 9. All lengths here are in the coordinate frame.
    pts=[(7,8),(7,6),(3,3),(8,5)]
    C=defaultdict(lambda:dense(4))
    mass=[]
    for i,x in enumerate(pts):
        lines=[]
        for j,y in enumerate(pts):
            for cell in product((-1,0,1),repeat=2):
                z=scale(9,cell); p=add(sub(y,x),z)
                if p!=zero:
                    lines.append((j,z,p,norm(p)))
        corners=set()
        for (_,_,(a,b),u),(_,_,(c,d),v) in combinations(lines,2):
            det=a*d-b*c
            if not det:
                continue
            y=F(d*u-b*v,2*det),F(a*v-c*u,2*det)
            if all(2*dot(p,y)<=k for j,z,p,k in lines):
                assert all(2*abs(val)<=9 for val in y)
                assert sum(2*dot(p,y)==k for j,z,p,k in lines)==2
                corners.add(y)
        assert len(corners)>=3
        volume=F(0)
        for j,z,p,k in lines:
            edge=[y for y in corners if 2*dot(p,y)==k]
            if not edge: continue
            assert len(edge)==2
            # edge difference is a multiple of the rotated p
            delta=sub(*edge)
            c=abs(dot(delta,(-p[1],p[0])))/k
            assert c**2*k==norm(delta)
            C[z][i][j]=c/16
            volume+=c*k/4
        mass.append(volume)
        C[zero][i][i]=volume-sum(sum(M[i]) for M in C.values())
    assert sum(mass)==81
    return dict(C),mass,pts


def mix(C,m,Y,t):
    # a = 3 and b = 1. W acts identically on the two visible sites.
    a,b=3,1
    v=m[a]*t/m[b]
    r=t*(1+v)/(1+t*v)
    s=v*(1-t)/(1+t*v)
    W=eye(4)
    W[a][a],W[a][b]=1-r,r
    W[b][a],W[b][b]=-s,1+s
    assert m[a]*r*(1-r)==m[b]*s*(1+s)
    U=inv(W)
    M=mul(mul(tr(W),diag(m)),W)
    mass=[M[i][i] for i in range(4)]
    assert M==diag(mass) and sum(mass)==sum(m)
    points=mul(U,Y)
    flow={z:mul(mul(tr(W),matrix),W) for z,matrix in C.items()}
    # Coefficientwise similarity on every translation label.
    for z,mat in C.items():
        left=mul(diag([1/x for x in mass]),flow[z])
        right=mul(mul(U,mul(diag([1/x for x in m]),mat)),W)
        assert left==right
    assert min(val for mat in flow.values() for row in mat for val in row)>=0
    return flow,mass,points


def star(f,alter=False):
    C=defaultdict(lambda:dense(5))
    m=[F(1)]
    Y=[zero]
    v1,v2=(F(13,28),F(3,14)) if alter else (F(1,4),F(1,2))
    for axis,frac in zip(basis[:2],(f,1-f)):
        for e,q,r in [(F(1),frac/2,v1),(F(3,4),3*(1-frac)/8,v2)]:
            i=len(m)
            m.append(q/e)
            Y.append(scale(-r,axis))
            for z,k in [(zero,1-r),(axis,r)]:
                C[z][0][i]=C[scale(-1,z)][i][0]=q*k
            C[zero][i][i]=m[i]-q
    C[zero][0][0]=F(1,8)
    return C,m,Y


def star_marginals(C,m):
    # Branch exit hazards determine the full duration distribution.
    # At fixed branch the difference of two independent labels gives Z.
    J=list(outgoing(C,m))
    rates=defaultdict(F)
    endpoints=defaultdict(F)
    paired=defaultdict(F)
    for i,j,z,p in J:
        if i!=0:
            continue
        if not j:
            rates[None]+=p
            endpoints[z]+=p
            continue
        e=sum(b for l,k,w,b in J if l==j and k==0)
        rates[e]+=p
        for l,k,w,b in J:
            if l==j and k==0:
                endpoints[add(z,w)]+=p*b/e
                paired[e,add(z,w)]+=p*b/e
    return rates,endpoints,paired


def main():
    C,m,Y=bisectors()
    base,ret,defect,av=audit(C,m,Y)
    assert not any(ret) and not any(defect) and base[0][0]==F(1,16)
    print("Strict two-dimensional periodic Voronoi control, area 81")
    print("Four ports agree, isotropic adjusted quartic",av[0])
    for t in (F(1,128),F(1,64),F(1,32),F(1,16),F(1,8)):
        data,r,g,w=audit(*mix(C,m,Y,t))
        for orig,new in zip(base,data):
            assert orig[0]==new[0] and orig[4]==new[4]
            for i in (0,2):
                assert all(orig[k][i]==new[k][i] for k in (1,2,3))
        assert all(g) and r[0]==r[2]==0 and r[1]*r[3]<0
        assert w[0]==w[2]==av[0]
        if t==F(1,16):
            print("Trace of mixed return residuals at ports 0,1,2,3")
            print(*r)
            print("Local clock defects as decimals")
            print(*(f"{float(z):.9f}" for z in g))
    print("Five exact changes of basis, identical visible histories and bands")
    plain=star(F(1,2)); skew=star(F(3,4)); bad=star(F(1,2),True)
    marg=[star_marginals(*net[:2]) for net in (plain,skew,bad)]
    assert marg[0][:2]==marg[1][:2]==marg[2][:2]
    assert all(i[2]!=j[2] for i,j in combinations(marg,2))
    assert marg[0][0]=={None:F(1,8),F(1):F(1,2),F(3,4):F(3,8)}
    assert marg[0][1][zero]==F(5,8)
    print("Stars with identical separate return and winding distributions")
    for net in (plain,skew,bad):
        data,r,g,w=audit(*net)
        assert data[0][0]==F(3,64)
        assert bool(any(g))==(net==bad)
        print("Clock condition",not any(g),"port residual",r[0],
              "x,y quartics in units 1/16384",*(v[4]*16384 for v in data[:2]))
    print("Exact checks passed.")


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    main()
