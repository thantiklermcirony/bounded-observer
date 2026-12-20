"""Independent exact calculation for the 91 main files and direct checks against raw assets."""
import hashlib,sys
from fractions import Fraction as F
from pathlib import Path
from itertools import permutations,combinations
import numpy as np,pandas as pd
from statistics import median
root=Path(__file__).resolve().parent

def check_raw(folder,steps,z):
 import h5py
 files=pd.read_csv(root/'manifest.csv')
 for entry in files.itertuples(index=False):
  path=folder/(entry.file[1:]+'.nwb')
  assert hashlib.sha256(path.read_bytes()).hexdigest()==entry.sha256
  s=steps[steps.file==entry.file]
  with h5py.File(path) as f:
   if len(s)==0:
    assert all(x['data'].attrs['unit']!='amperes' or x['data'].attrs['conversion']!=1e-12 for x in f['stimulus/presentation'].values())
    continue
   assert len(s)==3
   source=lambda where,num:next(v for v in f[where].values() if v.attrs['sweep_number']==num)
   for item in s.itertuples(index=False):
    v=source('acquisition',item.sweep)
    i=source('stimulus/presentation',item.sweep)
    assert v['starting_time'].attrs['rate']==item.Hz==i['starting_time'].attrs['rate']
    n=item.n20
    ic=i['data'][:].astype(float)
    vc=v['data'][:].astype(float)
    lo=item.onset;hi=item.release
    # Independent threshold rather than derivative identifies the interval.
    threshold=(np.median(ic[:n])+np.median(ic[lo:hi]))/2
    edges=np.flatnonzero(ic<threshold)
    assert (edges[0],edges[-1]+1)==(lo,hi)
    left=np.stack([vc,ic])
    a=left[:,lo-n:lo];b=left[:,hi-n:hi+round(.220*item.Hz)]
    assert np.array_equal(np.hstack([a,b]),z[item.file+'_'+str(item.rank)])
 print('All raw SHA-256 hashes and 273 selected waveform pairs and release edges checked.')

def exact(a,n,hz,marks):
 d=round(hz*.001)
 start=2*n
 w=a[start-d:start+((len(a)-start)//d)*d].reshape(-1,d)
 # Each stored 32-bit float lies exactly on the binary64 grid. Sum with a
 # common power of two, then use exact fractions for interpolated timings.
 values=[]
 for k in w:
  values.append(sum(F(float(x)) for x in k)/d)
 times=[]
 for m in marks:
  i=next(k for k,x in enumerate(values) if x>=m)
  assert i>=1
  frac=(m-values[i-1])/(values[i]-values[i-1])
  times.append((F(i)-F(3,2)+frac)*F(1000*d,hz))
 return times

def verify():
 z=np.load(root/'windows.npz',allow_pickle=False)
 steps=pd.read_csv(root/'steps.csv')
 if len(sys.argv)>1:check_raw(Path(sys.argv[1]),steps,z)
 t=pd.read_csv(root/'timings.csv').query("setting=='main'")
 results=pd.read_csv(root/'results.csv').query("setting=='main'").set_index('file')
 cert=[];diff=[];t0=[]
 for f,g in steps.groupby('file'):
  hz=int(g.Hz.iloc[0]);n=int(g.n20.iloc[0])
  x=[z[f+'_'+str(i)][0] for i in range(3)]
  b=median(F(median(list(map(float,v[:n])))) for v in x)
  change=min(b-F(median(list(map(float,v[n:2*n])))) for v in x)
  marks=[b-change*F(i,4) for i in (3,2,1)]
  T=[exact(v,n,hz,marks) for v in x]
  sub=t[t.file==f].pivot(index='rank',columns='mark',values='t_ms')
  t0.append(np.max(abs(np.array(T,dtype=float)-sub.to_numpy())))
  # Enumerate 9 rectangles and all derangements of a length-three matching.
  four=max(abs(T[i][j]+T[k][l]-T[i][l]-T[k][j])/4 for i,k in combinations(range(3),2) for j,l in combinations(range(3),2))
  lines=[(sum(T[i][u[i]]-T[i][v[i]] for i in range(3))/6,u,v)
    for u in permutations(range(3)) for v in permutations(range(3)) if all(j!=k for j,k in zip(u,v))]
  six,pos,neg=max(lines)
  found=results.loc[f]
  diff.append(max(abs(float(four)-found.four),abs(float(six)-found.six),abs(float(max(four,six))-found.minimum)))
  cert.append([f,str(four),str(six),float(four),float(six),int(six>four),''.join(str(x+1) for x in pos),''.join(str(x+1) for x in neg)])
 c=pd.DataFrame(cert,columns='file four_exact six_exact four_ms six_ms six_strict six_positive_marks_1based six_negative_marks_1based'.split())
 c.to_csv(root/'certificates.csv',index=False)
 print('Independent rational check,',len(c),'tables. Max differences',max(t0),'ms on arrivals,',max(diff),'ms on extrema.')
 assert max(t0)<1e-8 and max(diff)<1e-8 and len(c)==91
 print(c.query('six_strict==1').to_string(index=False))
if __name__=='__main__':verify()
