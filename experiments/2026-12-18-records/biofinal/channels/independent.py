"""Cross-check frozen channel forecasts starting at the 121 original UHN files.
Supply an NWB directory with 000.nwb ... 120.nwb. Run without python -O.
Uses alternate edge detection, bin indexing, augmented QR and nonnegative fits.
"""
import argparse
from pathlib import Path
import numpy as np,pandas as pd,h5py,hashlib
from scipy.linalg import lstsq
from scipy.optimize import nnls
base=Path(__file__).resolve().parent
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('nwb',type=Path,help='folder with the 121 original NWB recordings')
parser.add_argument('--voltage',type=Path,default=base.parent/'voltage',help='folder with steps.csv and manifest.csv')
parser.add_argument('--out',type=Path,default=base/'audit.csv',help='output file for checked scores')
args=parser.parse_args()
v=args.voltage
if not __debug__:raise RuntimeError('Run without optimisation to enable the independent checks.')
clerx=pd.read_csv(base/'currents.csv')
train=clerx[['y'+str(t) for t in range(10,200,5)]].values/1000
def ridge(X,l):
 n=X.shape[1]
 W,_,rank,_=lstsq(np.r_[X,np.eye(n)*np.linalg.norm(X)*l**.5],np.r_[train[:,10:],np.zeros((n,28))],lapack_driver='gelsy')
 assert rank==n
 return W
one=ridge(train[:,9:10],.01)
pair=ridge(train[:,[6,9]],.00001)
multi=ridge(train[:,:10],0)
av=ridge(train[:,[6,9]].mean(1,keepdims=True),.00001)
smooth=np.column_stack([nnls(train[:,[6,9]],y)[0] for y in train[:,10:].T])
s=pd.read_csv(v/'steps.csv')
a=pd.read_csv(base/'scale_free.csv')
res=[]
for f in pd.read_csv(v/'manifest.csv').itertuples():
 source=args.nwb/(f.file[1:]+'.nwb')
 assert hashlib.sha256(source.read_bytes()).hexdigest()==f.sha256
 with h5py.File(source) as h:
  inp={u.attrs['sweep_number']:u for u in h['stimulus/presentation'].values()}
  resp={u.attrs['sweep_number']:u for u in h['acquisition'].values()}
  assert len(inp)==len(h['stimulus/presentation']) and len(resp)==len(h['acquisition']) and inp.keys()==resp.keys()
  additional=next(iter(inp.values()))['data'].attrs['unit']=='volts'
  legal=[]
  for i,u in inp.items():
   fs=int(u['starting_time'].attrs['rate']);n=round(fs*.02)
   xx=u['data'][:].astype(float);b=np.median(xx[:n]);floor=np.percentile(xx,10)
   if b-floor<=5:continue
   # Thresholded edges
   ix=np.flatnonzero(xx<(b+floor)/2);lo=ix.min();hi=ix.max()+1
   if hi-lo<.3*fs or hi+round(.22*fs)>len(xx) or lo<n:continue
   pr=xx[lo-n:lo];step=xx[lo+n:hi-n]
   size=np.median(pr)-np.median(step)
   if size<=5 or size<10*max(np.std(pr),np.std(step)) or abs(np.median(xx[hi:hi+round(.2*fs)])-np.median(pr))>.05*size:continue
   legal.append((-size,i,lo,hi))
  selected=[]
  for item in sorted(legal):
   if not selected or item[0]-selected[-1][0]>5:selected.append(item)
   if len(selected)==3:break
  data=a if additional else s
  expected=data[data.file==f.file].sort_values('rank')
  assert expected.sweep.tolist()==[x[1] for x in selected],(f.file,selected,expected.sweep.tolist())
  X=[];scale=[]
  for z,(_,i,lo,hi) in enumerate(selected):
   if not additional:assert (lo,hi)==tuple(expected.iloc[z][['onset','release']])
   fs=int(inp[i]['starting_time'].attrs['rate'])
   assert fs==inp[i]['starting_time'].attrs['rate']==resp[i]['starting_time'].attrs['rate']
   assert inp[i]['starting_time'][()]==resp[i]['starting_time'][()]
   n=round(fs*.02)
   y=resp[i]['data'][:].astype(float)
   b=np.median(y[lo-n:lo]);scale.append(abs(b-np.median(y[hi-n:hi])))
   t=np.arange(len(y)-hi)*1000
   index=np.searchsorted(t,np.arange(10,205,5)*fs)
   X.append([np.mean(b-y[hi+l:hi+r]) for l,r in zip(index,index[1:])])
  X=np.array(X)
  if additional:
   X/=np.median(scale)
   assert np.max(abs(X-expected.loc[:,'t10':].values))<1.e-9
  x=X[:,[6,9]];j=np.arange(1,29)
  l=x[:,1:2]
  y=X[:,10:]
  ratio=np.maximum(0,np.minimum(1,np.divide(l,x[:,:1],out=np.zeros_like(l),where=x[:,:1]!=0)))
  pred=dict(last=l@one,pair=x@pair,ten=X[:,:10]@multi,mean=x.mean(1,keepdims=True)@av,smooth=x@smooth,exp=l*ratio**(j/3),keep=l,rest=0)
  res.append(dict(unit=f.file,extra=additional,**{k:np.mean(np.abs(y-w)) for k,w in pred.items()}))
df=pd.DataFrame(res).set_index('unit')
assert df.index.is_unique and len(df)==121 and df.extra.sum()==30
df.to_csv(args.out)
for extra,g in df.groupby('extra'):
 g=g.drop(columns='extra')
 q=pd.read_csv(base/('scale_free_scores.csv' if extra else 'rival_scores.csv')).set_index('unit')
 d=q.loc[g.index,g.columns]
 assert np.max(np.abs(d.values-g.values))<1.e-8
 print('extra',extra,'n',len(g),'max discrepancies',abs(d-g).max().to_dict())
 print(pd.DataFrame({'mae':g.mean(),'pair wins':g.gt(g.pair,axis=0).sum()}))
 print('exceptions',g.index[g.pair>=g['last']].tolist(),'reduction',100*(1-g.pair.mean()/g['last'].mean()))
