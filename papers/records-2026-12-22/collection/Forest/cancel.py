"""What the sky can distinguish after compression to a finite record."""
from score import Metric,Projection,read,norm
import numpy as np

def parts(metric,v,j):
    def offset(key):
        return metric.clean(v[key][:,j]-v[key][:,0])
    u,t,b=offset('band'),offset('outside'),offset('full')
    x=metric.clean(v['full'][:,0])
    assert norm(u+t-b)<1.e-9
    z=np.column_stack([u,t])
    coeff=np.linalg.lstsq(z,metric.y-x,rcond=None)[0]
    w=metric.weights(v['full'][:,0]-v['full'][:,j])
    projected=norm(b)
    margin=w@(metric.data.y-v['full'][:,0])+.5*projected
    gap=norm(metric.y-x-b)**2-norm(metric.y-x)**2
    assert abs(2*margin*projected-gap)<1.e-8
    print(j,*('%.7f'%v for v in [norm(u),norm(t),u@t/(norm(u)*norm(t)),
          2*(u@t),norm(b),norm(b)**2/(u@u+t@t),norm(u-t*(u@t)/(t@t)),*coeff,margin]))
    return w
def main():
    d=read()
    v=Projection(d).apply(('full','band','outside'))
    print('index band_gap outside_gap cosine cross full_gap fraction residual_band band_coeff outside_coeff tie_shift')
    m=Metric(d)
    weights=np.column_stack([parts(m,v,j) for j in (1,2)])
    assert np.max(abs(weights[~m.mask]))==0
    print('minimum_R minimum_T n smallest_input fixedGap4 fixedGap6 dQ4 dQ6 free_dQ4 free_dQ6')
    used=np.hypot(d.p,d.t)
    lower=np.array([used[row!=0].min() for row in d.D])
    for t in (12,24,32):
        for minimum in (25,30,35,40,45,50,55,60,70,80,100):
            a=Metric(d,minimum,t)
            z=a.scores(v['full'])
            print(minimum,t,a.n,'%.4f'%min(lower[a.mask]),*('%.6f'%r for r in z[[0,1,5,6,13,14]]))
if __name__=='__main__':main()
