"""Deterministic one-step check, a linked-count synthetic check, and drift sensitivity."""
from carrier import datasets,moments,ideal,np,sys,Path,csv
from contrast import contrast
def synthetic(x,model,seed):
 rng=np.random.default_rng(seed)
 J,N,Q=x.shape
 q=np.arange(Q)
 r=ideal()
 # Same terms vary with current setting, job, qubit. Ascending and
 # descending signs of the one-bit transition are both represented.
 a=.5+.20*r[x]+rng.uniform(-.01,.01,size=(J,1,Q))
 b=.018*np.where((x+q)%3==0,-1.,1.)
 y=np.zeros_like(a)
 for t in range(N):
  m=a[:,t];g=b[:,t]
  if model=='aligned_drift' and t>1:
   # Synthetic baseline indexed by the clock in an already known schedule.
   # Observations alone cannot distinguish this from a direct lag-two term.
   m=m+.0025*g/.018*.20*r[x[:,t-2]]
  prev=y[:,t-1] if t else np.full_like(m,.5)
  p0=m-g/2;p1=m+g/2
  assert p0.min()>0 and p1.min()>0 and p0.max()<1 and p1.max()<1
  if model=='ideal':
   y[:,t]=p0+g*prev
  else:
   n=np.rint(10000*prev).astype(int)
   y[:,t]=(rng.binomial(n,p1)+rng.binomial(10000-n,p0))/10000
 return y

def sensitivity(x,y,blocks):
 # Conditional on the observed preceding count, the cross-job
 # determinant is a linear functional of current responses.
 J,N,Q=x.shape;t=np.arange(2,N-1);H=J//2
 a,b=moments(x,y,blocks,-1)
 u=a@ideal();v=b@ideal()
 w=u[:H].mean(0);w/=np.linalg.norm(w)
 _,d=moments(x,y,blocks,-2)
 d=d@ideal()
 def other(g):
  z=g[H:]
  return (z.sum(0)-z)/(len(z)-1)
 v=other(v);d=other(d)
 j,i,q=np.indices((J-H,len(t),Q))
 c=x[H:,t]+20*q
 labels=(j*Q*20+c)*blocks+t[None,:,None]*blocks//N
 def center(l):
  vals=ideal()[x[H:,t+l]];a=labels.ravel()
  return vals-(np.bincount(a,vals.ravel())/np.maximum(np.bincount(a),1))[labels]
 coef=w[c]*(v[j,c]*center(-2)-d[j,c]*center(-1))*20/(len(t)*(J-H))
 assert abs(np.sum(coef*y[H:,t-1]))<1.e-10
 result=np.sum(coef*y[H:,t])
 assert abs(result-contrast(x,y,blocks,-2)['projected'])<1.e-10
 return abs(result)/np.sum(abs(coef))
def run(folder):
 rows=[]
 for lab,x,y in datasets(folder):
  if 'Pittsburgh' in lab:continue
  for blocks in [1,4]:
   row=dict(collection=lab,blocks=blocks,min_uniform_raw_residual=sensitivity(x,y,blocks))
   for model in ['ideal','linked','aligned_drift']:
    z=synthetic(x,model,1261)
    res=contrast(x,z,blocks,-2)
    row[model]=res['ratio']
    if model=='ideal':assert abs(res['projected'])<1.e-12 and abs(res['within'])<1.e-12
   print(row)
   rows.append(row)
 with open(Path(__file__).with_name('check.csv'),'w') as g:
  f=csv.DictWriter(g,fieldnames=rows[0]);f.writeheader();f.writerows(rows)
if __name__=='__main__':run(Path(sys.argv[1]))
