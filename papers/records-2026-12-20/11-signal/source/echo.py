"""Independent event generator and a timing-only estimator.
Raw clocks and baselines change between laboratories. Times below are
clock differences. No absolute timestamps are exchanged. The two
lengths must be common to all four routes within each station.
"""
import csv, math
import numpy as np

LABELS=('FF','PF','FP','PP')
V=(0.,.30,.52)
CASES={
    'same':(1.,1.,1.,1.),
    'gap':(1.,1.,.8,.8),
    'out_only':(1.,1.,.8,1.),
    'skew':(1.15,.92,.89,.86),
    'weak':(1.,1.,.9995,.9995),
    'balanced':(1.,1.,1.,1.),
    'clock_bias':(1.,1.,1.,1.),
    'local_recipe':(1.,1.,.8,.8),
}
bound=.0004


def meet(x,t,u,y,v):
    # x at departure t, speed u. Target x_target(s)=y+v*s.
    assert abs(u-v)>1.e-12
    arrival=(y-x+u*t)/(u-v)
    assert arrival>t
    return arrival


def echo(c,d,v,w,at,send):
    # Mirror moves at w and waits at its own location before returning.
    t1=meet(v*send,send,c,at,w)
    t2=t1+.783
    return meet(at+w*t2,t2,-d,0.,v)


def time_of_flight(route,v,L,c,d,a,b,lag):
    t1=meet(0.,0.,c if route[0]=='F' else a,L,v)
    t2=t1+lag
    return meet(L+v*t2,t2,-(d if route[1]=='F' else b),0.,v)


def simul(name,spec,vel,rng,eta,raw):
    c,d,a,b=spec
    data=[]
    for i,v in enumerate(vel):
        clock=[1.17,.86,1.32][i]
        if name=='local_recipe':
            # Fixed sublight launch relative to the moving source.
            a=(.8+v)/(1+.8*v)
            b=(.8-v)/(1-.8*v)
        echo0=echo(c,d,vel[0],v,17.,0.)
        echo1=echo(c,d,vel[0],v,17.,10.)
        dt=(echo1-echo0)/10.
        z=(d+v)/(c-v)
        assert abs(dt-z*(c-vel[0])/(d+vel[0]))<1.e-12
        row=[]
        for j,key in enumerate(LABELS):
            short,long=[(3.,14.),(4.,12.),(5.,19.)][i]
            lag=rng.uniform(.1,1.4)
            times=[]
            for L in (short,long):
                tm=clock*time_of_flight(key,v,L,c,d,a,b,lag)
                if name=='clock_bias' and key=='PF' and i>0:
                    tm+=.12*L
                if name=='balanced' and i>0:
                    # Delay every outward P leg by the same amount
                    # per unit length. The four-route sum still closes.
                    tm+=.12*L*(key[0]=='P')
                times.append(tm+rng.uniform(-eta,eta))
            row.append(times[1]-times[0])
            if raw is not None:
                raw.append([name,i,key,*times,eta,dt])
        data.append((np.array(row),dt))
    return data


def ratios(data):
    return np.array([v[1]/v[2] for v,_ in data])


def infer(data):
    # Uses only the two mixed route ratios and Doppler factors.
    r,t,third=ratios(data)
    d,q=data[1][1],data[2][1]
    h=d*d*t-r
    x=(d*(t-1)-(r-1))/h
    y=(d*t-r-(d-1)*r*t)/h  # V at second station
    prediction=(1-d*y/q)/(1-q*x)
    return x,y,prediction,third


def analyse(data,err):
    # err is a hard bound per elapsed-duration reading. Only one
    # difference of durations per route. D assumed calibrated separately.
    low,high=[],[]
    for row,_ in data:
        assert min(row)>2*err
        low.append((row[1]-2*err)/(row[2]+2*err))
        high.append((row[1]+2*err)/(row[2]-2*err))
    d=data[1][1]
    s=high[1]/low[0]
    t=low[1]/high[0]
    maximum=(s-1)/(d*s-1) if s>=1 else float('nan')
    closure=max(abs(row[0]+row[3]-row[2]-row[1]) for row,_ in data)
    return t,s,maximum,closure


def run():
    rng=np.random.default_rng(240518)
    raw=[]; rows=[]
    for name,spec in CASES.items():
        exact=simul(name,spec,V,rng,0.,None)
        data=simul(name,spec,V,rng,bound,raw)
        x,y,guess,third=infer(exact)
        t,s,maximum,closure=analyse(data,bound)
        if name not in ('clock_bias','balanced','local_recipe'):
            assert abs(third-guess)<1.e-12
            assert t<=ratios(exact)[1]/ratios(exact)[0]<=s
            assert max(x,y)<=maximum+1e-12
            assert closure<=8*bound
        if name=='clock_bias':
            assert closure>8*bound
        if name=='balanced':
            assert closure<8*bound and abs(guess-third)>.002
        if name=='local_recipe':
            assert np.max(abs(ratios(exact)-1.))<1.e-12
            assert all(v[3]>v[0] for v,_ in exact)
        print(name,"R",ratios(exact),"estimate",infer(data)[:3],"interval",t,s,
              "max",maximum,"closure",closure)
        rows.append([name,*ratios(exact),*infer(data),t,s,maximum,closure])
    # Random independent orientations. Generate by event interception.
    worst=0.
    for _ in range(2048):
        a,b=rng.uniform(.7,1.1,2)
        c,d=np.array([a,b])+rng.uniform(0,.4,2)
        vv=np.sort(rng.uniform(-.4,.4,3))+np.array([-.05,0.,.05])
        data=simul("random",(c,d,a,b),vv,rng,0.,None)
        x,y,p,r=infer(data)
        vx,vy=vv[:2]
        desired_x=(c-a)/(a+d)*(d+vx)/(c-vx)
        desired_y=(d-b)/(c+b)*(c-vy)/(d+vy)
        worst=max(worst,abs(p-r),abs(x-desired_x),abs(y-desired_y))
        assert ratios(data)[0]<ratios(data)[1]<ratios(data)[2]
    assert worst<1.e-11
    print('Worst absolute error in noiseless random runs',worst)
    for file,cols,vals in [
        ('times',['scenario','station','route','near_time','far_time','max_error','D_from_0'],raw),
        ('echo',['scenario','R0_exact','R1_exact','R2_exact','U0_fit','V1_fit',
                 'R2_pred','R2_measured','T_low','T_high','gap_bound','closure_max'],rows)]:
        with open(file+'.csv','w',newline='') as f:
            w=csv.writer(f);w.writerow(cols);w.writerows(vals)
    print('PASS  8 timed scenarios, 96 timing rows, 2048 held-out predictions.')


if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions')
    run()
