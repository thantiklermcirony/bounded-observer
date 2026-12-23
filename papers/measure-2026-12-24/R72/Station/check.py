"""Delayed launches. A posteriori certificates for every speed from 5.94 to 6.06."""
from flint import arb as A, arb_series as B, ctx
ctx.prec=720
D=128
ctx.cap=D
one=A(1); h=one/64
disk=16
def sc(q,x):
    if q==1:return x.sin_cos()
    if q==0:return x,x*0+1
    a=A(-q).sqrt()
    v=(a*x).exp()
    w=1/v
    return (v-w)/(2*a),(v+w)/2
def hull(x,m=1):
    c=x.coeffs()
    if not c:return A(0)
    r=A(0)
    for y in reversed(c[1:]):r=(r+abs(y))*m
    return c[0]+A(0,r.abs_upper())
def diskbound(x):
    r=A(0)
    for y in reversed(x.coeffs()):r=(r+abs(y))*disk
    return r.abs_upper()/disk
def state(q,blank):
    z=one.union(1+one/2**136)
    row=[]
    for i in range(blank+2):
        row.append((B([A(3)/20]), B([max(0,i-blank)*h]), B([6,A(3)/50]), B([0])))
    trace=[]
    large=A(0)
    gain=[A(1),A(1),A(8),A(2)]
    pad=A(0,'1e-16')
    for n in range(17):
        trace.append(row[0][0])
        t=1+n*h
        factor=z*t/h*(one/2 if n in (0,16) else one)
        r=z*h/(t+h/2)
        bound=[A(0)]*4
        row2=[]
        def get(i):
            if i<0:
                u,f,p,l=row[-i]
                return u,-f,p,-l
            if i>=len(row):
                u,f,p,l=row[-1]
                return u,f+h*(i-len(row)+1),p,l
            return row[i]
        for i in range(len(row)+1):
            u,f,p,l=get(i)
            s,c=sc(q,u)
            du,df=B([0]),B([0])
            xu=hull(u)+pad
            assert xu>A(".14") and xu<A("1.54")
            si,ci=sc(q,xu)
            X,Y,P0,L0=gain
            bp=P0;bl=L0
            for j in (i-1,i+1):
                v,g,_,_=get(j)
                sv,_=sc(q,v)
                ss,cc=(f-g).sin_cos()
                du+=u-v+c*sv*(1-cc)
                df+=s*sv*ss
                ang=hull(f-g)+2*pad
                assert abs(hull(u-v)+2*pad)<A('.025')
                assert abs(ang)<A(".025")
                sj,cj=sc(q,hull(v)+pad)
                bp+=factor*((2+(abs(q*si*sj)+abs(ci*cj))*(2*(ang/2).sin()**2))*X+2*abs(ci*sj*ang.sin())*Y)
                bl+=factor*((abs(ci*sj)+abs(si*cj))*abs(ang.sin())*X+2*abs(si*sj)*Y)
            P=p-factor*du
            L=l-factor*df
            w=u+r/2*P
            a,b=sc(q,w)
            J=P+r*L*L*b/(a*a*a)
            F=f+r*L/(a*a)
            U=w+r/2*J
            for elem in (u,f,p,l,P,L,w,J,F,U):
                assert diskbound(elem)<10
            # Last row's drift is not used.
            assert abs(hull(f)+pad)<1 and abs(hull(P)+pad)<9 and abs(hull(L)+pad)<A('1.2')
            if n==16:continue
            xx=hull(w)+pad
            assert xx>A(".14") and xx<A("1.54")
            aa,bb=sc(q,xx)
            lm=abs(hull(L)+pad)
            bw=X+r*bp/2
            bj=bp+r*(lm**2*(abs(q)/aa**2+3*bb**2/aa**4)*bw+2*lm*abs(bb)*bl/aa**3)
            bf=Y+r*(bl/aa**2+2*lm*abs(bb)*bw/aa**3)
            bu=bw+r*bj/2
            for idx,m in enumerate((bu,bf,bj,bl)):
                if m.abs_upper()>bound[idx]:bound[idx]=m.abs_upper()
                if m.abs_upper()>large:large=m.abs_upper()
            for temp in (bp,bl,bw):
                if temp.abs_upper()>large:large=temp.abs_upper()
            row2.append((U,F,J,L))
        row=row2
        gain=bound
    return trace,large

def short(x):
    c=x.coeffs()
    # On the unit interval the norm of the remaining polynomial
    # is bounded by the sum of its absolute coefficients.
    return c[:12],A(0,sum(map(abs,c[12:])).abs_upper() if len(c)>12 else 0)+A(0,'1e-16')
def ev(pair,w):
    c,err=pair
    r=A(0)
    for a in reversed(c):r=r*w+a
    return r+err
def pulse(x,R):
    if x>=R:return A(0),A(0)
    b=(x/R)**2
    y=16*b*b*(1-b)**2
    dy=64*b*x*(1-b)*(1-2*b)/R**2
    return (y,dy) if x<R else (y.union(A(0)),dy.union(A(0)))
def test(trace,limits,cells=512):
    # Mean value theorem on the polynomial trajectory only.
    # Enlarge the result to account for the actual trajectory.
    R=A(13)/10
    z=one.union(1+one/2**136)
    rows=[(short(x),short(x.derivative()),z/(64+n)*(one/2 if n in (0,16) else one)) for n,x in enumerate(trace)]
    def total(w,dr=False):
        s=A(0)
        for pair,dp,weight in rows:
            x=ev(pair,w)
            s+=weight*(pulse(x,R)[dr]/2-pulse(2*x,R)[dr]*(2 if dr else 1))*(ev(dp,w) if dr else 1)
        return 10**6*s
    error=A(0,'1e-9')
    ends=[total(A(j))+error for j in (-1,0,1)]
    print('  point checks at left, centre and right:',' '.join('%.6f'%float(j) for j in ends))
    if not limits:return ends
    lo,hi=map(A,limits)
    low=high=ends[0]
    for j in range(cells):
        m=one*(2*j+1-cells)/cells
        ran=A(0,1)/cells
        val=total(m)+ran*total(m+ran,True)+error
        if val.lower()<low.lower():low=val
        if val.upper()>high.upper():high=val
        assert val>lo and val<hi,(j,val.lower(),val.upper())
    print('  C x 1e6 enclosed by',limits,' extremes %.4f .. %.4f (rounded)'%(float(low.lower()),float(high.upper())))
    return ends
qs=(1,0,-1,-2)
bands={2:[(377,448),(474,541),(599,663),(761,822)],
       3:[(341,'410.3'),('413.1',479),(505,568),(623,682)]}
tail=2*10**28*one/16**D
assert 10**4*tail*sum(10**(6*i) for i in range(17))<A('1e-20')
print('Taylor degree',D-1,' |xi| <=',disk,' residual < %.4g (rounded)'%float(tail))
out={}
for blank in (2,3,4):
    for idx,q in enumerate(qs):
        tr,gain=state(q,blank)
        assert gain<10**14
        assert hull(tr[-1])+A(0,'1e-16')>A("1.3")
        print('quiet radius=%d q=%2d scaled tangent bound %.5g (rounded)'%(blank,q,float(gain)))
        with ctx.workprec(160):
            out[blank,q]=test(tr,bands[blank][idx] if blank in bands else None,768 if blank==3 else 512)
for y,a,b in [(360,1,0),(417,0,-1)]:
    for q in (a,b):
        row=out[4,q]
        assert row[0]<y and row[-1]>y
    print('radius 4: common response',y,'attained for q',a,'and',b,'by continuity')
