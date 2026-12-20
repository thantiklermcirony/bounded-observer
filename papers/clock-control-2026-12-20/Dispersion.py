"""GWTC-4.0 II, section 3.1, quartic term only. See DISPERSION.md.
Default: recompute the inferences from our compact log-likelihood table.
Optional: python -B Dispersion.py --archive path/to/MDR.tar.gz
checks it against the official release without extracting or running files.
"""
import argparse
from pathlib import Path
import hashlib
import re
import tarfile
from io import BytesIO
import numpy as np
from scipy.integrate import cumulative_trapezoid

ARCHIVE = "09e98eaed4360f7f645be6c39329a4e32a309fe65c9a86db14b76483e832490e"
HERE = Path(__file__).resolve().parent
TABLE = HERE/"GWTC4-quartic.csv"
HBARC = 0.1973269804  # eV micrometres
G = 7/20

def load_release(path):
    with open(path,"rb") as f:
        digest=hashlib.sha256()
        for block in iter(lambda:f.read(1<<20),b""):digest.update(block)
    if digest.hexdigest()!=ARCHIVE:
        raise ValueError("Expected the MDR archive from LIGO-P2600129-v2.")
    events={}
    skip=[]
    with tarfile.open(path,"r|gz") as f:
        for t in f:
            if not (t.isfile() and t.name.startswith("MDR/pdfs/") and "_alpha_4p0" in t.name):
                continue
            if "GW231123_135430" in t.name:
                skip.append(t.name)
                continue
            match=re.fullmatch(r"MDR/pdfs/GWTC-([34])/mdr_(GW[0-9_]+)_alpha_4p0_pdf.dat",t.name)
            assert match,t.name
            run,ev=match.groups()
            assert ev not in events
            x,l=np.loadtxt(BytesIO(f.extractfile(t).read()))
            x=x*1e24
            assert len(x)==len(l)==10000 and np.all(np.diff(x)>0)
            assert np.all(l>=0) and np.all(np.isfinite(l)) and np.interp(0,x,l)>0
            events[ev]=run,x,l/np.interp(0,x,l)
    assert len(skip)==2 and len(events)==83 and sum(r=="3" for r,_,_ in events.values())==43
    return [events[k] for k in sorted(events)]

def logcurves(data,x):
    y={"3":np.zeros_like(x,dtype=float),"4":np.zeros_like(x,dtype=float)}
    for r,v,l in data:
        assert v[0]<=x[0] and v[-1]>=x[-1]
        values=np.interp(x,v,l)
        assert np.all(values>0)
        y[r]+=np.log(values)
    return np.array([x,y["3"],y["4"]])

def aggregated(data):
    return logcurves(data,np.arange(-7500,4001,2,dtype=float))

def cdf(x,y):
    a=cumulative_trapezoid(y,x,initial=0.)
    assert a[-1]>0
    return a/a[-1],a[-1]

def interval(x,lp):
    p,_=cdf(x,np.exp(lp))
    return np.r_[np.interp([.05,.5,.95],p,x),np.interp(0,x,p)]

def prior_results(table,limit,power):
    x,early,late=table
    assert power in (1,2) and x[0]<=-limit<0<=x[-1]
    # Flat in u = B or sqrt(B), the latter proportional to the spacing.
    # The prior normalization cancels. Earlier data alone set the weights
    # for the later predictive ratio. Both runs constrain the upper limit.
    u=np.linspace(0,limit**(1/power),60001)
    B=np.minimum(u**power,float(limit))
    first,second=(np.exp(np.interp(-B,x,l)) for l in (early,late))
    p,norm=cdf(u,first*second)
    ratio=norm/cdf(u,first)[1]
    b90=np.interp(.90,p,u)**power
    return b90,HBARC*np.sqrt(12*b90/G),ratio

