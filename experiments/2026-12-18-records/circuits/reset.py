"""A necessary inequality for the population-only model. Values reported here are empirical frequencies."""
from forecast import np,p1,write,get,NAMES
def main():
    rows=[]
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
                matched=n.min(axis=3)>0
                for j in range(J):
                    for q,number in enumerate(qs):
                        val=tot[j,q]/np.maximum(n[j,q],1)
                        # Matched exact settings only. While settings with identical ideal probability
                        # are averaged here, their empirical responses may differ.
                        def pair(f):
                            keep=matched[j,q]&(p1==f)
                            return (*val[keep].mean(0),int(keep.sum())) if keep.any() else (np.nan,np.nan,0)
                        l,l1,nl=pair(.25);r,r1,nr=pair(1.);m,m1,nm=pair(.5)
                        d1=l1-l;d2=r1-r
                        # Witness for positive shifts, or negative shifts of both groups.
                        # All four margins positive force the reset-only constraint to fail.
                        lower=min((r-2*l)/3,(2*r-l-1)/3,max(min(d1,d2),min(-d1,-d2))/2) if nl*nr else np.nan
                        rows.append(dict(collection=name,qubit=number,index=j,half=1+int(j>=J//2),offset=side,ties_high=ties,low_L=l,low_H=l1,nlow=nl,mid_L=m,mid_H=m1,nmid=nm,high_L=r,high_H=r1,nhigh=nr,d_low=d1,d_mid=m1-m,d_high=d2,bound=max(0,lower) if nl*nr else np.nan))
    d=write(rows,'reset_jobs')
    t=d[(d.offset==1)&(d.ties_high==0)]
    a=t.groupby(['collection','qubit']).agg(n=('index','size'),paired=('bound','count'),positive=('bound',lambda u:sum(u>0)),mind=('bound','min'),median=('bound','median'),low=('d_low','mean'),mid=('d_mid','mean'),high=('d_high','mean')).reset_index()
    a.to_csv(str(__import__('forecast').OUT/'reset_summary.csv'),index=False,float_format='%.12g')
    print(a.sort_values(by='median',ascending=False).head(7).round(6).to_string(index=False))
    for name,q in [('Mar',81),('Mar',108),('Torino',122),('Feb',114)]:
        b=d[(d.collection==name)&(d.qubit==q)]
        print(name,q)
        print(b.groupby(['offset','ties_high','half']).agg(l=('low_L','mean'),r=('high_L','mean'),d1=('d_low','mean'),d2=('d_high','mean'),count=('bound',lambda u:sum(u>0)),floor=('bound','min'),median=('bound','median'),min_low=('nlow','min'),min_high=('nhigh','min')).round(6))
if __name__=='__main__':main()
