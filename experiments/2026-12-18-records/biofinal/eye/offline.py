"""Replay primary marks from summary curves and independently verify timing optima."""
import json
import numpy as np,pandas as pd
from scipy.optimize import linprog
from fractions import Fraction as Q
from amplitude import read_cases,out,run
from analyse import discrepancy
from check import check,load

def lp(T):
    # One free row offset per start. Set first mark offset to zero.
    X=np.hstack([np.eye(3).repeat(3,axis=0),np.tile(np.eye(3)[:,1:],(3,1))])
    A=np.c_[np.vstack([X,-X]),-np.ones(18)]
    sol=linprog([0]*5+[1],A_ub=A,b_ub=np.r_[T.ravel(),-T.ravel()],bounds=(None,None))
    assert sol.success
    return sol.fun
def audit():
    y=pd.read_csv(out/'median_profiles.csv',float_precision='round_trip')
    d=pd.read_csv(out/'durations.csv',float_precision='round_trip')
    assert y.trials.sum()==800 and len(y)==60
    measured=[]
    for a,Y,M in read_cases():
        rows=y[(y.unit==a.unit)&(y.final==a.final)]
        baseline=(rows.pre_mm*(1 if a.final==1 else -1)).max()
        marks=baseline+(Y.max(1).min()-baseline)*np.array([.2,.5,.8])
        np.testing.assert_allclose(marks,M,rtol=0,atol=1e-13)
        T=np.array([[np.where(row>=mark)[0][0]*20+9 for mark in marks] for row in Y])
        assert T.tolist()==[[getattr(a,k+str(i))for i in [1,2,3]]for k in ['large','mid','small']]
        np.testing.assert_allclose(discrepancy(T),[a.e4,a.e6,a.emin],rtol=0,atol=1e-9)
        assert abs(lp(T)-a.emin)<1e-7
        if a.unit==3 and a.final==1:
            assert T[0,1]+T[1,0]+T[2,2]-T[0,0]-T[1,2]-T[2,1]==640
            p=out/'example.csv'
            pd.DataFrame(T,index=rows.prior,columns=['mark1','mark2','mark3']).to_csv(p)
            decisions={str(e):check(load(p),e)for e in [Q(100),Q(320,3)]}
            assert not decisions['100']['feasible'] and decisions['320/3']['feasible']
            (out/'example_exact.json').write_text(json.dumps(decisions,indent=2)+'\n')
        scale=np.median(T[:,2]-T[:,0])
        day=d[(d.unit==a.unit)&(d.final==a.final)].set_index('variant').large_minus_small
        one,two=day.session1,day.session2
        flag='missing' if not np.isfinite(one+two) else 'tie' if one*two==0 else 'same' if one*two>0 else 'opposite'
        measured.append([a.unit,a.final,scale,a.emin/scale,a.large_minus_small,one,two,flag])
    df=pd.DataFrame(measured,columns='unit final median_pass_ms relative_error delta_ms day1_delta_ms day2_delta_ms day_sign'.split())
    assert len(df)==20
    df.to_csv(out/'timing_audit.csv',index=False)
    print('Primary times and LPs checked for all tables.')
    print(df.groupby('final').relative_error.median(),df.groupby(['final','day_sign']).size())
    for a in d.query("status=='complete'").itertuples():
        T=np.array([[getattr(a,k+str(i))for i in [1,2,3]]for k in ['large','mid','small']])
        assert abs(lp(T)-a.emin)<1e-7
    from day import test
    test()
    run()
if __name__=='__main__':audit()
