"""Robust population-only bound across matched settings. See METHOD.md for the assumptions."""
from forecast import np,p1,get,NAMES,write
F=952*2*192*(2*20*19+2*len(np.unique(p1)))
def main():
 rows=[]
 assert len(np.unique(p1))==6
 for name,(x,y,qs) in get().items():
    if name not in NAMES:continue
    J,K,Q=x.shape
    for side in [1,-1]:
     for ties in [0,1]:
        a=x[:,1:-1,:];z=p1[np.roll(x,side,axis=1)[:,1:-1,:]]
        h=(z>=.5) if ties else (z>.5)
        idx=((np.arange(J)[:,None,None]*Q+np.arange(Q))*20+a)*2+h
        n=np.bincount(idx.ravel(),minlength=J*Q*40).reshape(J,Q,20,2)
        tot=np.bincount(idx.ravel(),weights=y[:,1:-1,:].ravel(),minlength=J*Q*40).reshape(n.shape)
        for j in range(J):
         for q in range(Q):
            matched=n[j,q].min(axis=1)>0
            A=matched&(p1==.25);B=matched&(p1==1.)
            if not A.any() or not B.any():continue
            def info(keep):
                count=n[j,q,keep]
                est=tot[j,q,keep]/count
                v=1/(10000*count)
                return est[:,0],v[:,0],(est[:,1]-est[:,0]).mean(),v.sum()/len(count)**2
            l,v,dl,vl=info(A);r,w,dr,vr=info(B)
            # ALL matched pairs. Bonferroni over 20x19 ordered pairs, two
            # inequalities, both contrast signs for all six ideal groups,
            # both sides, 190 exact pairs and two tie rules, all 952 job / qubit cases.
            gap=np.r_[(r[:,None]-2*l).ravel(),(2*r[:,None]-l-1).ravel()]
            vg=np.r_[(w[:,None]+4*v).ravel(),(4*w[:,None]+v).ravel()]
            sign=1 if dl+dr>=0 else -1
            G=np.r_[gap/3,sign*dl/2,sign*dr/2]
            V=np.r_[vg/9,vl/4,vr/4]
            obs=max(0,G.min())
            lo=max(0,(G-np.sqrt(.5*np.log(F/.05)*V)).min())
            zscore=max(0,(G/np.sqrt(V)).min())
            rows.append(dict(collection=name,index=j,qubit=qs[q],offset=side,tie_high=ties,low_count=A.sum(),high_count=B.sum(),max_low=l.max(),min_high=r.min(),delta_low=dl,delta_high=dr,distance=obs,lower95=lo,upper_tail=min(1,F*np.exp(-2*zscore**2))))
 d=write(rows,'envelope')
 print('simultaneous',F)
 a=d.query("offset==1 & tie_high==0").groupby(['collection','qubit']).agg(n=('index','count'),raw=('distance',lambda v:sum(v>0)),min_raw=('distance','min'),median=('distance','median'),cleared=('lower95',lambda v:sum(v>0)),min_lo=('lower95','min'),median_lo=('lower95','median'),max_lo=('lower95','max'),largest_low=('max_low','max'),smallest_high=('min_high','min'))
 print(a.sort_values('cleared',ascending=False).head(4).to_string())
 print(d[d.lower95>0].groupby(['collection','qubit','offset','tie_high']).lower95.agg(['count','min','median','max']))
if __name__=='__main__':main()
