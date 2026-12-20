"""Conditional consistency test under conventional balanced ANOVA."""
from xu_error import data
from check_rates import save
import numpy as np
from scipy.stats import t
rows=data()
y=np.array([[[rows[water+'_'+stage][i] for i in range(0,13,2)]
             for stage in ['heading','flowering','maturity']]
             for water in ['M-HW','L-HW','L-MW']],float)
spec=[(2638.659,2,[0]),(1924.063,2,[1]),(386.590,6,[2]),(271.068,4,[0,1]),
      (54.662,12,[0,2]),(24.561,12,[1,2]),(8.520,24,[0,1,2])]
def projection(y,axes):
    z=y.copy()
    for i in range(3):
        a=z.mean(axis=i,keepdims=True)
        z=z-a if i in axes else np.broadcast_to(a,y.shape)
    return z
zs=[projection(y,axes) for f,d,axes in spec]
assert np.max(abs(sum(zs)+y.mean()-y))<1e-9
v=np.array([np.linalg.norm(z) for z in zs])
c=np.sqrt([f*d/5 for f,d,axes in spec])
s=(v@c)/(c@c)
y0=y.mean()+sum(z*t*s/w for z,t,w in zip(zs,c,v))
assert np.max(abs(y0-y))<=.25
out=[]
for j,(f,d,axes) in enumerate(spec):
    check=5*np.sum(projection(y0,axes)**2)/(d*s**2)
    assert abs(check-f)<1e-8
    out.append(dict(term='*'.join(['SW','GP','MR'][i] for i in axes),df=d,F=f,implied_sd=v[j]/c[j],recovered_F=check))
save('anova_terms.csv',out)
A=np.linalg.norm(y-y.mean());B=np.sqrt(y.size)*.25
def denom(a):return np.sqrt(sum(d*(f+a)/5 for f,d,axes in spec))
result=[]
for key,S in [('outer_low',(A-B)/denom(.0005)),('compatible',s),('outer_high',(A+B)/denom(-.0005))]:
    se=S/np.sqrt(5);hw=se*t.ppf(.975,252)
    result.append(dict(case=key,residual_sd=S,mean_SE=se,individual_halfwidth=hw,nominal_LSD=hw*np.sqrt(2)))
save('anova_scale.csv',result)
print('Compatible max chart change',np.max(abs(y0-y)))
print(result)
