"""R73 local momentum audit. Run with python-flint, no random data."""
from flint import arb as A, ctx
ctx.prec = 288
Z, I = A(0), A(1)
N, h, v, u = 64, I/64, A(6), A(3)/20
labels = (1,0,-1,-2)

def sc(q,x):
    if not q: return x,I
    if q == 1: return x.sin(),x.cos()
    a=A(-q).sqrt()
    return (a*x).sinh()/a,(a*x).cosh()

def init(b,extra=False,amp=I):
    phi=[Z]*N
    phi[b+1]=amp*h
    if extra: phi[b+2]=3*amp*h
    return phi

def total(u,f,p,l):
    return sum((p[i]*(u[(i+1)%N]-u[i-1])+l[i]*(f[(i+1)%N]-f[i-1]))/2
               for i in range(N))

def embedded(q,u,f,p,l):
    s,c=zip(*(sc(q,x) for x in u))
    x=[(a*t.cos(),a*t.sin(),b) for a,b,t in zip(s,c,f)]
    y=[(v*b*t.cos()-w/a*t.sin(),v*b*t.sin()+w/a*t.cos(),-q*a*v)
       for a,b,t,v,w in zip(s,c,f,p,l)]
    M=Z
    for i in range(N):
        d=sub(x[(i+1)%N],x[i-1])
        M+=(d[0]*y[i][0]+d[1]*y[i][1]+(d[2]*y[i][2]/q if q else Z))/2
    return M

def old_diamonds(q,x,f,p,l,z):
    # Second scheduled kick and drift of the original R72 field.
    B,r=65*z,z/(65+I/2)
    s,c=zip(*(sc(q,t) for t in x))
    d=[f[(i+1)%N]-f[i] for i in range(N)]
    a=[1-t.cos() for t in d]
    g=[s[i]*s[(i+1)%N]*d[i].sin() for i in range(N)]
    P,L=[],[]
    for i in range(N):
        j=(i+1)%N
        assert B*((x[i]-x[j])*(x[i]-x[j])/2+s[i]*s[j]*a[i])<1
        P.append(p[i]-B*(2*x[i]-x[j]-x[i-1]+c[i]*(s[j]*a[i]+s[i-1]*a[i-1])))
        L.append(l[i]+B*(g[i]-g[i-1]))
    X,F=[],[]
    for t,b,k,w in zip(x,f,P,L):
        mid=t+r*k/2
        assert A(".1")<mid<A("1.55") and r*k**2/4<1
        s1,c1=sc(q,mid)
        assert r*w*w/(2*s1**2)<1
        J=k+r*w*w*c1/s1**3
        assert r*J**2/4<1
        X.append(mid+r*J/2)
        F.append(b+r*w/s1**2)
    # Diamond with bottom vertex i=0, comparing gravitational paths.
    def point(t,b):
        s1,c1=sc(q,t)
        return (s1*b.cos(),s1*b.sin(),c1)
    def sq(x,y):
        a,b,c=sub(x,y)
        return a*a+b*b+(c*c/q if q else Z)
    S,A1,A2,Y=point(u,Z),point(x[-1],f[-1]),point(x[1],f[1]),point(X[0],F[0])
    t0,t1=64+I/2,65+I/2
    err=(t0*(sq(S,A1)-sq(S,A2))+t1*(sq(Y,A1)-sq(Y,A2)))/2
    m=add(A1,A2)
    J=(t0*perp(S,m)-t1*perp(m,Y))/2
    assert err < A("-1.6e-6") and J>A(".00036")
    return err,J

