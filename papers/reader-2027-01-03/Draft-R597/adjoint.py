"""Validated reverse integration with all spatial canonical sensitivities.
Each fixed-point endpoint is an outward multiple of 10^-32. No scipy here.
"""
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
prev=here.parent/'Draft-R595'
if not prev.is_dir():prev=here.parents[1]/'outputs'/'Draft-R595'
sys.path.insert(0,str(prev))
from fluid import Q,I,U,solve,rhs,CUT,AVG,start,CASES
half=Q(1,2)
Z=I(0)
def mag(x):return max(-x.a,x.b)

# Scalar arithmetic graph, at most linear dependence on the perturbation.
tape=[]
class X:
    def __init__(self,op,x=None,y=None,lin=False):
        self.i=len(tape);self.lin=lin
        tape.append((op,x,y))
    def __neg__(s):return X('-',s,None,s.lin)
    def __add__(s,t):
        if isinstance(t,C):return t+s
        if t==0:return s
        if not isinstance(t,X):t=X('c',I(t))
        return X('+',s,t,s.lin or t.lin)
    __radd__=__add__
    def __sub__(s,t):return s+(-t)
    def __rsub__(s,t):return -s+t
    def __mul__(s,t):
        if isinstance(t,C):return t*s
        if not isinstance(t,X):
            if t==0:return 0
            if t==1:return s
            if t==-1:return -s
            return X('s',s,I(t),s.lin)
        assert not (s.lin and t.lin)
        return X('*',s,t,s.lin or t.lin)
    __rmul__=__mul__

class C:
    def __init__(s,r,i=0):s.r=r;s.i=i
    def __neg__(s):return C(-s.r,-s.i)
    def __add__(s,t):return C(s.r+t.r,s.i+t.i) if isinstance(t,C) else C(s.r+t,s.i)
    __radd__=__add__
    def __sub__(s,t):return s+(-t)
    def __rsub__(s,t):return -s+t
    def __mul__(s,t):
        if isinstance(t,C):return C(s.r*t.r-s.i*t.i,s.r*t.i+s.i*t.r)
        return C(s.r*t,s.i*t)
    __rmul__=__mul__

def pull(vec,out,cov):
    # Transpose the *real* linear graph.
    g=[0]*len(tape)
    for x,z in zip(out,cov):
        if x!=0:g[x.i]+=z
    for j in range(len(g)-1,-1,-1):
        if g[j]==0:continue
        op,x,y=tape[j]
        if op in ('v','c'):continue
        if x.lin:
            g[x.i]+=(-g[j] if op=='-' else g[j] if op=='+' else
                     g[j]*y if op=='*' else X('s',g[j],y))
        if op in ('+','*') and y.lin:g[y.i]+=g[j] if op=='+' else x*g[j]
    return [g[x.i] for x in vec]

