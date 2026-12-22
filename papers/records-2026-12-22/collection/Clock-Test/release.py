"""Two transport laws with the same static spin spectra. Test the next two orders."""
from coupled import *
from reader import decoded,fit,maxerr
from pathlib import Path
def write(*a):
    print(' '.join(f'{v:.8f}' if isinstance(v,float) else str(v) for v in a),flush=True)
def parameters(n,q=2):
    w,a,b=slopes(n,q)
    m=2*F0*r
    acc=a[2]/(4*K*w*w)
    fourth=-(.5+m)*acc*(a[4]-b[4])/(4*K*w*w)
    S=(gibbs(n,q,1.e-4,'left')[2]-gibbs(n,q,-1.e-4,'left')[2])/.0002
    return w,a,b,fourth,S
def calculate(n,side,speed,step,tol):
    return History(n,2,side,0.,speed).follow(np.r_[np.arange(1,9)*step,.06],tol)
def suite(n,step,tol,path=None):
    w,a,b,fourth,S=parameters(n)
    left,right=[],[]
    speeds=[.16,.35,.24,w]
    for side,group,g in [('left',left,a),('right',right,b)]:
        for v in speeds:
            obs=calculate(n,side,v,step,tol)
            group.append(obs)
            assert np.max(abs(obs[:,6:8]))<1.e-8
        for bits in [None,40,32,26] if path else [None]:
            p=[decoded(obs,bits) for obs in group]
            m,zero,forecast,observed,err=fit(*p[:3])
            recovered=m*g[2]-g[2]-S-g[3]
            write('read',n,step,side,bits or 'raw',m,zero,forecast,observed,err,recovered,g[4])
            if bits is None:
                assert abs(m-(g[2]+S+g[3]+g[4])/g[2])<.0001
                assert abs(zero-2*F0*r)<.002 and abs(err)<.002
                assert abs(recovered-g[4])<.0001
                assert abs(p[3][1])<.001
        if path:
            for i,d in enumerate(group):
                write('release',side,i,*decoded(d))
    if path:
        with Path(path).open('w',encoding='ascii',newline='\n') as f:
            print('side speed_id w phase d x y u v',file=f)
            for name,group in [('left',left),('right',right)]:
                for i,data in enumerate(group):
                    for row in data:
                        print(name,i,*[f'{v:.13f}' for v in (speeds[i],*row[:6])],file=f)
    for i,w0 in enumerate(speeds):
        first=left[i];second=right[i]
        diff=first[:,1]-second[:,1]
        power=3 if i!=3 else 4
        x=first[:,0]
        v=diff*float(6 if power==3 else 24)/x**power
        expected=jerk(n,2,w0) if power==3 else fourth
        extrap=np.polyfit(x[:5],v[:5],3)[-1]
        write('separation',n,i,power,expected,extrap,float(diff[-1]*1.e6),float(first[-1,1]),float(second[-1,1]))
        assert abs(extrap-expected)<.0005
    return np.array([x[-1,1]-y[-1,1] for x,y in zip(left,right)])
def main(path='ticks.txt'):
    write('r, b, predicted_zero',r,F0*r,2*F0*r)
    print('cut w_star E D thermal_variance W_left W_right null_fourth S')
    for n in [3,4,5,6,7,8,9,10,11,12]:
        w,a,b,f,S=parameters(n)
        write(n,w,*a[1:],b[4],f,S)
    print('read cut step side fractional_bits slope zero forecast observed error recovered_W matrix_W')
    print('release side id u Z second third')
    print('separation cut id power predicted extrapolated delta_at_.06_times_million d_left d_right')
    for n in [5,7]:
        suite(n,.005,2.e-11)
    a=suite(8,.005,1.e-11,path)
    b=suite(8,.0025,2.e-12)
    assert max(abs(a-b))<1.e-10
    for bits in (40,32,26):write('worst_rounding_only_u_second_third',bits,*maxerr(.005,bits))
if __name__=='__main__':
    import sys
    main(sys.argv[1] if len(sys.argv)>1 else 'ticks.txt')
