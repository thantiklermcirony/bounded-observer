"""Full-range profile, laboratory success rates and repeat probabilities."""
import numpy as np
from math import cos,pi
from gaps import profile,c

def samples():
    result={key:[] for key in ['levels','optimized','uniform','known']}
    for n in range(2,65):
        a=profile(n)
        u=np.ones(n)/np.sqrt(n)
        row=[50*(1+c(a,g)) for g in range(1,n)]
        assert min(row)>=row[-1]-1.e-11
        for name,data in [('levels',list(100*a*a)),('optimized',row),
              ('uniform',[50*(1+c(u,g)) for g in range(1,n)]),
              ('known',[50*(1+cos(pi/((n-1)//g+2))) for g in range(1,n)])]:
            result[name].append(data+[0.]*(64-len(data)))
    return result
