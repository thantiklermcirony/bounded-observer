"""Scale-free shape of the clock response and an invariance check."""
from pathlib import Path
import numpy as np
from analyze import estimate,read
import simulate,dilate,large,retune
def shape(v):
    return (v[2]-v[1])/(v[1]-v[0])
def summarize(v,se):
    r=shape(v)
    grad=np.array([r,-1-r,1])/(v[1]-v[0])
    return r,np.linalg.norm(grad*se)
def separated(n,kind):
    q=np.array([16,60,128])
    sectors={i:[] for i in q}
    files=[('streams',simulate.tasks)] if kind==0 else ([('dilate',dilate.tasks)] if n<377 else [('large',large.tasks)])
    if kind==2:files.append(('retune',retune.tasks))
    for path,tasks in files:
        for row in read(path+".txt",tasks()):
            m,t,F,xi,k,h,*_=row[0]
            if m!=n*(1+(kind>0)) or t>.65*m:continue
            if kind==2 and (path=='retune')!=(k==128):continue
            sectors[k].append(np.array(estimate(row)[:3])*t/xi)
    assert all(len(s)==6 for s in sectors.values())
    return np.array([sectors[i] for i in q])
def main():
    lines=Path('response.txt').read_text().split('min_side_doubled\n')[1].splitlines()
    table=np.array([list(map(float,x.split())) for x in lines])
    print('width retuned B16_change B60_change B128_change shape se ref modified first second')
    for n,k in [(63,1),(112,1),(206,1),(377,1),(63,2),(112,2)]:
        s=separated(n,0)
        l=separated(n,k)
        v=(l-s).mean(1)
        z=v[:,0]
        err=np.sqrt(l[:,:,0].var(1,ddof=1)/6+s[:,:,0].var(1,ddof=1)/6)
        a,b=summarize(z,err)
        assert abs(a-shape(2.17*z-49.5))<1.e-11
        r=table[table[:,0]==n][:3]
        assert list(r[:,1])==[16,60,128]
        if k==1:assert abs(a-shape(r[:,5]))<.00001
        print(n,k-1,*[f'{v:.6f}' for v in (*z,a,b,shape(r[:,7]),shape(r[:,8]),shape(v[:,1]),shape(v[:,2]))])
if __name__=='__main__':main()
