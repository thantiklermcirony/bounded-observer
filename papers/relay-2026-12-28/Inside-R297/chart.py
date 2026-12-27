"""Data for the offline laboratory. All inputs are model choices."""
from split import mp, mixture, f, branch


def samples():
    mp.mp.dps=130
    q,t=mp.mpf('.5'),mp.mpf('.8')
    p0=mp.mpf(1)/3
    rows, pairs, gaps=[],[],[]
    for m in range(10):
        if 1<=m<=8:
            nodes,weights=mixture(m,q,t)
        def moment(j):
            if m==0: return mp.mpf(0)
            if m==9: return branch(q,t**j)
            return sum(w*x**j for w,x in zip(weights,nodes))
        p=p0*(1-moment(1))
        cov=p0**2*(moment(2)-moment(1)**2)
        pairs.append([float(p),float(p*p),float(p*p+cov),float(cov)])
        curve=[]
        for j in range(1,21):
            a=q*q*f(q*q,t**j if m else mp.mpf(0))
            b=(q*f(q,moment(j)))**2
            if m in (0,9) or j<=2*m:
                assert abs(b-a)<mp.mpf('1e-80')
                b=a
            else:
                assert b>a
            curve.append([float(a),float(b),float(b-a)])
        rows.append(curve)
        if 1<=m<=8: gaps.append(curve[2*m][2])
    return {'rows':rows,'pairs':pairs,'gaps':gaps}
