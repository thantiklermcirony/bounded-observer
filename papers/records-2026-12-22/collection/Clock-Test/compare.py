"""Thermal changes at fixed site count compared with doubling the site count."""
import stretch
from stretch import Path,np
from analyze import stats,read,tasks
from size import read as readspin,stats as basic,dist
import dilate,large
prev=Path('../Measurement')
def summarize():
    data=read('charge.txt',stretch.tasks())
    spins=readspin('spin.txt',stretch.spins())
    original=read(prev/'streams.txt',tasks())
    doubles=read(prev/'large.txt',large.tasks())+read(prev/'dilate.txt',dilate.tasks())
    assert len({v[0][-1] for v in data}|{v[0][4] for g in spins for v in g})==80
    for i,(M,T,F,x,b) in enumerate(stretch.cases()):
        print('M target_F target_xi',M,f'{stretch.final(x):.8f}',x/2)
        print('spin width xi se pct_from_target early_xi late_xi')
        for g in spins[2*i:2*i+2]:
            w=g[0][0][0]
            m,se=basic(dist(g))
            xi=w/m
            print(w,*[f'{y:.6f}' for y in [xi,xi*se/m,100*(xi/(x/2)-1),w/np.mean(dist(g,1)),w/np.mean(dist(g,3))]])
        print('Q Bstart Badded Bstretch paired_defect se Yadded Ystretch se_stretch first second start0 start1 mincount')
        raw=[]
        for q in (16,60,128):
            row=[]
            for sample,p,w,n in [(original,M,T,6),(doubles,2*M,2*T,6),(data,M,T,8)]:
                g=[v for v in sample if v[0][0]==p and v[0][1]==w and v[0][4]==q]
                assert len(g)==n
                a=stats(g)
                row.append(np.array(a[:-1])*w/g[0][0][3])
            u,v,z=row
            print(q,*[f"{r:.6f}" for r in [u[0],v[0],z[0],v[0]-z[0],np.hypot(v[1],z[1]),v[0]-u[0],z[0]-u[0],np.hypot(z[1],u[1]),*(z[4:8]-u[4:8])]],int(a[-1]))
            raw.append(row)
        x,y,z=np.array(raw).transpose(1,0,2)
        def R(y):
            r=(y[2]-y[1])/(y[1]-y[0])
            return r,np.array([r,-1-r,1])/(y[1]-y[0])
        a,g=R(y[:,0]-x[:,0])
        b,h=R(z[:,0]-x[:,0])
        err=np.sqrt(np.sum((g*y[:,1])**2+(h*z[:,1])**2+((h-g)*x[:,1])**2))
        print('Radded Rstretch se_stretch difference paired_se first_stretch second_stretch')
        print(*[f"{r:.6f}" for r in [a,b,np.linalg.norm(h*np.hypot(x[:,1],z[:,1])),a-b,err,R(z[:,4]-x[:,4])[0],R(z[:,5]-x[:,5])[0]]])
if __name__=='__main__':summarize()
