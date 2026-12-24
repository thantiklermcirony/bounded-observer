"""Predeclared one-sided test for future counts. Usage: python score.py file.json"""
import json, math, sys
from itertools import product

SIGNS = list(product((-1, 1),repeat=3))

def assess(data, alpha=.01):
    """Counts in order (A,S,Y) from --- through +++. Separate delayed (loss, win)."""
    if set(data) != {'X','Y','Z','late'} or not 0<alpha<1:
        raise ValueError('Need X, Y, Z and late, with 0 < alpha < 1')
    for k,v in data.items():
        if not isinstance(v,list) or len(v)!=(2 if k=='late' else 8) or any(type(i)!=int or i<0 for i in v) or sum(v)<1:
            raise ValueError('Invalid counts: '+k)
    n_min=min(sum(data[k]) for k in 'XYZ')
    def mean(k,fun):
        return sum(v*fun(*s) for v,s in zip(data[k],SIGNS))/sum(data[k])
    # The identity component uses Z runs only. No optimization on test data.
    m=[mean('Z',lambda a,s,y:y)]+[mean(k,lambda a,s,y:a*y) for k in 'XYZ']
    n=[mean('Z',lambda a,s,y:s*y)]+[mean(k,lambda a,s,y:a*s*y) for k in 'XYZ']
    l=28/125
    u=max(r*v[0]+math.hypot(r*v[1]-l,v[2],v[3]) for r in [-1,1] for v in [m,n])
    radius=math.sqrt(2*math.log(32/alpha)/n_min)
    early=min(1,(1+u+(1+math.sqrt(3))*radius)/2)
    N=sum(data['late'])
    late=max(0,data['late'][1]/N-math.sqrt(math.log(2/alpha)/(2*N)))
    return dict(early_upper=early,late_lower=late,margin=late-early)

if __name__=='__main__':
    with open(sys.argv[1], encoding='utf8') as f:
        print(json.dumps(assess(json.load(f)), indent=2))
