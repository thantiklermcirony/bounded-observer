"""R63. Enclose solutions of the coupled homogeneous equations (python-flint 0.9)."""
from flint import arb as R, arb_series as Series, ctx

ctx.prec=176
order=15
ctx.cap=order+1
L=R(1)/16
M=1-L
def field(V,state,K,k2,d):
    W,U,X,P,f,g,I,t,H,u,r=state
    dx,dz=d
    F=(2-V)**3
    A=L*(1+3*u*u/4+r*r)
    T=dx*(3*u/4-r/2)+dz*r
    J=M+(F-3*V*(2-V)**2)*(A+T*(V-1)**2)+2*V*F*(V-1)*T
    z=1/(V*W)
    R0=k2*X*z
    y=(2*u).exp()
    s=(u-2*r).exp()
    return (R0*(f*f+y+s)+3*J/(2*W),
            R0*(f*f-y)-(3*L*u+3*dx*(V-1)**2/2)*F/W,
            X*(4*W/3-U+2*H/3)*z,
            -R0*f*g,g*P*z,-K*f*P*z,F*u/W,1/W,
            R0*(s-(f*f+y)/2)-(3*L*r+3*(dz-dx/2)*(V-1)**2/2)*F/W,U*z,H*z)

def series(v,y,K,k2,d,n):
    V=Series([v,1],n)
    z=[Series([x],n) for x in y]
    for j in range(1,n+1):
        vals=field(V,z,K,k2,d)
        if j==n:
            return z,[d[j-1]/j for d in vals]
        for u,dev in zip(z,vals): u[j]=dev[j-1]/j

def integrate(K,k=R(1),s=R(1),N=32,d=(R(0),R(0))):
    k2=k*k
    h=R(1)/N
    step=R(0).union(h)
    y=[(3*(M+L)+(3*(3*k2+s*s))/2).sqrt(),R(0),R(1),s,R(1),R(0),R(0),R(0),R(0),R(0),R(0)]
    V=R(1)
    for i in range(N):
        # Proof of enclosure over the entire step by a strict first-exit test.
        box=[x+R(0,8*h) for x in y]
        dom=V+step
        assert dom>0 and box[0]>0 and box[2]>0 and box[4]>0
        for u,x,dev in zip(box,y,field(dom,box,K,k2,d)):
            assert u.contains_interior(x+step*dev),(i,x,dev)
        pol,_=series(V,y,K,k2,d,order)
        _,rem=series(dom,box,K,k2,d,order)
        nxt=[]
        for p,a in zip(pol,rem):
            for j in range(order-1,-1,-1): a=p[j]+h*a
            nxt.append(a)
        y=nxt
        V+=h
        W,U,X,P,f,g,I,t,H,u,r=y
        Y=X*(2*u).exp()
        Z=X*(u-2*r).exp()
        dx,dz=d
        E=M+(2-V)**3*(L*(1+3*u*u/4+r*r)+(V-1)**2*(dx*(3*u/4-r/2)+dz*r))
        assert (W*W-3*U*U/4-H*H-3*(V*E+(P*P+k2*(X*f*f+Y+Z))/2)).contains(0)
        assert (X*Y*Z-V**4).contains(0)
        assert (g*g+K*(f*f-1)).contains(0)
    assert V==2
    return y

def main():
    gain=5454000
    classes=(-1,0,1)
    def run(K,dx,dz,floor=0):
        W,U,X,P,f,g,I,t,H,u,r=integrate(K,d=(dx,dz))
        amps=[(1+2*(gain*I+2*R.pi()*k/3).cos())/3 for k in classes]
        probs=[a*a for a in amps]
        assert sum(probs).contains(1)
        assert probs[K+1]>floor
        assert 0<t<R("0.3")
        print(f"{K:+d}  t={float(t.mid()):.8f}  u={float(u.mid()):+.9f}  "
              f"I={float(I.mid()):+.10e}  I radius<{float(I.rad())*1.01:.3e}  "
              f"p(correct)>{int(float(probs[K+1].lower())*10**8-1)/10**8:.8f}")
        return I
    print('Taylor order',order,'with interval remainder and 32 first-exit enclosures.')
    print('Rows show midpoints. Thresholds and ordering checked directly on balls.')
    print('Symmetric reader, gain',gain)
    clean=[run(K,R(0),R(0),R('0.999996')) for K in classes]
    for I,v in zip(clean,('3.835880859e-7','0','-3.844377909e-7')):
        assert abs(I-R(v))<R('1e-16')
    print('All transverse coefficients |dz| <= 0.15')
    for K in classes:
        I=run(K,R(0),R(0,'0.15'),R('0.99999'))
        assert abs(gain*I+2*R.pi()*K/3)<R('0.0025')
    print('All |dz| <= 0.15 and |dx| <= 0.001')
    for K in classes:
        I=run(K,R(0,'0.001'),R(0,'0.15'),R('0.9996'))
        assert abs(gain*I+2*R.pi()*K/3)<R('0.024')
    flat=[]
    for v,ref in [('-0.15',('7.822118144e-7','3.987896982e-7','1.45184654e-8')),
                  ('0.15',('-1.50356317e-8','-3.987896915e-7','-7.833940449e-7'))]:
        print('Bias along active axis dx =',v)
        vals=[run(K,R(v),R(0)) for K in classes]
        flat.append(vals[1])
        for I,x in zip(vals,ref):
            assert abs(I-R(x))<R('1e-16')
    whole=integrate(0,d=(R(0,'0.15'),R(0)))[6]
    assert all(whole.contains(f) for f in flat)
    assert flat[1]<clean[2]<clean[1]<clean[0]<flat[0]
    print('Exact flat look-alike brackets for both curved records passed.')
    print('Weak matched gradients. Bounds on I / epsilon^4, dz = dx = 0.')
    for n in [2,4,8,16]:
        e=R(1)/n
        vals=[integrate(K,e,e,64)[6]/(e**4) for K in (-1,1)]
        assert 0<vals[0]<R('7e-6') and 0<-vals[1]<R('7e-6')
        assert all(v.rad()<R('1e-18') for v in vals)
        print(f'1/{n}  {float(vals[0].mid()):+.9e}  {float(vals[1].mid()):+.9e}  radii < 1e-18')
    print('Energy in units of effective hbar at launch per cell:',gain*16)
    print('Constraint, gradient identity, volume, probability and phase checks passed.')

if __name__=='__main__':
    main()
