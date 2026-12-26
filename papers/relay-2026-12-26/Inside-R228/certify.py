"""Validated Taylor integration of a homogeneous gravitating recorder using Arb."""
from flint import ctx, arb as R, arb_series as S
ctx.prec=144
order=16
ctx.cap=order+2

def initial(angle):
    c=(R(1)/2).root(3)
    H=(((1+3*c/10+R('1.16'))/2+(R('.2149')+R('2.32')+R('1.44'))/2)/3).sqrt()
    v1=-R('.18')*angle.cos()-R('.2')*R(3).sqrt()*angle.sin()
    vy= R('.2')*angle.cos()-R('.18')/R(3).sqrt()*angle.sin()
    return list(map(R,[1,1,3*H,0,c,1,0, 1,'.6','.4','.4','.25',v1,0,vy,0,0]))

def rhs(t,y,alt,windows,density):
    ip,im,th,d,c,q,p,a,b,x,z,va,vb,vx,vz,_,_=y
    x2=x*x; z2=z*z
    sp=ip*(x2+4*z2); sm=im*(x2+z2)
    w=a*a+b*b+3*(x2+z2)
    v=va*va+vb*vb+3*(vx*vx+vz*vz)
    n=c*c*c
    tr=n*(1+w/2)-v+sp+2*sm+2*w
    ric=5*(1-q) if alt else -tr
    ox=(ip+2*im)/3
    oz=(4*ip+2*im)/3
    r=[-2*ip*(th+2*d)/3,-2*im*(th-d)/3,
       -(ric+(4*th*th+2*d*d)/3)/2,
       (sp-sm-p*d)/q-th*d,-c*th/3,p,(tr+ric)/3-th*p if alt else 0*p,
       va,vb,vx,vz,-th*va-(1+n)*a,-th*vb-(1+n)*b,
       -th*vx-(1+n+ox)*x,-th*vz-(1+n+oz)*z]
    lapse=3/(th*t) if density else 1/(a*a)
    rate=(w if density else b*b+3*(x2+z2))*lapse
    out=[u*lapse for u in r]
    for start,section in windows:
        if section==1:out.append(rate)
        elif section==0:out.append(0*rate)
        else:
            s=16*(t-start)
            out.append((1-s*s*(3-2*s))*rate)
    return out

def jet(t,y,alt,windows,density,k):
    j=[S([val],k+1) for val in y]
    for i in range(k):
        r=rhs(S([t,1],i+1),[S(z,i+1) for z in j],alt,windows,density)
        for b,der in zip(j,r):
            b[i+1]=der[i]/(i+1)
    return j

def enclosure(t,y,h,alt,windows,density):
    d=R(0).union(h)
    box=y
    for i in range(16):
        assert all(box[j]>0 for j in (0,1,2,5,7))
        r=rhs(t+d,box,alt,windows,density)
        new=[v+d*f for v,f in zip(y,r)]
        if all(u.contains_interior(v) for u,v in zip(box,new)):return box
        box=[v.mid()+R(0, v.rad()*R('1.3')+R('1e-20')) for v in new]
    raise ValueError(('step size',str(t)))

def solve(alt=False,angle=R(0),steps=64,k=order,density=False):
    assert steps%16==0
    y=initial(angle)
    h=R(1)/steps
    reach=R(0)
    last,stops,start=(10,(23,25),16) if density else (13,(10,6),0)
    for i in range(steps*last//16):
        t=int(density)+i*h
        tick=16*i+start*steps
        windows=[(R(v)/16,1 if tick<v*steps else
                  0 if tick>=(v+1)*steps else 2) for v in stops]
        box=enclosure(t,y,h,alt,windows,density)
        if tick>=(stops[0]+1)*steps:
            rate=box[2].upper()*(t+h)/3 if density else box[7].upper()**2
            reach+=h*min(box[0].lower(),box[1].lower()).sqrt()/rate
        j=jet(t,y,alt,windows,density,k-1)
        rem=jet(t+R(0).union(h),box,alt,windows,density,k)
        yn=[]
        for poly,b in zip(j,rem):
            tmp=b[k]
            for l in reversed(range(k)):tmp=tmp*h+poly[l]
            yn.append(tmp)
        y=yn
    return y[-2],y[-1],reach,(3/(y[2]*R(13)/8) if density else 1/y[7]**2)

def dilution():
    for alt in (False,True):
        val=solve(alt,density=True)
        print("Density switch. Standard phase %.9f, final dT/du %.9f"%(float(val[0]),float(val[-1])))
        lo=R('1.17') if alt else R('.96')
        hi=R('1.20') if alt else R('.98')
        for j in range(48):
            u=(R(2*j-47)+R(0,1))/240
            y=solve(alt,u,32,12,density=True)
            assert lo<y[0]<hi, (j,alt,y[0].lower(),y[0].upper())
            assert y[2]>R('.06')
            assert (R('1.33')<y[3]<R('1.36')) if alt else (R('.85')<y[3]<R('.88'))
        print('48 boxes certified, reach > 0.06, phase between %.2f and %.2f'%(float(lo),float(hi)))
    n=768
    p0=R('.01').sin()**2
    p1=R('.095').sin()**2
    assert p0<R('.0001') and p1>R('.00899')
    miss=(1-p1)**(n-1)*(1+(n-1)*p1)
    false=n*(n-1)//2*p0**2
    assert miss<R('.0078') and false<R('.003')
    print('N = 768. Conditional errors below 0.003 and 0.0078.')
    side=2*R.pi()/128
    assert R(3).sqrt()*side/2 < R('.06')
    scale=(2*n/side**3).sqrt()
    print('initial length scale %.2f in sqrt(kappa) units'%float(scale))

def signed(r):
    return (6*r[0]-13*r[1])/7

def check():
    threshold=R('-.27785')
    sides=[]
    for alt in (False,True):
        val=solve(alt)
        print("curvature-squared" if alt else "Einstein")
        print("standard phases and end lapse",*(f'{float(y):.9f}' for y in (val[0],val[1],signed(val),val[3])))
        sides.append(val)
        lo=R('-0.2817') if alt else R('-0.27635')
        hi=R('-0.27935') if alt else R('-0.2740')
        for j in range(128):
            u=(R(2*j-127)+R(0,1))/640
            y=solve(alt,u,32,11)
            v=signed(y)
            assert v>lo and v<hi, (alt,j,v,v.lower(),v.upper())
            assert y[2] > R('.08')
            assert y[3]>R('1.64') and y[3]<R('1.66') if alt else y[3]>R('1.49') and y[3]<R('1.51')
        print('128 boxes certified on [-1/5,1/5], causal reach > 0.08')
        print('signed phase between %.5f and %.5f'%(float(lo),float(hi)))
    a,b=R('-.121468392'),R('-.121468391')
    assert solve(True,a)[0]>sides[0][0]>solve(True,b)[0]
    print('unsigned overlap certified at a rotation between -0.121468392 and -0.121468391')
    n=2**22+1
    err=(-(n*R('.00129')**2)/2).exp()
    assert R('.00129999').sin()>R('.00129') and err<R('.031')
    assert (R('.27635')+R('.0002')+threshold)<-R('.00129999')
    assert R('.27935')-R('.0002')+threshold>R('.00129999')
    side=2*R.pi()/128
    assert R(3).sqrt()*side/2 < R('.08')
    scale=(2*n/side**3).sqrt()
    assert 266000<scale<267000
    print('N',n,'error upper bound < 0.031 per history')
    print('initial length scale %.2f in sqrt(kappa) units'%float(scale))
    return sides
if __name__=='__main__':
    dilution()
    check()
