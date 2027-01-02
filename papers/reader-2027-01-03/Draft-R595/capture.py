"""Self-gravitating, paired beam capture. Rigorous first-exit enclosures."""
from fluid import I,Q,U,solve,rhs,CASES,BEAM
N=BEAM/2
EPS=Q(1,100000)
def band(low,high):return I(I(low).a,I(high).b)
def times(x,y):return [a*b for a,b in zip(x,y)]
def enclose(beta):
    t0,x=solve(beta,light=True,order=8)
    # Incoming axial energy w. Through the window w stays above w_min.
    w0=Q(4,5);w_min=w0*(1-EPS)
    wt=band(w_min,w0)
    extra=band(0,N)
    rad=band(BEAM-N/w_min,BEAM)
    dt=band(0,Q(1,50000))
    box=[a+band(-Q(1,5000),Q(1,5000)) for a in x]
    for j in range(4):
        assert box[2].a*2>U
        lo=rhs(box,beta,beam=rad,cut=Q(3,8))
        for i in range(3):lo[i]=lo[i]+box[8]*extra*Q(1,6)
        new=[z+v*dt for z,v in zip(x,lo)]
        if j==0:assert all(a.within(z) for a,z in zip(new,box))
        else:assert all(z.a<=a.a<=a.b<=z.b for a,z in zip(new,box))
        box=new
        # Maximum proper time for the full log-width.
        dt=I(0,(box[2].inv()*EPS).b)
    B=box[2]; D=box[8]
    # Cross-section profiles are arbitrary nonnegative functions at fixed integral.
    def yield_bounds(area,physical):
        f=B.inv()
        if physical:f=f*D
        q=(1+area*f).inv()
        fmass=(1-q)*N
        residual=BEAM-fmass*wt.inv()
        assert residual.a>0 and (residual-2*N*q).a>0
        return q,fmass,residual
    total=I(EPS)*B.inv()
    chi=x[10]+wt*dt
    return t0,total,chi,B,D,yield_bounds

def main():
    print('Integer endpoints divided by',U)
    a=[]
    for beta in CASES:
        t0,duration,phase,B,D,f=enclose(beta)
        print('Entry',beta,t0,'duration',duration,'whole phase',phase)
        print('During',beta,'B3',B,'D',D)
        a.append((phase,f))
    gp=min(x[0].a-y[0].b for x,y in zip(a,a[1:]))
    print('Full-window phase gap',gp)
    assert gp*10**6>37*U
    for area,physical in [(Q(10),False),(Q(3,2),True)]:
        print('Law','binary' if physical else 'density-normalized','area',area)
        q=[]
        for beta,(_,f) in zip(CASES,a):
            u,r,c=f(area,physical)
            print('Survival',beta,u,'deposited',r,'remaining coefficient',c)
            q.append(u)
        gap=min(y.a-x.b for x,y in zip(q,q[1:]))
        print('Certified survival gap',gap)
        assert gap>0

if __name__=='__main__':main()