def split(q,extra=True,z=I):
    s,c=sc(q,u)
    f=init(1,extra)
    B=z/(2*h)
    r=z*h/(I+h/2)
    d=[f[(i+1)%N]-f[i] for i in range(N)]
    p=[v-B*s*c*(2-d[i].cos()-d[i-1].cos()) for i in range(N)]
    l=[B*s**2*(d[i].sin()-d[i-1].sin()) for i in range(N)]
    assert abs(sum(l))<A("1e-35")
    assert all(B*s**2*(1-x.cos())<1 for x in d)
    assert all(r*x**2/4<1 for x in p)
    mk=total([u]*N,f,p,l)
    if extra:
        assert abs(mk-2*B*s**2*h*(2*h).sin()*(1-h.cos()))<A("1e-35")
    w=[u+r*x/2 for x in p]
    ss,cc=zip(*(sc(q,x) for x in w))
    assert all(r*x**2/(2*a**2)<1 for x,a in zip(l,ss))
    phi=[f[i]+r*l[i]/ss[i]**2 for i in range(N)]
    j=[p[i]+r*l[i]**2*cc[i]/ss[i]**3 for i in range(N)]
    xx=[w[i]+r*j[i]/2 for i in range(N)]
    assert all(r*x**2/4<1 for x in j)
    assert all(A(".1")<x<A("1.55") for x in w+xx)
    md=total(xx,phi,j,l)
    if extra: assert mk>A("8e-8") and A("1.1e-7")<md<A("1.2e-7")
    else: assert abs(mk)+abs(md)<A('1e-60')
    assert abs(embedded(q,[u]*N,f,p,l))<A("1e-35")
    ma=embedded(q,xx,phi,j,l)
    if extra: assert A("2.3e-8")<ma<A("3.3e-8")
    return mk,md,ma,*old_diamonds(q,xx,phi,j,l,z)

def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def mul(s,a): return tuple(s*x for x in a)
def perp(a,b): return a[0]*b[1]-a[1]*b[0]

def repair(q,b,extra=False,amp=I):
    def dot(a,b):
        t=a[0]*b[0]+a[1]*b[1]
        return t+a[2]*b[2]/q if q else t
    def sq(a): return dot(a,a)
    def d2(a,b): return sq(sub(a,b))
    def edges(x): return [d2(x[i],x[(i+1)%N]) for i in range(N)]
    s,c=sc(q,u)
    f=init(b,extra,amp)
    x=[(s*a.cos(),s*a.sin(),c) for a in f]
    p=[mul(v,(c*a.cos(),c*a.sin(),-q*s)) for a in f]
    e=edges(x)
    sig=[-(v*c/(4*s)+I/8)*d for d in e]
    discr,energy,resid,charge=I,A(2),Z,Z
    def check(x,p,sig,C):
        e=edges(x)
        m=[dot(p[i],sub(x[(i+1)%N],x[i-1]))/2+C*(e[i]-e[i-1])
           for i in range(N)]
        errs=[sig[i]-sig[i-1]-m[i] for i in range(N)]
        return max(abs(t).abs_upper() for t in errs+[sum(m)])
    resid=check(x,p,sig,-I/8)
    history=[]
    for n in range(16):
        B=(64+n)*(I/2 if n==0 else I)
        r=1/(A(64+n)+I/2)
        X,P=[],[]
        for i in range(N):
            a=mul(I/2,add(x[i-1],x[(i+1)%N]))
            y=add(x[i],mul(r,add(p[i],mul(2*B,sub(a,x[i])))))
            if q:
                d=q*sq(a)
                beta=q*dot(a,y)
                err=q*sq(y)-1
                D=beta**2-d*err
                assert d>0 and beta>0 and D>0
                discr=min(discr,D.abs_lower())
                y=sub(y,mul(err/(beta+D.sqrt()),a))
                assert abs(q*sq(y)-1)<A('1e-39')
                if q<0: assert y[2]>0
            X.append(y)
            P.append(mul(1/r,sub(y,x[i])))
        E=[(d2(X[i],x[(i+1)%N])+d2(x[i],X[(i+1)%N]))/(4*r) for i in range(N)]
        assert all(t>0 for t in E)
        energy=min(energy,min(t.abs_lower() for t in E))
        sig=[a+t for a,t in zip(sig,E)]
        x,p=X,P
        charge=max(charge,abs(sum(perp(a,t) for a,t in zip(x,p))).abs_lower())
        resid=max(resid,check(x,p,sig,1/(4*r)))
        history.append((x[0][1],sig[0]))
    assert resid<A("1e-36")
    if amp>0:
        assert all(abs(y)<A("1e-38") for y,t in history[:b])
        assert history[b][0]>0
    return discr,energy,resid,charge,history


