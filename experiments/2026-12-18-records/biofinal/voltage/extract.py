"""Build the offline voltage analysis from the published CC0 assets, no clinical metadata."""
import csv,json,sys,hashlib,urllib.request as web
from pathlib import Path
import h5py,numpy as np,pandas as pd
from collections import Counter
ROOT=Path(__file__).resolve().parent
def raw_file(directory,r):
 path=directory/(r['file'][1:]+'.nwb')
 if not path.exists() and '--download' in sys.argv:
  directory.mkdir(exist_ok=True,parents=True)
  b=r['blob']
  urls=['https://dandiarchive.s3.amazonaws.com/blobs/'+b[:3]+'/'+b[3:6]+'/'+b,'https://api.dandiarchive.org/api/assets/'+r['asset_id']+'/download/']
  for url in urls:
   try:
    data=web.urlopen(url,timeout=80).read()
    assert hashlib.sha256(data).hexdigest()==r['sha256']
    path.write_bytes(data)
    break
   except Exception as e:print(type(e).__name__)
 assert hashlib.sha256(path.read_bytes()).hexdigest()==r['sha256']
 return path
def process(q,ident):
 T=list(q['stimulus/presentation'].values())
 V=list(q['acquisition'].values())
 vv={int(v.attrs['sweep_number']):v for v in V}
 ss={int(v.attrs['sweep_number']):v for v in T}
 issues=Counter()
 if len(vv)!=len(V) or len(ss)!=len(T):return [],{'duplicate_sweep_label':1}
 options=[]
 for k,s in sorted(ss.items()):
  if k not in vv:issues['unmatched']+=1;continue
  v=vv[k]
  if (s['data'].attrs['unit'],v['data'].attrs['unit'])!=('amperes','volts') or s['data'].attrs['conversion']!=1e-12 or v['data'].attrs['conversion']!=.001:
   issues['units']+=1;continue
  fs=float(s['starting_time'].attrs['rate'])
  if fs<5000 or fs!=v['starting_time'].attrs['rate'] or len(s['data'])!=len(v['data']) or float(v['starting_time'][()])!=float(s['starting_time'][()]):
   issues['timing']+=1;continue
  x=s['data'][:].astype(float)
  d=np.diff(x);lo=int(np.argmin(d))+1;hi=int(np.argmax(d))+1
  n=round(.020*fs);t=round(.220*fs)
  if not np.isfinite(x).all() or lo<n or hi-lo<.3*fs or len(x)-hi<t:
   issues['not_eligible_negative']+=1;continue
  pre=x[lo-n:lo];step=x[lo+n:hi-n];post=x[hi:hi+round(.2*fs)]
  amp=np.median(pre)-np.median(step)
  if amp<=5 or amp<10*max(np.std(pre),np.std(step)) or abs(np.median(post)-np.median(pre))>.05*amp:
   issues['drive']+=1;continue
  options.append((amp,k,v,x,lo,hi,fs))
 picked=[]
 for elem in sorted(options,key=lambda e:(-e[0],e[1])):
  if any((r[0]-elem[0])<=5 for r in picked):continue
  picked.append(elem)
  if len(picked)==3:break
 return picked,dict(issues)
def main(folder):
 allrows=[];waves={};screen=[]
 for r in csv.DictReader((ROOT/'manifest.csv').open()):
  name=r['file']
  with h5py.File(raw_file(folder,r)) as q:
   picked,issues=process(q,name)
   nsw=len(q['stimulus/presentation'])
   reason='selected' if len(picked)==3 else ('unit_mismatch' if issues.get('units',0)==nsw else 'fewer_than_three')
   if len(picked)==3:
    for j,(amp,k,v,x,lo,hi,fs) in enumerate(picked):
     n=round(fs*.02);m=round(fs*.22)
     z=v['data'][:]
     assert np.isfinite(z).all()
     key=name+'_'+str(j)
     # Include enough trailing samples for every requested bin width.
     vpre=z[lo-n:lo];ipre=x[lo-n:lo]
     vsec=z[hi-n:hi+m];isec=x[hi-n:hi+m]
     waves[key]=np.stack([np.r_[vpre,vsec],np.r_[ipre,isec]]).astype('<f4')
     assert np.array_equal(waves[key][0],np.r_[vpre,vsec])
     assert np.array_equal(waves[key][1],np.r_[ipre,isec])
     baseline=np.median(ipre);post=x[hi:hi+round(fs*.2)]
     allrows.append([name,j,k,fs,lo,hi,n,amp,int(np.count_nonzero(np.diff(x))==2),baseline,np.std(ipre),np.std(x[lo+n:hi-n]),np.median(post),np.std(post),np.max(abs(post-baseline)),hashlib.sha256(waves[key].tobytes()).hexdigest()])
   screen.append([name,nsw,len(picked),reason,json.dumps(issues,sort_keys=True)])
 pd.DataFrame(screen,columns='file n_sweeps n_selected_at_most_3 result sweep_exclusions'.split()).to_csv(ROOT/'screen.csv',index=False)
 tab=pd.DataFrame(allrows,columns='file rank sweep Hz onset release n20 amp exact pre_i sd_pre_i sd_step_i post_i sd_post_i max_post_change sha256'.split())
 tab.to_csv(ROOT/'steps.csv',index=False)
 np.savez_compressed(ROOT/'windows.npz',**waves)
 print(Counter(row[3] for row in screen))
 print(tab.groupby('file').exact.min().value_counts())
 print(tab.describe().loc[['min','50%','max'],['Hz','amp','sd_pre_i','sd_step_i','sd_post_i','max_post_change']].round(3))
if __name__=='__main__':
 args=[Path(x) for x in sys.argv[1:] if not x.startswith('--')]
 main(args[0] if args else ROOT/'nwb')
