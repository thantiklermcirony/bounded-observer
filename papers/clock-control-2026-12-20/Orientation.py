"""Common orientation test on joint GWTC-4.0 samples. See ORIENTATION.md.
Compact result from directions.npz by default. Use --samples PATH to
rebuild from the quartic HDF5 files. For public data only see Events.py.
"""
from pathlib import Path
import sys, hashlib, argparse
import numpy as np
from scipy.spatial.transform import Rotation
from scipy.special import ndtri
from scipy.stats import qmc

HERE=Path(__file__).resolve().parent
FACTORS=np.array([.75,1.,1.5])
SPACES=np.array([10.,20.,30.,40.])
B=SPACES**2/(12*.1973269804**2)
MODELS=np.r_[B*7/20]
SPLIT=256
SPECS=[(8,35741),(9,96778)]
def rotations():
    # Haar rotation from a normal unit quaternion, two independent scrambles.
    r=np.concatenate([Rotation.from_quat(ndtri(qmc.Sobol(d=4,seed=seed,scramble=True).random_base2(N))).as_matrix() for N,seed in SPECS])
    assert np.max(abs(np.linalg.det(r)-1))<1e-12
    return r

def one(path,knots):
    import h5py
    with h5py.File(path,'r') as f:
        key,=[k for k in f if k.startswith('mdr_alpha4')]
        ds=f[key]
        assert ds['priors/analytic/A_eff'][()][0].startswith(b'Uniform(')
        s=ds['posterior_samples'][:]
    x=s['A_alpha']*1e24
    weights=s['weights']
    assert np.all(np.isfinite(weights)) and np.all(weights>=0)
    w=weights/np.sum(weights)
    ra,dec=s['ra'],s['dec']
    n=np.array([np.cos(ra)*np.cos(dec),np.sin(ra)*np.cos(dec),np.sin(dec)]).T
    assert np.allclose(np.sum(n*n,axis=1),1)
    h=np.sqrt(np.average((x-np.average(x,weights=w))**2,weights=w)/(1-np.sum(w*w)))*np.sum(w*w)**.2
    hs=FACTORS*h
    den=np.exp(-.5*(x[None,:]/hs[:,None])**2)@w
    control=np.exp(-.5*((x[None,None,:]+MODELS[None,:,None])/hs[:,None,None])**2)@w/den[:,None]
    # Companion file for a direct test at exact released knots, in physical units.

    z=np.exp(-.5*((x[None,:]-knots[:,None])/h)**2)
    density=(z@w)/(np.sqrt(2*np.pi)*h)
    mins=np.full((3,4),np.inf)
    rotations_all=rotations()
    result=np.empty((len(hs),len(B),len(rotations_all)))
    for a in range(0,len(rotations_all),32):
        # Use one sky draw per posterior row. Cubic formula is even in n.
        r=rotations_all[a:a+32]
        g=np.zeros((len(r),len(n)))
        for j in range(3):
            v=r[:,:,j]@n.T
            v*=v
            g+=v*v
        g-=.25
        assert np.min(g)>=1/12-1e-10 and np.max(g)<=.75+1e-10
        for k,b in enumerate(B):
            t=g*b+x[None,:]
            t*=t
            for i,scale in enumerate(hs):
                kernel=t*(-.5/scale**2)
                np.exp(kernel,out=kernel)
                score=kernel@w
                result[i,k,a:a+len(r)]=score/den[i]
                mins[i,k]=min(mins[i,k],np.min(score**2/((kernel*kernel)@(w*w))))
    assert np.all(result>0) and np.all(np.isfinite(result))
    return dict(knots=knots,density=density,mins=mins,joint=result,control=control,h=h,draws=len(x),sha=hashlib.sha256(path.read_bytes()).hexdigest())

def curves(path):
    import tarfile
    if hashlib.sha256(path.read_bytes()).hexdigest()!='09e98eaed4360f7f645be6c39329a4e32a309fe65c9a86db14b76483e832490e':raise ValueError('Unexpected MDR.tar.gz')
    out={}
    with tarfile.open(path,'r|gz') as z:
        for t in z:
            if not (t.name.startswith("MDR/pdfs/") and t.name.endswith("_alpha_4p0_pdf.dat")):continue
            if 'GW231123_135430' in t.name:continue
            ev=t.name.split('/')[-1][4:-len('_alpha_4p0_pdf.dat')]
            a,p=np.loadtxt(z.extractfile(t))
            a*=1e24
            p*=1e-24
            idx=np.searchsorted(np.cumsum(p)/sum(p),np.linspace(.02,.98,17))
            out[ev]=(a[idx],p[idx],t.name.split('/')[2])
    assert len(out)==83
    return out

def assemble(cache,curve):
    ids=sorted(curve)
    parts=[]
    for key in ids:
        with np.load(cache/(key+'.npz'),allow_pickle=False) as f:
            parts.append({field:f[field] for field in f.files})
    return combine(curve,parts)

