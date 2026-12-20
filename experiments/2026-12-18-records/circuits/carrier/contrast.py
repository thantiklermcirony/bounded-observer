"""Secondary one-dimensional probes and within-job time separation."""
from carrier import datasets,moments,eliminate,ideal,np,sys,Path,csv
def prep(x,y,blocks,l):
 a,b=moments(x,y,blocks,l)
 return (a@ideal())[:,:,None],(b@ideal())[:,:,None]
def contrast(x,y,blocks,l):
 J,N,Q=x.shape;tr=slice(0,J//2);te=np.arange(J//2,J)
 # Weight across (qubit, current setting) by the one-back ideal covariance
 # with the current readout estimated only in training jobs.
 u,v=prep(x,y,blocks,-1)
 w=u[tr].mean(0);w=w/np.linalg.norm(w)
 a,b=prep(x,y,blocks,l)
 def det(k,lag1=False):
  z=np.zeros_like(b)
  return np.sum(w*eliminate(u[k] if lag1 else a[k],z[k] if lag1 else b[k],u[k,:,0],v[k,:,0]))
 ref=det(te,True);est=det(te)
 sub=np.array([det(te[te!=j]) for j in te])
 se=sub.std(ddof=0)*np.sqrt(len(sub)-1)
 pairs=np.array([det(te[h:h+2]) for h in range(0,len(te)-1,2)])
 # Allow a separate slope in each test job. Omit ten central slots.
 A=slice(0,N//2-5);B=slice(N//2+5,N)
 def side(k,off):
  return prep(x[te,k],y[te,k],blocks,off)
 u1,v1=side(A,-1);u2,v2=side(B,-1)
 a1,b1=side(A,l);a2,b2=side(B,l)
 cross=.5*(a1*v2+a2*v1-b1*u2-b2*u1)
 observed=(w*cross).sum((1,2))
 scale=(w*.5*(u1*v2+u2*v1)).sum((1,2))
 return dict(projected=est,se=se,reference=ref,ratio=est/ref,positive_pairs=sum(pairs>0),pairs=len(pairs),
    within=observed.mean(),within_se=observed.std(ddof=1)/np.sqrt(len(te)),within_wins=sum(observed>0),jobs=len(te),within_reference=scale.mean(),within_ratio=observed.mean()/scale.mean())
def run(folder):
 rows=[]
 for lab,x,y in datasets(folder):
  for blocks in [1,4]:
   for tag,l in [('two_back',-2),('future',1)]:
    r=contrast(x,y,blocks,l)
    rows.append(dict(collection=lab,blocks=blocks,probe=tag,**r))
    print(f'{lab:19s} {blocks} {tag:10s} ratio {r["ratio"]:.3f} scale {r["projected"]/r["se"]:.2f} pairs {r["positive_pairs"]}/{r["pairs"]} within ratio {r["within_ratio"]:.3f} scale {r["within"]/r["within_se"]:.2f} positive {r["within_wins"]}/{r["jobs"]}')
 with open(Path(__file__).with_name('contrast.csv'),'w') as g:
  f=csv.DictWriter(g,fieldnames=rows[0]);f.writeheader();f.writerows(rows)
if __name__=='__main__':run(Path(sys.argv[1]))