def equations(y,f,z,beta):
    # h = g^{-1} delta g, t = delta K, u = delta log a3, F = i l.
    B,H,b,L,M,N,n,m,D,w=y[:10]
    A1,A2,im=y[20:23]  # squared transverse scale factors, inverse enthalpy
    h,j,r,s,u,t,v,l,o,d=z[:10]
    R,P,A=z[-3:]
    # mixed h=[[h,ir],[is,j]], t=[[t,il],[io,v]]
    th=B+H+b;theta=t+v+d;V=(h+j)*half+u
    F=C(0,f)
    # background connection L12=1-g2/g1, L21=g1/g2-1
    a=1-A2*L;g=A1*M-1
    # delta connection = (D_z h)/2+[L,h]
    e=f*h*half-(r+s)+a*s-r*g
    y2=f*j*half+(r+s)+g*r-s*a
    b1=-f*r*half+h-j+a*(j-h)
    b2=-f*s*half+h-j+g*(h-j)
    W=e+y2-f*u
    rr=(n*n-m*m)*half
    R1=N*(f*e+2*(b1+b2))-2*rr*u
    R2=N*(f*y2-2*(b1+b2))+2*rr*u
    R12=-N*(f*b1+2*(e-y2)+a*W)
    R21=-N*(f*b2+2*(e-y2)+g*W)
    R3=N*(f*(e+y2)-2*(a*b2+g*b1))+u*(n-m)*(n-m)
    D1=D*(f*R-V)
    dp=D*D*2*(D-CUT)*A+AVG*(4*D*(D-CUT)+2*D*D)*D1
    trace=(Q(999,1024)+AVG*(D-CUT)*(3*D-CUT))*D1+D*(D-CUT)*(D-CUT)*A-3*dp
    p1=p2=p3=dp;p12=p21=0
    stream=[]
    for i in (0,1):
        x,y1,p,iv=y[11+4*i:15+4*i]
        xi=C(*z[10+4*i:12+4*i]);pp=C(*z[12+4*i:14+4*i])
        vx=x*L;vy=y1*M;speed=p*N*iv
        q1=2*y1*xi;q2=-2*x*xi
        dvx=L*q1-C(h*vx,r*vy);dvy=M*q2-C(j*vy,s*vx)
        dE=(q1*vx+q2*vy+x*dvx+y1*dvy+2*N*p*(pp-u*p))*iv*half
        dw=N*iv*(pp-2*p*u)-speed*iv*dE
        force=2*(M-L)*x*y1*iv
        df=(q1*a*vy+q2*g*vx+x*a*dvy+y1*g*dvx+
            C(x*b1*vy+y1*b2*vx,x*e*vx+y1*y2*vy+N*p*p*f*u))*iv-force*iv*dE
        weight=D*iv*2*(1+(1-2*i)*beta)
        off=-F*xi-V-dE*iv
        trace=trace+weight*off.r
        p1=p1+weight*(dvx*x+vx*q1+vx*x*off).r
        p2=p2+weight*(dvy*y1+vy*q2+vy*y1*off).r
        p12=p12+weight*(dvx*y1+vx*q2+vx*y1*off).i
        p21=p21+weight*(dvy*x+vy*q1+vy*x*off).i
        p3=p3+weight*N*(2*p*pp.r+p*p*(off.r-2*u))
        xp=dw-F*speed*xi
        zp=df-F*speed*pp
        stream.extend([xp.r,xp.i,zp.r,zp.i])
    xi=C(*z[18:20]);pp=C(*z[20:22])
    p3=p3+Q(45,64)*D*w*(f*xi.i-V-u+pp.r)
    xp=-w*u-F*w*xi;zp=F*w*u-F*w*pp
    stream.extend([xp.r,xp.i,zp.r,zp.i])
    rate=[2*t,2*v,2*l+2*(H-B)*r,2*o+2*(B-H)*s,d,
          -th*t-B*theta-R1+(p1+trace*half)*Q(1,3),
          -th*v-H*theta-R2+(p2+trace*half)*Q(1,3),
          -th*l-R12+p12*Q(1,3),-th*o-R21+p21*Q(1,3),
          -th*d-b*theta-R3+(p3+trace*half)*Q(1,3)]
    return rate+stream+[P*N*im,-f*dp*y[23],0],2*(D-CUT)*D1