def compare(table):
    x,early,late=table
    both=early+late
    assert all(abs(np.interp(0,x,l))<1e-9 for l in (early,late))
    print("A4 in eV^-2. Percentiles 5, 50, 95 and probability below zero.")
    for name,l in zip(("First 43","Later 40","Combined"),(early,late,both)):
        a,b,d,p=interval(x,l)
        print("%s: %.2f %.2f %.2f %.5f"%(name,a,b,d,p))
    a,b,d,p=interval(x,both)
    assert abs(a+620.55)<0.2 and abs(d-187.18)<0.2 and abs(p-.82464)<.0001
    print("Common coefficient model with -A4 between 0 and 7500 eV^-2.")
    limits=(500,1500,7500)
    results={(limit,power):prior_results(table,limit,power)
             for limit in limits for power in (1,2)}
    for power in (1,2):
        b90,space,ratio=results[7500,power]
        print("Flat in %s: B90 %.2f, a90 %.3f micrometres, later predictive ratio %.5f"%
              (("B","spacing")[power-1],b90,space,ratio))
    for a in (10,20,30,40,50):
        v=-G*(a/HBARC)**2/12
        print("Spacing %d micrometres: common A4 %.2f, likelihood relative to zero %.6g"%
              (a,v,np.exp(np.interp(v,x,both))))
    peak=np.argmax(both)
    print("Combined compact grid peak: A4 %.2f eV^-2, likelihood relative to zero %.6f"%
          (x[peak],np.exp(both[peak])))
    print("Prior sensitivity. Bmax in eV^-2. Each pair gives a90 in micrometres and later predictive ratio.")
    for limit in limits:
        _,a1,r1=results[limit,1]
        _,a2,r2=results[limit,2]
        print("Bmax %d: flat in B %.3f %.5f, flat in spacing %.3f %.5f"%
              (limit,a1,r1,a2,r2))

def independent_angles(data,spacings,n):
    # An independent isotropic direction for each event, unrelated to the
    # waveform nuisance parameters. This does not fit a common orientation.
    # Reflections and swapping axes reduce the solid angle to a rectangle.
    nodes,weights=np.polynomial.legendre.leggauss(n)
    z=(nodes[:,None]+1)/2
    phi=(np.arange(n)[None,:]+.5)*(np.pi/4)/n
    g=z**4+(1-z*z)**2*(np.cos(phi)**4+np.sin(phi)**4)-.25
    w=weights[:,None]/(2*n)
    np.testing.assert_allclose([np.sum(w*np.ones_like(g)),np.sum(w*g),
                                np.sum(w*(g-G)**2)],[1,G,16/525],atol=1e-12,rtol=0)
    ratios=[]
    for a in spacings:
        coeff=-g*(a/HBARC)**2/12
        lo,hi=coeff.min(),coeff.max()
        logs=[]
        for _,x,l in data:
            assert x[0]<=lo<=hi<=x[-1]
            mean=np.sum(w*np.interp(coeff,x,l))
            assert mean>0
            logs.append(np.log(mean))
        ratios.append(np.exp(sum(logs)))
    return np.array(ratios)

def replay(path,table):
    data=load_release(path)
    np.testing.assert_allclose(aggregated(data),table,atol=2e-9,rtol=0.)
    x=np.linspace(max(v[0] for _,v,l in data),min(v[-1] for _,v,l in data),120001)
    _,a,b=logcurves(data,x)
    v=interval(x,a+b)
    u=interval(table[0],table[1]+table[2])
    assert max(abs(u[:3]-v[:3]))<.02 and abs(u[3]-v[3])<.00002
    print("83 released curves matched. Full intersection comparison:",*(f"{z:.5f}" for z in v))
    # Outer envelope allowing a separate freely chosen direction for each
    # event. This is intentionally looser than a common grid orientation.
    print("Log likelihood ratio range with unconstrained directions, using marginalized curves.")
    for space in (10,20,30,40,50,60,70):
        z=(space/HBARC)**2/12
        lo,hi=-3*z/4,-z/12
        assert x[0]<lo<hi<x[-1]
        bounds=[]
        for _,v,l in data:
            values=np.r_[l[(v>lo)&(v<hi)],np.interp([lo,hi],v,l)]
            bounds.append(np.log([values.min(),values.max()]))
        lower,upper=np.sum(bounds,axis=0)
        print("%d micrometres: %.3f to %.3f"%(space,lower,upper))
    spacings=(10,20,30,40,50)
    ratios=independent_angles(data,spacings,96)
    np.testing.assert_allclose(independent_angles(data,spacings,48),ratios,rtol=1e-4,atol=0)
    print("Independent isotropic directions per event. G mean 7/20, variance 16/525 checked.")
    print("96 by 96 angular grid. Ratios agree with 48 by 48 within relative 0.0001.")
    for space,ratio in zip(spacings,ratios):
        print("%d micrometres: product of event-averaged likelihoods relative to zero %.6g"%
              (space,ratio))

if __name__=="__main__":
    if not __debug__:raise SystemExit("Enable assertions.")
    cli=argparse.ArgumentParser()
    cli.add_argument("--archive",type=Path)
    args=cli.parse_args()
    table=np.loadtxt(TABLE,delimiter=",",skiprows=1).T
    assert table.shape==(3,5751) and np.array_equal(table[0],np.arange(-7500,4001,2))
    compare(table)
    if args.archive:replay(args.archive,table)
