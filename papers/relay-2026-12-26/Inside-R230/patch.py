"""Four marked points of a single analytic experiment, using rational event jets."""
from law import (Q, Jet, I, J, M, mm, lift, trace, waves, determinant, series, det,
                 sign, T, X, Y, Z, curvature, evolve, product, invert)
from response import (invariants, block, project, keys, name)
from itertools import combinations_with_replacement


spatial=list(combinations_with_replacement(J,2))

def prepare(label,scale=Q(1)):
    # Nodes x_j. This local x denotes x-x_j. f has jet x at all nodes.
    x,y,z=X,Y,Z
    K=lift([[1+2*y-z,3*z,2*y],[3*z,2-x+z,x],[2*y,x,3+x-2*y]])
    assert trace(K)==Jet(6)
    assert all(not sum(K[i][j].d(i) for i in J) for j in J)
    phases=[sum(l*w for l,w in zip(k,(x,y,z))) for k in waves]
    if label:phases[0]+=scale*X*(X,Y,Z,-X)[label-1]
    grad2=sum(phi.d(i)*phi.d(i) for phi in phases for i in J)*Q(1,4)
    v2=23-trace(mm(K,K))+Q(9,4)-grad2
    v=series(v2*Q(1,9),Q(1,2),3)*3
    assert (v*v-v2).cut(3)==Jet()
    return K,v,phases,grad2

def rankwaves(v,phases):
    rows=[[1,3]+[0]*3+[v.d(i).val for i in J]+[0]*6,[Q(1,2)]+[0]*13]
    for l,phi in enumerate(phases):
        a=Q(1,2)
        d=a*int(l>=3)
        rows.append([a,d]+[0]*6+[-a*phi.d(i).val*phi.d(j).val for i,j in spatial])
        rows.append([0]*2+[a*phi.d(i).val for i in J]+[d*phi.d(i).val for i in J]
                    +[a*phi.d(i).d(j).val for i,j in spatial])
    return determinant(rows)

def stress(v,phases):
    W=Jet()
    S=M(lambda i,j:Jet())
    for l,phi in enumerate([Jet(),Jet()]+phases):
        a=Q(1,2) if l else Q(1)
        d=Jet(a*int(l>=5)) if l else v
        k2=sum(phi.d(i)*phi.d(i) for i in J)
        lap=sum(phi.d(i).d(i) for i in J)
        A=a+T*d-T*T*(6*d+a*(2+k2))*Q(1,2)
        B=T*T*a*lap*Q(1,2)
        W+=(A*A+B*B).cut(2)
        radial=[A.d(i)-B*phi.d(i) for i in I]
        tangent=[B.d(i)+A*phi.d(i) for i in I]
        for i in J:
            for j in J:
                S[i][j]+=(radial[i]*radial[j]+tangent[i]*tangent[j]).cut(2)
    return W,S

def event(label,scale=Q(1)):
    K,v,phases,grad2=prepare(label,scale)
    W,S=stress(v,phases)
    g=M(lambda i,j:Jet(int(i==j)*sign[i])-2*T*K[i][j])
    for l in range(4):
        u,gam,rm,ric,R,P=curvature(g)
        n=series(-det(g),Q(-1,2),2)
        p=series(n,Q(4,3),2)*Q(5,12)
        iso=((n+2*p+n*W*Q(1,2)+W)*Q(1,2)).cut(2)
        diff=M(lambda i,j:(S[i][j]-iso*g[i][j]-ric[i][j]).cut(2) if i*j else Jet())
        if l==3:break
        assert not any(diff[i][j].tp(m) for i in J for j in J for m in range(l))
        g=M(lambda i,j:g[i][j]-diff[i][j].tp(l)*T*T*Q(2,(l+1)*(l+2)))
    assert not any(diff[i][j] for i in J for j in J)
    assert all(ric[0][i].tp(0)==Jet() for i in J)
    assert ((ric[0][0]-R*Q(1,2)).tp(0)-(36-trace(mm(K,K)))*Q(1,2)).cut(2)==Jet()
    assert ((ric[0][0]-R*Q(1,2)).tp(0)-(Q(13,2)+(grad2-Q(9,4))*Q(1,2)+v*v*Q(1,2))).cut(2)==Jet()
    return g,u,gam,rm,ric,R,P


def joined(label,D,scale):
    # Full Taylor pullback at (x,y,z)=(label*D,0,0) through degree 4.
    # High derivatives can depend on D. The metric through 4 does not.
    def smoothstep(t):
        t2=t*t
        return t2*t2*(35-84*t+70*t2-20*t2*t)
    u=label+X*(1/D)
    blend=[]
    for j in range(5):
        l=Jet(1)
        for i in range(5):
            if i!=j:l=l*(u-i)*Q(1,j-i)
        blend.append(smoothstep(l))
    f=D*sum((u-j)*blend[j] for j in range(5))
    assert f.cut(3)==X
    phase=X+scale*f*((blend[1]-blend[4])*f+blend[2]*Y+blend[3]*Z)
    assert phase==prepare(label,scale)[2][0]
    return f,phase

def check():
    print("Slots",*(name(k) for k in keys))
    stack=[];source=[]
    print("Label, wave minor, curvature Jacobian")
    for j in range(5):
        for d in [Q(1,10000),Q(1,37)]:
            for s in [Q(0),Q(1,11),Q(1)]:joined(j,d,s)
        e=event(j)
        if j==0:
            assert e==evolve()
            same={idx:c.val for idx,c in e[3].items()}
        assert {idx:c.val for idx,c in e[3].items()}==same
        inv=invariants(e)
        assert [v.val for v in inv]==[Q(-3,8),48,Q(-2351,6),Q(30529,192)]
        detI=determinant([[v.d(i).val for i in I] for v in inv])
        K,v,phases,_=prepare(j)
        w=rankwaves(v,phases)
        print(j,w,detI)
        assert w and detI
        # Independent initial kinetic stresses in the coordinate frame.
        kin=M(lambda a,b: Q(39,4) if a==b==0 else Q() if a*b==0 else
            sum(p.d(a).val*p.d(b).val for p in phases)*Q(1,4))
        vals=block(e)
        assert [r[0] for r in vals]==project(kin)
        if j<4:stack+=vals;source+=project(kin)
        else:assert vals==block(event(1,-1))
    print("Same Riemann tensor. R P G Q =",*(v.val for v in inv))
    print("Projected kinetic data",*source)
    d=determinant(stack)
    print("Determinant",d)
    recovered=[sum(v*w for v,w in zip(row,source)) for row in invert(stack)]
    assert d and recovered==[1]+[0]*31
    print("Recovered derivatives",*recovered)
    print("Inverse row sums after column scaling")
    scales=[max(map(abs,col)) for col in zip(*stack)]
    z=invert([[v/s for v,s in zip(row,scales)] for row in stack])
    for key,r in zip(keys,z):
        print(name(key),format(float(sum(map(abs,r))),'.6f'))
    assert 1086455<max(sum(map(abs,r)) for r in z)<1086456

if __name__=='__main__':check()
