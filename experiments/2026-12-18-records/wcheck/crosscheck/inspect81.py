"""Independent recomputation and residual imbalance after neighbour grouping.
Usage: python -B inspect81.py ../../circuits/inputs/blind_runs.json
"""
from pathlib import Path
import sys,base64,zlib,json,csv
import numpy as np
here=Path(__file__).resolve().parent
src=Path(sys.argv[1]) if len(sys.argv)>1 else here.parent.parent/'circuits/inputs/blind_runs.json'
rec=next(r for r in json.loads(src.read_text())['machines'] if r['set']=='Brisbane, March')
idx=rec['qubits'].index(81)
def decode(field,t):
    return np.frombuffer(zlib.decompress(base64.b64decode(rec[field])),dtype=t).reshape(22,200,10)[:,:,idx].astype(int)
x=decode('setting','u1')
y=1-decode('zeros','<u2')/10000
a=np.pi*np.array([1,-1,3,-3,0])/4
# Four Bloch rotations by pi/2 about in-plane axes, starting along +z.
def ideal(s):
    v=np.array([0.,0.,1.])
    for theta in [0,-a[s%5],a[s//5],0]:
        axis=np.array([np.cos(theta),np.sin(theta),0])
        v=np.cross(axis,v)+axis*(axis@v)
    return round((1-v[2])/2,13)
p=np.array(list(map(ideal,range(20))))
assert np.array_equal(np.flatnonzero(p>.5),[2,3,7,8,10,11,14,15,16,19])
def augmented(t):return np.column_stack((t.reshape(4,5).T,np.ones(5)))
def W(t):return np.linalg.det(augmented(t))*1e5
C=augmented(p)
def minord(i,j):return (-1)**(i+j)*np.linalg.det(np.delete(np.delete(C,i,axis=0),j,axis=1))
signs=np.array([16*minord(s%5,s//5) for s in range(20)])
assert np.allclose(signs,np.round(signs),rtol=0,atol=5.e-12)
signs=np.round(signs)
print('16x cofactors',signs)
def means(x,v):
    return np.array([v[x==s].mean() for s in range(20)])
def prev(z):return z[:,np.r_[-1,0:199]]
h=prev(p[x])
def score(x,u):return np.array([signs@means(xx,hh) for xx,hh in zip(x,u)])
def slope(mask,inside=None):
    # Direct fit with separate intercept within every observed job/target[/bit] stratum.
    num=den=0.
    for j in np.flatnonzero(mask):
        labels=x[j] if inside is None else (x[j]*2+inside[j])
        for k in np.unique(labels):
            f=labels==k
            u=h[j,f]-h[j,f].mean()
            num+=u@y[j,f]
            den+=u@u
    return num/den
def verify():
    jobs=here.parent/'main'/'geometry_jobs.csv'
    if jobs.exists():
        u=np.genfromtxt(jobs,delimiter=',',names=True)
        w=np.array([W(means(xx,yy)) for xx,yy in zip(x,y)])
        s=score(x,h)
        lead=score(x,p[x][:,np.r_[1:200,0]])
        bit=score(x,(h>.5).astype(float))
        for v,k in [(s,'schedule'),(w,'actual'),(lead,'following'),(bit,'bit')]:
            assert np.allclose(v,u[k],atol=1e-8,rtol=0)
        print('verified job scores',np.corrcoef(w,s)[0,1],np.corrcoef(w,lead)[0,1],np.corrcoef(w,bit)[0,1])
def estimates():
    rows=[]
    for split,ix in [('early',np.arange(22)<11),('late',np.arange(22)>=11)]:
        yt=means(x[ix],y[ix])
        mt=means(x[~ix],y[~ix]);ht=means(x[~ix],h[~ix])
        d=slope(~ix)
        b=(p-p.mean())@(mt-d*ht)/((p-p.mean())@(p-p.mean()))
        intercept=mt.mean()-b*p.mean()
        jobmean=np.array([means(xx,hh) for xx,hh in zip(x[ix],h[ix])])
        forecast=np.array([W(intercept+b*p+d*(v-p.mean())) for v in jobmean])
        jobs=here.parent/'main'/'geometry_jobs.csv'
        if jobs.exists():
            u=np.genfromtxt(jobs,delimiter=',',names=True)
            assert np.allclose(forecast,u['prediction'][ix],atol=1e-8,rtol=0)
        six=sum((p==v).mean()*means(x[ix][h[ix]==v],y[ix][h[ix]==v]) for v in np.unique(p))
        fullmodel=intercept+b*p+d*(means(x[ix],h[ix])-p.mean())
        for label,bit in [('strict',h>.5),('inclusive',h>=.5)]:
            # Weight conditional cells to the marginal pre-specified mixture.
            d_within=slope(~ix,bit)
            def balance(v):
                return sum((bit==k).mean()*means(x[ix][bit[ix]==k],v[ix][bit[ix]==k]) for k in [False,True])
            yb=balance(y)
            e=balance(h)-p.mean()
            rb=intercept+b*p+d*e
            direct=yt-d*(means(x[ix],h[ix])-p.mean())
            rows.append(dict(test=split,tie_rule=label,slope=d,slope_within_bit=d_within,contrast=b,raw=W(yt),bit=W(yb),six=W(six),bit_minus_six=W(yb)-W(six),residual_score=signs@e,residual_model=W(rb),residual_first_order=(signs@e)*d*b**3*1e5/16,bit_after_removing_residual=W(yb-d*e),bit_after_within_slope=W(yb-d_within*e),direct_continuous=W(direct),model_raw=W(fullmodel)))
    with (here/'imbalance.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    for row in rows:print({k:round(v,6) if not isinstance(v,str) else v for k,v in row.items()})
if __name__=='__main__':
    verify()
    estimates()
