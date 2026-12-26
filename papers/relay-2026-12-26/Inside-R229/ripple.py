"""The odd linearized sector with a self-gravitating wave recorder.
Interval Taylor solver for a smooth phase window, not a nonlinear error bound.
"""
from flint import ctx,arb as R,arb_series as S
ctx.prec=152
ctx.cap=20
# A0,A1,x,y,z,xy,yz,x2z. Last three rows each stand for two directions.
K=[(0,0,0),(0,0,0),(1,0,0),(0,1,0),(0,0,1),(1,1,0),(0,1,1),(1,0,4)]
mult=[1]*5+[2]*3

def initial():
    return [R(1)]*3+[R(4)/3]*3+[R(1),R(1),R('.5')]+[R('.25')]*5+[R('.5')]+[R(0),R('-.25')]+[R(0)]*3+[R('.125')]*2+[R('.25')]+list(map(R,[0,0,1,0,0]))

def evolution(t,y,k,beta,span,check=False):
    i,j,l,u,v,w,d=y[:7]  # inverse scale factors, directional rates, n^(1/3)
    A=y[7:15]; V=y[15:23]
    H,p,F,Y,_=y[23:]
    th=u+v+w
    n=d*d*d
    a2=[m*z*z for m,z in zip(mult,A)]
    power=sum(a2)
    B=R(41)/96*n*d
    trm=n+2*B/3+(1+n/2)*power
    X,Z,U=[z*z*sum(g*r[t0] for g,r in zip(a2,K) if r[t0])
           for t0,z in enumerate((i,j,l))]
    du,dv,dw=[s+trm/2-th*h for s,h in ((X,u),(Z,v),(U,w))]
    if check:
        energy=n+B+n*power/2+(sum(m*f*f for m,f in zip(mult,V))+power+X+Z+U)/2
        assert (u*v+u*w+v*w-energy).contains(0)
    a=du+u*u+v*w
    b=dv+v*v+w*u
    c=dw+w*w+u*v
    D=a-c
    E=(u-v)*a+(w-u)*b+(v-w)*c
    Q=k*k*j*j
    m=64*beta*Q
    hdot=(p-m*D*E*H)/(1+m*D*D)
    omega=Q-(u-w)*(u-w)+X+U
    mix=4*i*l*A[-1]
    pdot=-th*p-omega*H+4*mix*F+m*E*(D*hdot+E*H)
    ydot=-th*Y-(1+n+Q+i*i+4*l*l)*F+mix*H
    rhs=[-i*u,-j*v,-l*w,du,dv,dw,-th*d/3]+V+[
        -th*f-(1+n+g[0]*i*i+g[1]*j*j+g[2]*l*l)*a for a,f,g in zip(A,V,K)]
    z=t/span
    gate=1-z*z*(3-2*z)
    rhs += [hdot,pdot,Y,ydot,4*A[-1]*F*gate]
    return [q/(A[0]*A[0]) for q in rhs]

def jet(t,y,param,k):
    j=[S([val],k+1) for val in y]
    for i in range(k):
        r=evolution(S([t,1],i+1),[S(z,i+1) for z in j],*param)
        for b,der in zip(j,r):b[i+1]=der[i]/(i+1)
    return j

def step(t,y,h,param,k):
    u=R(0).union(h)
    box=y
    for _ in range(24):
        assert all(box[j]>0 for j in (0,1,2,6,7))
        r=evolution(t+u,box,*param)
        new=[v+u*f for v,f in zip(y,r)]
        if all(a.contains_interior(v) for a,v in zip(box,new)):break
        box=[v.mid()+R(0,v.rad()*R('1.25')+R('1e-23')) for v in new]
    else:raise AssertionError('smaller time step needed')
    poly=jet(t,y,param,k-1)
    rem=jet(t+u,box,param,k)
    z=[]
    for a,b in zip(poly,rem):
        val=b[k]
        for l in reversed(range(k)):val=val*h+a[l]
        z.append(val)
    return z

def solve(k,beta,span,steps=128,order=15):
    y=initial()
    param=(k,beta,span)
    dt=R(1)/steps
    evolution(R(0),y,*param,check=True)
    for i in range(int(float(span)*steps)):
        y=step(i*dt,y,dt,param,order)
        evolution((i+1)*dt,y,*param,check=True)
    return y[-1]

def table():
    rows=[]
    for k in [1,2]:
        for q in [16,8,4,2]:
            a,b=[solve(k,b,R(1)/q,128) for b in (R(0),R(1)/144)]
            assert a-b>R('1e-8') and (a-b).rad()<R('1e-10')
            rows.append([k,q,float(a),float(b),float(a-b)])
    return rows

if __name__=='__main__':
    print("k, duration, Einstein and modified phase derivatives, positive gap.")
    for k,q,a,b,g in table():
        print(f"{k} 1/{q:2d} {a:.10f} {b:.10f} {g:.10f}")
    print("All gaps exceed 1e-8. Enclosure radius below 1e-10.")