def graph(beta,f):
    tape.clear()
    y=[X('v') for j in range(24)]
    cov=[X('v') for j in range(25)]
    z=[X('v',lin=True) for j in range(25)]
    rate,signal=equations(y,X('c',f),z,beta)
    dual=pull(z,rate+[signal],cov+[X('c',I(1))])
    base=rhs(y,beta,mean=AVG,cut=CUT)
    B,H,b,L,M,N,n,m,D,w=y[:10]
    base+=[2*B*y[20],2*H*y[21],AVG*(6*D-4*CUT)*(B+H+b)*D*y[22]*y[22],(B+H+b)*y[23]]
    outputs=[-x for x in base]+dual
    used=set()
    def collect(x):
        if x.i in used:return
        used.add(x.i)
        op,u,v=tape[x.i]
        if isinstance(u,X):collect(u)
        if isinstance(v,X):collect(v)
    for x in outputs:collect(x)
    order=sorted(used|set(range(49)))
    index={i:j for j,i in enumerate(order)}
    specs=[]
    for i in order[49:]:
        op,u,v=tape[i]
        assert op!='v'
        specs.append((op,index[u.i] if isinstance(u,X) else u,index[v.i] if isinstance(v,X) else v))
    out=[index[t.i] for t in outputs]
    def expand(state,degree):
        tab=[[x] for x in state]+[[] for _ in specs]
        for i in range(degree):
            for dst,(op,x,y0) in enumerate(specs,49):
                if op=='*':
                    a1=tab[x];a2=tab[y0];lo=hi=0
                    for j in range(i+1):
                        r=a1[j];s=a2[i-j]
                        w,u,v,q=r.a*s.a,r.a*s.b,r.b*s.a,r.b*s.b
                        lo+=min(w,u,v,q);hi+=max(w,u,v,q)
                    value=I(lo//U,-((-hi)//U))
                elif op=='s':value=tab[x][i]*y0
                elif op=='+':value=tab[x][i]+tab[y0][i]
                elif op=='-':value=-tab[x][i]
                else:
                    assert op=='c'
                    value=Z if i else x
                tab[dst].append(value)
            for j,k in enumerate(out):
                q=tab[k][i]
                tab[j].append(I(q.a//(i+1),-((-q.b)//(i+1))))
        return tab[:49]
    return expand

def initial(beta,l,a):
    # Pull through the constrained launch map. Physical coordinates of each stream pair.
    y=[]
    for j in range(19):
        h,r,p,q,*rest=[Q(t==j) for t in range(19)]
        R,P,A=rest[-3:]
        rho=Q(69,64)*l*R+Q(25,64)*A;current=I(P)
        for k,sig in enumerate((1,-1,1)):
            a0,b,c,d=rest[4*k:4*k+4]
            u=2*(1+sig*beta) if k<2 else Q(45,64)
            E=2 if k<2 else 1
            rho=rho+u*(E*l*b+sig*c/E)
            current=current+u*(d-l*sig*a0)
        tau=(current*Q(1,3)-Q(3,2)*(l*h*half-2*r))*l.inv()
        dz=(rho*Q(1,3)+p*half-Q(9,4)*tau)*Q(4,9)
        z=[h,-h,r,r,0,p*Q(1,3)+tau*half,-p*Q(1,3)+tau*half,
           q*Q(1,3)+Q(3,4)*r,q*Q(1,3)-Q(3,4)*r,dz]+rest
        y.append(sum(g*x for g,x in zip(a,z)))
    weights=[1]*4+[2*(1+beta)]*4+[2*(1-beta)]*4+[Q(45,64)]*4+[1,1]
    norm=sum(g*g*(Q(1)/w) for g,w in zip(y[:-1],weights) if w)
    return (y[-1],norm,y[-3],y[-2],y[0],y[2]),y[:-1]
def reverse(beta,l,end,order=11,step=64):
    time,V=end
    y=V+[V[3].inv(),V[4].inv(),I(Q(1024,999)),V[8].inv()]+[Z]*25
    F=graph(beta,l)
    dt=I(Q(1,step))
    assert dt.a==dt.b
    for j in range(step):
        last=time.b<=dt.a
        h=time if last else dt
        span=I(0,h.b)
        box=[x+I(-h.b,h.b) for x in y]
        for it in range(24):
            reach=[u+span*g[1] for u,g in zip(y,F(box,1))]
            if all(r.within(z) for r,z in zip(reach,box)):break
            def enlarge(x,r,z):
                if r.within(z):return z
                rad=mag(r-x)*5//4+1
                return x+I(-rad,rad)
            box=[enlarge(x,r,z) for x,r,z in zip(y,reach,box)]
        else:raise ValueError('step too wide')
        s=F(y,order-1);t=F(box,order)
        def ev(a,b):
            r=b[-1]
            for v in reversed(a):r=v+h*r
            return r
        y=[ev(a,b) for a,b in zip(s,t)]
        if last:break
        time=time-dt
        assert time.a>0
    else:raise ValueError('steps')
    for x,v in zip(y,start()+[0,1,1,Q(64,69),1]):
        assert x.a<=v*U<=x.b
    return initial(beta,l,y[24:])
def orbit(beta):
    return solve(beta,order=14)

def signed_pair(a,b):
    # Match the same 12 pairs before and after reversing longitudinal gas momenta.
    a=a[:8]+a[12:]
    b=b[:4]+b[8:]
    def z(i,j):return (b[i]*a[j]-b[j]*a[i])*80000000
    return (z(0,2)+z(1,3),(z(4,6)+z(5,7))*Q(1,4),
            (z(8,10)+z(9,11))*Q(64,45),z(12,13))
def compact(x):
    return '[%d,%d]'%(x.a//10**20,-((-x.b)//10**20))
def main():
    print('Outward intervals at 10^12. All wavenumber bounds include both endpoints.')
    print('beta, upper width, Lambda, C, reader displacement and momentum responses, first shear pair')
    pairs={}
    for beta in CASES:
        end=orbit(beta)
        for width in [Q(0),Q('.001')]+([Q('.00001')] if abs(beta)==1 else []):
            mode=I(2)+I(0,I(width).b)
            v,g=reverse(beta,mode,end,order=9)
            K,norm=v[:2]
            L=K*(-160000000);C0=norm*80000000
            assert C0.a>5900000*U and C0.b<6000000*U
            assert L.a>471000*U and L.b<472000*U
            assert v[2].a>U*27//100 and v[3].a>U*22//1000
            print(beta,width,*(compact(x) for x in (L,C0,*v[2:])),flush=True)
            if width==0:
                err=Q(1,10**7)
                assert all(x.b-x.a<err*U for x in v)
            if abs(beta)==1:pairs[beta,width]=g
    for width in [Q(0),Q('.00001')]:
        p=signed_pair(pairs[1,width],pairs[-1,width])
        print('Endpoint pairing shape gas light reader total',width,*(compact(x) for x in (*p,sum(p))))
        assert sum(p).a>13*U
    print('All band bounds and signed-pair tests passed')
if __name__=='__main__':main()
