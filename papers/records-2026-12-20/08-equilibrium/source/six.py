"""Use one fixed drift and six sign probabilities. No angle calibration,
pulse duration, direction derivative, detector flux or temperature input.
The data generator uses an independent sphere quadrature.
"""
import csv
import numpy as np
from hemisphere import readings,fit,relative,SITES,H0,V,PLANES
from match import read,clock
w=np.array([.34,.31,.37])
a=PLANES
assert np.min(abs(a@w))>1.e-6

def predicted(G):
    C=np.linalg.inv(G)
    forms=np.einsum("ni,ij,nj->n",a,C,a)
    b=a@w/np.sqrt((1-w@G@w)*forms+(a@w)**2)
    return (2+3*b-b**3)/4

def recover(P):
    b=2*np.sin(np.arcsin(2*P-1)/3)
    with np.errstate(invalid="ignore",divide="ignore"):
        y=(a[:6]@w)**2*(1/b**2-1)
        B=fit(y)
    ok=np.all(np.isfinite(B),axis=(1,2)) & np.all(b>0,axis=1)
    B=B[ok]
    B=B[np.linalg.eigvalsh(B)[:,0]>0]
    inv=np.linalg.inv(B)
    r=np.einsum("i,nij,j->n",w,inv,w)
    return inv/(1+r[:,None,None])

def run():
    rows=[]
    rng=np.random.default_rng(164)
    refs=read('clock-data')
    for site,x in enumerate(SITES):
        N=np.exp(x@[.11,-.08,.07])
        gate=[r for r in refs if int(r['target'])==site and float(r['step'])==1/1024]
        clock_g=fit(np.array([clock(r) for r in gate]))
        for name,h in [('clear',H0),('medium',H0+.35*np.outer(V,V))]:
            g=N*N*h
            p=readings(g,a,np.tile(w,(len(a),1)),[1.])[:,0,0]
            result=recover(p[None,:6])[0]
            held=max(abs(predicted(result)[6:]-p[6:]))
            err=relative(result,g)
            diff=relative(result,clock_g)
            assert max(abs(predicted(g)-p))<1e-11 and held<1e-10 and err<1e-10
            assert diff<5e-8 if name=='clear' else .26<diff<.261
            print(site,name,"form %.6g held %.6g clock %.7g"%(err,held,diff))
            # Four times as many counts per plane as a two-radii, two-sign
            # fit. All three protocols now use 24*n trials in each fit.
            for n in [10000,100000,1000000]:
                sample=rng.binomial(4*n,p[:6],size=(1000,6))/(4*n)
                fitted=recover(sample)
                invalid=1000-len(fitted)
                median,hi=np.quantile(relative(fitted,g),[.5,.95])
                print(4*n,'per plane invalid',invalid,'median %.6g p95 %.6g'%(median,hi))
                assert invalid<20 and median<.1
                row=dict(site=site,world=name,shots_per_plane=4*n,total=24*n,
                         invalid=invalid,median=median,p95=hi,metric_error=err,
                         clock_gap=diff,heldout_probability_gap=held)
                for i,pi in enumerate(p): row[f'p{i+1}']=pi
                for i in range(3):
                    for j in range(i,3):row[f'g{i+1}{j+1}']=result[i,j]
                rows.append(row)
    with open("six.csv","w",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print("PASS  6 fit planes and 4 extra checks, 12000 synthetic fits.")
if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions")
    run()