def combine(curve,parts):
    ids=sorted(curve)
    arr={k:np.stack([u[k] for u in parts]) for k in parts[0]}
    published=np.array([curve[i][1] for i in ids])
    assert np.array_equal(arr['knots'],np.array([curve[i][0] for i in ids]))
    arr.update(ids=np.array(ids),early=np.array([curve[i][2]=='GWTC-3' for i in ids]),published=published)
    return arr

def reproduce(source,archive):
    from concurrent.futures import ThreadPoolExecutor
    lines=curves(archive)
    def estimate(ev):
        return one(source/('mdr_'+ev+'_alpha_4p0.h5'),lines[ev][0])
    with ThreadPoolExecutor(max_workers=2) as pool:
        parts=list(pool.map(estimate,sorted(lines)))
    return combine(lines,parts)

def compact_control(path):
    # The more coarsely sampled public likelihood ratio table gives
    # a separate aggregate check at the four mean coefficients.
    x,y,z=np.loadtxt(path,delimiter=',',skiprows=1).T
    return np.exp(np.interp(-MODELS,x,y+z))

def ratio(a,early):
    joint=np.prod(a,axis=0)
    first=np.prod(a[early],axis=0)
    second=np.prod(a[~early],axis=0)
    return dict(common=joint.mean(axis=-1),
                independent=np.prod(a.mean(axis=-1),axis=0),
                lower=np.quantile(joint,.05,axis=-1),
                upper=np.quantile(joint,.95,axis=-1),
                earlier=first.mean(axis=-1),
                later=second.mean(axis=-1),
                next=joint.mean(axis=-1)/first.mean(axis=-1))

def summary(arr,baseline):
    a=arr['joint']
    early=arr['early']
    assert a.shape==(83,3,4,768) and early.sum()==43 and len(set(arr['ids']))==83
    assert (a>0).all() and np.isfinite(a).all()
    err=abs(arr['density']/arr['published']-1)
    assert err.shape==(83,17)
    print('GWTC-4 quartic joint check. 43 earlier plus 40 later. Ratios relative to zero.')
    print('Sample rows',arr['draws'].sum(),'density knots',err.size,'max relative error %.2g'%err.max())
    assert err.max()<1e-8
    print('Smallest effective kernel count by spacing at central bandwidth',
          *(round(x,1) for x in np.min(arr['mins'][:,1],axis=0).tolist()))
    c=np.prod(arr['control'][:,1],axis=0)
    r=ratio(a[...,SPLIT:],early)
    repeat=ratio(a[...,:SPLIT],early)
    print('Spacing in micrometres. Released mean, reconstructed mean, independent, shared, orientation percentiles 05 and 95.')
    for j,space in enumerate(SPACES):
        print('%2d'%space,*('%.6g'%v for v in [baseline[j],c[j],*(r[k][1,j] for k in ('independent','common','lower','upper'))]))
    print('Spacing, earlier 43, later 40 alone, later 40 after earlier orientation weighting.')
    for j,space in enumerate(SPACES):
        print('%2d'%space,*('%.6g'%r[k][1,j] for k in ('earlier','later','next')))
    print('Shared orientation. Spacing, bandwidth factors 0.75 1 1.5 on 512 rotations, repeat on 256 rotations.')
    for j,space in enumerate(SPACES):
        print('%2d'%space,*('%.6g'%v for v in [*r['common'][:,j],*repeat['common'][:,j]]))
    print('Largest absolute discrepancy, two scrambles %.6g'%np.max(abs(r['common']-repeat['common'])))
    # This was the width-selected pilot. The first calculation used the
    # conversion factor alone. Here the released weights apply throughout.
    pilot=np.isin(arr['ids'],['GW231224_024321','GW230627_015337','GW230731_215307','GW191204_171526'])
    assert pilot.sum()==4
    y=ratio(a[pilot,...,SPLIT:],early[pilot])
    print('Corrected four-event pilot, shared ratios',*('%.6g'%v for v in y['common'][1]))
    np.testing.assert_allclose(y['common'][1],[1.17607661,1.01746549,.26498262,.02908555],atol=1e-7,rtol=0)
    np.testing.assert_allclose(c,baseline,atol=1e-4,rtol=1e-3)

if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions.')
    parser=argparse.ArgumentParser()
    parser.add_argument('--samples',type=Path,help='Folder with the 83 HDF5 files and MDR.tar.gz')
    args=parser.parse_args()
    with np.load(HERE/'directions.npz',allow_pickle=False) as f:
        arr={k:f[k] for k in f.files}
    summary(arr,compact_control(HERE/'GWTC4-quartic.csv'))
    if args.samples:
        test=reproduce(args.samples,args.samples/'MDR.tar.gz')
        for key in arr:
            if arr[key].dtype.kind=='f':
                np.testing.assert_allclose(test[key],arr[key],atol=1e-11,rtol=1e-8)
            else:assert np.array_equal(test[key],arr[key]),key
        print('All 83 source hashes, released density controls and joint calculations match.')