def parity(q):
    # Single staggered lattice n+i even. The quantities H are scaled log lengths.
    def dot(a,b):
        t=a[0]*b[0]+a[1]*b[1]
        return t+a[2]*b[2]/q if q else t
    def d2(a,b):
        y=sub(a,b)
        return dot(y,y)
    def point(radius,phi):
        s,c=sc(q,radius)
        return (s*phi.cos(),s*phi.sin(),c)
    def charges(x,y,t):
        return [t/2*sum(x[i][a]*y[(i+j)%N][b]-x[i][b]*y[(i+j)%N][a]
                        for i in x for j in (-1,1))
                for a,b in ((0,1),(1,2),(2,0))]
    x={i:point(u,Z) for i in range(0,N,2)}
    y={i:point(u+v/(64+I/2),h if i==15 else Z) for i in range(1,N,2)}
    H={i:(64+I/2)*d2(x[i-1],y[i])/2 for i in y}
    J=charges(x,y,64+I/2)
    assert J[0]>0
    jd=gd=Z
    for n in range(1,16):
        tm,tp=64+n-I/2,64+n+I/2
        z={}
        K={}
        for i,S in x.items():
            l,r=(i-1)%N,(i+1)%N
            L,R=y[l],y[r]
            m=mul(I/2,add(L,R))
            w=sub(mul((tm+tp)/tp,m),mul(tm/tp,S))
            if q:
                d=q*dot(m,m)
                beta=q*dot(m,w)
                err=q*dot(w,w)-1
                D=beta**2-d*err
                assert d>0 and beta>0 and D>0
                w=sub(w,mul(err/(beta+D.sqrt()),m))
                assert abs(q*dot(w,w)-1)<A('1e-50')
                if q<0: assert w[2]>0
            z[i]=w
            left=H[l]+tp*d2(L,w)/2
            right=H[r]+tp*d2(R,w)/2
            K[i]=left
            gd=max(gd,abs(left-right).abs_upper())
            for a,b in ((0,1),(1,2),(2,0)):
                dj=tp*(m[a]*w[b]-m[b]*w[a])-tm*(S[a]*m[b]-S[b]*m[a])
                jd=max(jd,abs(dj).abs_upper())
        Jn=charges(y,z,tp)
        jd=max(jd,max(abs(a-b).abs_upper() for a,b in zip(J,Jn)))
        x,y,H=y,z,K
    assert gd<A("1e-45") and jd<A("1e-45")
    assert y[0][1]>0
    print("q=%2d  initial J12 %.8g  max all-charge defect %.3g  max path defect %.3g  H16[0] %.9g"%
          (q,float(J[0]),float(jd),float(gd),float(H[0])))

def main():
    print("R72 actual split. b=1, increments h,2h,-3h. Integrated momentum at t=1 is zero.")
    for q in labels:
        mk,md,ma,err,J=split(q)
        split(q,True,I.union(I+I/2**136))
        split(q,False)
        print("q=%2d  after kick %.10g   after complete step %.10g   embedded %.10g"%(q,float(mk),float(md),float(ma)))
        print("      Old diamond H mismatch %.10g    J12 mismatch %.10g"%(float(err),float(J)))
    print("All complete steps strictly within (1.1e-7,1.2e-7) also for the full z band.")
    print("Symmetric control h,-h has |kick|+|step| below 1e-60.")
    print("Projection repair. 16 steps, v=6. Minima and maxima over 15 distances and both profiles.")
    for q in labels:
        rows=[repair(q,b,e) for b in range(1,16) for e in (False,True)]
        d,E,R,J,H=zip(*rows)
        assert min(d)>A(".99") and min(E)>A(".225")
        if q: assert max(J)>A("1e-6")
        print("q=%2d  min(1,D) %.6g  min E %.6g  max defect %.3g  max |on-site charge| (lower) %.6g"%
              (q,float(min(d)),float(min(E)),float(max(R)),float(max(J))))
        print("       b=1,15 first transverse component %.10g, %.10g"%(float(H[0][1][0]),float(H[-1][15][0])))

    print("Staggered launch. n=1 single turn h at i=15, v=6.")
    for q in labels: parity(q)

if __name__=="__main__": main()
