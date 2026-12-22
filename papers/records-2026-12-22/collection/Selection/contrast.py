"""Compare two histories fixed by the same earlier calibration in the z3 data."""
import multipoles as mp
import slip
import numpy as np

def table():
    y=1.61
    _,B,b0,b1,_,_=slip.calibrated(y)
    b2=slip.motion(y)[-1]
    b3=slip.motion(y)[4]/slip.motion(y)[3]
    rows=[]
    for cap in mp.CAPS:
        raw=mp.read(cap)
        for mode,hi,shot in [('linear',.10,0),('linear',.08,0),('linear',.12,0),('linear',.10,-.2),('linear',.10,.2),('AP',.10,0)]:
            sample=mp.subband(mp.unpack(raw,mode),.02,hi,shot)
            fn=mp.objective(sample)
            best,t=mp.at_r(fn,1.)
            t0,t1,t2,t3=[x/(1+x) for x in [b0,b1,b2,b3]]
            a,q0=mp.direct_fit(sample,t0,1.)
            assert min(a)>0 and abs(q0-fn(t0,1.))<1e-6
            # Distances between templates conditional on the measured monopole amplitude.
            fake=(np.outer(mp.angular(t0,1.),a),sample[1])
            distances=[np.sqrt(max(0,mp.objective(fake)(s,1.))) for s in [t1,t2]]
            vals=[hi,shot,mp.ratio(t),best,q0,fn(t1,1.),fn(t2,1.),fn(t3,1.),*distances]
            rows.append([cap,mode,*[float(v) for v in vals]])
    return rows
if __name__=='__main__':
    print('Effective z=0.61. Fixed ratios for tag, calibrated slip, same present excess, no bias')
    print('%.7f %.7f %.7f %.7f'%(slip.calibrated(1.61)[2],slip.calibrated(1.61)[3],
          slip.motion(1.61)[-1],slip.motion(1.61)[4]/slip.motion(1.61)[3]))
    print('cap mode kmax noise betaFit Qfit Qtag Qslip Qsame Qunbiased Dslip Dsame')
    for cap,mode,*vals in table():
        print(cap,mode,' '.join('%.5f'%x for x in vals))
