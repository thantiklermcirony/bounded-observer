"""Reflected-ray test at interior events in the smooth, transparent toy star.
The ranging observable uses a single comoving clock plus transponders which
report local sphere areas. The simulation generating those data uses N and
B. The additional coordinate-shift comparison requires a fixed shell chart.
"""
import csv,math
import numpy as np
from star_motion import equilibrium,initial_kick,step


def metric(y,b,H,fine=False):
    R,U,g,m=y
    avg=(g+np.r_[1.,g[:-1]])/2
    V=4*np.pi*np.diff(R**3,prepend=0.)/3
    n=b*avg/V
    a=b*(1+2*n)/2
    p=n*n
    ar=np.r_[a[1:],0.]
    pr=np.r_[p[1:],0.]
    N=1/(1+2*np.sqrt((ar*p+a*pr)/(a+ar)))
    # On interior faces only. Keep index 0 for the centre.
    B=(np.r_[R[1:],np.nan]-np.r_[0.,R[:-1]])/(2*H*g)
    if fine:
        B[2:-2]=(8*(R[3:-1]-R[1:-3])-(R[4:]-R[:-4]))/(12*H*g[2:-2])
    return np.pad(np.array([R,N/B,N,m,np.cumsum(V*n*(1+n)),4*np.pi*R**2*(ar*p+a*pr)/(a+ar)]),((0,0),(1,0)))


def scan(J,sub=5,legs=8,eta=0.,times=(2.,3.8,6.),span=1,fine=False):
    y,b=equilibrium(J)
    H=y[0,-1]/J
    y=initial_kick(y,b)
    # Match requested epochs exactly and resolve one crossing by several steps.
    nt=math.ceil(.2*sub/H)
    dt=.2/nt
    series=[]
    stop=round(5*max(times)+2)*nt
    for i in range(stop+1):
        series.append(metric(y,b,H,fine))
        if i<stop: y=step(y,b,dt,eta=eta)
    series=np.array(series)
    assert np.max(abs(series[:,3,-1]-series[0,3,-1]))<1.e-12
    assert np.max(abs(series[:,3]-series[:,4]))<1.e-10
    assert np.max(abs(y[2]**2-1-y[1]**2+2*y[3]/y[0]))<1.e-10
    def read(k,t,x):
        i=math.floor(t/dt)
        j=math.floor(x)
        assert 0<=i<len(series)-1 and 1<=j<J-1
        a=t/dt-i
        u=x-j
        if fine:
            assert 1<=i<len(series)-2 and 4<=j<=J-4
            def interp(v,offset):
                z=v[2]-v[1]
                d=v[2]-2*v[1]+v[0]
                e=v[3]-2*v[2]+v[1]-d
                return v[1]+offset*(z+(offset-1)*(d/2+(offset+1)*e/6))
            return interp(interp(series[i-1:i+3,k,j-1:j+3].T,u),a)
        def f(k0):
            return series[k0,k,j]*(1-u)+series[k0,k,j+1]*u
        return f(i)*(1-a)+f(i+1)*a

    def ray(x,t,dx,sense):
        # x in index units. Coordinate time increases by sense * |H dx| B/N.
        v=dx/legs
        def rate(x,t): return sense*abs(H*v)/read(1,t,x)
        for _ in range(legs):
            a=rate(x,t)
            b1=rate(x+v/2,t+a/2)
            c=rate(x+v/2,t+b1/2)
            d=rate(x+v,t+c)
            t+=(a+2*b1+2*c+d)/6
            x+=v
        return t

    def proper(j,ta,tb):
        # Integral of interpolated clock rate over the observer's worldline.
        times=[ta]+[k*dt for k in range(math.floor(ta/dt)+1,math.ceil(tb/dt)) if ta<k*dt<tb]+[tb]
        if fine:
            return sum((b1-a)*(read(2,b1,j)+read(2,a,j)+4*read(2,(a+b1)/2,j))/6 for a,b1 in zip(times,times[1:]))
        return sum((b1-a)*(read(2,b1,j)+read(2,a,j))/2 for a,b1 in zip(times,times[1:]))

    for t in times:
        for j in (J//4,J//2,3*J//4):
            D=[]
            dc=[]
            echoes=[]
            for sign in (span,-span):
                tf=ray(j,t,sign,1)
                tp=ray(j,t,-sign,-1)
                after=ray(j+sign,tf,-sign,1)
                before=ray(j-sign,tp,sign,-1)
                elapsed=proper(j,before,after)
                area_f=4*math.pi*read(0,tf,j+sign)**2
                area_p=4*math.pi*read(0,tp,j-sign)**2
                D.append(2*(math.sqrt(area_f/(4*math.pi))-math.sqrt(area_p/(4*math.pi)))/elapsed)
                dc.append((2*span*H/(tf-tp))**2)
                echoes.extend([elapsed,area_p,area_f])
            R=read(0,t,j)
            m=read(4,t,j)
            assert abs(m-read(3,t,j))<1.e-11
            infer=R*(1+D[0]*D[1])/2
            # M then N minus N then M. Chord time tilts by +/- epsilon,
            # the middle marker advances by epsilon/2 either way.
            eps=.01*H
            speed=read(1,t,j)
            def swap(e):
                return sum(s*.5*e*read(1,t+.5*e,j)**2*(s*e)/(2*H) for s in (1,-1))
            shift=(swap(eps)+swap(-eps))/(2*eps**2)
            assert abs(2*H*shift-speed**2)<1.e-5
            samples=series[round(times[0]/dt):round(t/dt)+1,:,j]
            work=-np.sum(.5*(samples[1:,5]+samples[:-1,5])*np.diff(samples[:,0]))
            yield dict(J=J,t=t,label=j/J,H=H,R=R,plus=D[0],minus=D[1],mass=m,work=work,
                       inferred=infer,relative_mass_error=abs(infer/m-1),
                       twice_H_shift=2*H*shift,ray_speed2=sum(dc)/2,
                       relative_shift_error=abs(sum(dc)/(4*H*shift)-1),
                       **dict(zip(['span_plus','earlier_area_plus','later_area_plus',
                                   'span_minus','earlier_area_minus','later_area_minus'],echoes)))


if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions')
    all_rows=[]
    last=None
    for J in (32,64,128):
        rows=list(scan(J))
        all_rows+=rows
        errors=np.array([max(r[k] for r in rows) for k in ['relative_mass_error','relative_shift_error']])
        print('J',J,'max relative discrepancies over nine events, mass and shift',*errors)
        if last is not None: assert np.all(0<errors) and np.all(errors<last)
        last=errors
        print('  midpoint at t=3.8',rows[4])
    assert max(last)<.005
    with open('echoes.csv','w',newline='') as f:
        w=csv.DictWriter(f,list(rows[0]))
        w.writeheader()
        w.writerows(all_rows)
    print('PASS  Reflected signals and coordinate comparison. Common metric inputs.')
