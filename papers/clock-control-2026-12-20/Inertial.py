"""Checks for Inertial.md. Exact launch and Hessian tests, then a finite run."""
from fractions import Fraction as F
from math import sqrt


def launch():
    # Pull back a velocity law by y1=x1+x0^2/2. The common acceleration
    # in the x coordinates is (0,-q0^2), even for a nonquadratic clock.
    for k in (F(0),F(1,8)):
        for t in (F(-3,4),F(0),F(1,3)):
            for a in (F(1),F(2)):
                for b in (F(1,4),F(-1,3),F(0)):
                    q1=b-t*a
                    def energy(x,z):
                        return (-a*a+(z+x*a)**2)/2+k*(z+x*a)**4/a**2
                    assert energy(t,q1)==energy(0,b)<0
                    p1=b+4*k*b**3/a**2
                    h11=1+12*k*b*b/a**2
                    h01=-8*k*b**3/a**3+t*h11
                    dp0=-8*k*b**3/a**2+p1+t*a*h11
                    dp1=a*h11
                    assert a*dp0-a*p1==a*a*h01 and a*dp1==a*a*h11
                    assert (dp1*a)/h11==a*a
        def p(v):
            return -1-2*k*v**4,v+4*k*v**3
        s=F(1,2)
        defect=tuple((i+j)/2-h for i,j,h in zip(p(s),p(-s),p(F(0))))
        assert defect==(-2*k*s**4,0)
        print(f"Shared affine acceleration, k={k}. Split defect ({defect[0]}, {defect[1]}).")
        # At a=(1,0) the Hessian is diag(-1,1). Compare a weak
        # q=(1,1/2) capture against the candidate momentum H(a)q.
        predicted = (-1-p(s)[0],s-p(s)[1])
        for h in (F(1,4),F(1,8),F(1,16)):
            shifted=p(h*s/(1+h))
            residual=tuple(((1+h)*x-y)/h-z for x,y,z in zip(shifted,p(F(0)),p(s)))
            err=(residual[0]-predicted[0],residual[1]-predicted[1])
            assert err==(-2*k*s**4*h**3/(1+h)**3,4*k*s**3*h**2/(1+h)**2)
        print(f"Weak capture limit ({predicted[0]}, {predicted[1]}).")


def graph(s,r,early):
    # Units d=1. s is speed, r=sqrt(1-s^2). All data are rational.
    assert s*s+r*r==1
    b,g=F(5,13),F(13,12)
    assert g*g*(1-b*b)==1 and b!=s
    nodes=[]
    edges=[]
    def event(t,x):
        nodes.append((F(t),F(x),F(t)))
        return len(nodes)-1
    def fixed(t,x):
        return (F(t),F(x),F(t))
    def endpoint(i):
        return nodes[i] if isinstance(i,int) else i
    def connect(a,c,m,clock=False):
        edges.append((a,c,m,clock))
    cin,cout=fixed(-1,0),fixed(4,0)
    if early:
        start,finish=event(0,0),event(3,0)
    else:
        start,finish=event(1,0),event(2,0)
    connect(cin,start,F(1))
    connect(finish,cout,F(1))
    for sign in (1,-1):
        left,right=fixed(0,sign*2*s),fixed(3,sign*2*s)
        if early:
            a,c=event(1,sign*s),event(2,sign*s)
            connect(start,a,r/2)
            connect(left,a,r/2)
            connect(a,c,F(1))
            connect(c,right,r/2)
            connect(c,finish,r/2)
        else:
            connect(start,right,r/2)
            connect(left,finish,r/2)
    for i,(t,x,_) in enumerate(nodes):
        connect(fixed(t-F(1,4),x-b/4),i,F(2),True)
        connect(i,fixed(t+F(1,4),x+b/4),F(2),True)
    n=3*len(nodes)
    H=[[F(0)]*n for _ in range(n)]
    dm=[F(0)]*len(nodes)
    balance=[F(0)]*n
    def outer(vec,w):
        for j,x in vec:
            for k,y in vec:
                H[j][k]+=w*x*y
    for a,c,m,clock in edges:
        t,x,_=endpoint(a)
        T,X,_=endpoint(c)
        dt=T-t
        v=(X-x)/dt
        z=g if clock else (F(1) if v==0 else 1/r)
        assert dt>0 and z*z*(1-v*v)==1
        moving=[(i,d) for i,d in ((a,-1),(c,1)) if isinstance(i,int)]
        for i,d in moving:
            balance[3*i]-=d*m*z
            balance[3*i+1]+=d*m*z*v
            if not clock:
                dm[i]+=d*m
        def variation(vals):
            return [(3*i+j,d*h) for i,d in moving for j,h in enumerate(vals)]
        outer(variation((-v,1)),m*z**3/dt)
        if clock:
            outer(variation((-g*g,g*g*v,1)),g/dt)
    assert not any(balance)
    assert all(abs(x)==1-r for x in dm)
    # Exact positive pivots. Solve for the first displacement.
    a=[row+[F(i==j) for j in range(n)] for i,row in enumerate(H)]
    for k in range(n):
        assert a[k][k]>0
        a[k]=[x/a[k][k] for x in a[k]]
        for i in range(n):
            if i!=k and a[i][k]:
                a[i]=[x-a[i][k]*y for x,y in zip(a[i],a[k])]
    inv=[row[n:] for row in a]
    grad=[d*nodes[i][2]**2/2 if j==2 else F(0)
          for i,d in enumerate(dm) for j in range(3)]
    def apply(matrix,vec):
        return [sum(x*y for x,y in zip(row,vec)) for row in matrix]
    first=[-x for x in apply(inv,grad)]
    assert apply(H,first)==[-x for x in grad]
    slope=sum(d*nodes[i][2]**3/6 for i,d in enumerate(dm))
    assert any(first)
    # Fully solve the deformed boundary-value problem in floating point.
    base=[float(x) for pt in nodes for x in pt]
    inverse=[[float(a) for a in row] for row in inv]
    def actual(w,e):
        def point(i):
            if isinstance(i,int):
                return w[3*i:3*i+3]
            return tuple(map(float,i))
        loss=0.
        residual=[0.]*n
        for a,c,m,clock in edges:
            t,x,y=point(a)
            T,X,Y=point(c)
            dt=T-t
            assert dt>abs(X-x)
            tau=sqrt(dt*dt-(X-x)**2)
            j=(Y-y)/tau-float(g) if clock else 0.
            loss+=(-float(m)+.5*j*j)*tau
            mass=float(m)+float(g)*j+.5*j*j
            assert mass>0
            for i,d in ((a,-1),(c,1)):
                if isinstance(i,int):
                    residual[3*i]-=d*mass*dt/tau
                    residual[3*i+1]+=d*mass*(X-x)/tau
                    residual[3*i+2]+=d*j
        for i,D in enumerate(dm):
            theta=w[3*i+2]
            loss+=e*float(D)*theta**3/6
            residual[3*i+2]+=e*float(D)*theta**2/2
        return loss,residual
    def solve(e):
        w=base.copy()
        for _ in range(32):
            loss,res=actual(w,e)
            if max(map(abs,res))<2e-12:
                return loss,w
            w=[x-y for x,y in zip(w,apply(inverse,res))]
        raise ArithmeticError("vertex residual")
    values=[]
    for e in (1/2048,1/4096):
        plus,p=solve(e)
        minus,m=solve(-e)
        slope1=(plus-minus)/(2*e)
        assert max(abs((x-y)/(2*e)-float(z)) for x,y,z in zip(p,m,first))<1e-4
        assert abs(float(slope)-slope1)<1e-5
        values.append(slope1)
    return slope,values


def runs():
    responses=[]
    for s,r in [(F(3,5),F(4,5)),(F(4,5),F(3,5))]:
        a,p=graph(s,r,True)
        b,m=graph(s,r,False)
        assert a-b==r-1
        responses.append((a-b)/s**2)
        print(f"Speed {s}, 18 and 6 positive pivots. Early minus late = {a-b}.")
        print(f"Normalized slope {responses[-1]}. Finite runs at 1/2048 and 1/4096:",
              *(f"{(x-y)/float(s*s):.8f}" for x,y in zip(p,m)))
    assert responses[0]-responses[1]==F(5,72)
    print("Exact difference of normalized responses = 5/72.")
    print("Stationary action calculations, no observed data.")


if __name__=="__main__":
    launch()
    runs()
