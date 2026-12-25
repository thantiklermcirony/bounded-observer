"""Dupre and Ball (2026), session 2. Aggregates from Return/aggregate.json.
Each tuple counts people getting 0, 1, 2, 3 or 4 correct, respectively."""
from math import sqrt
histograms={'E3-2':(4,2,10,13,27),'E3-3':(3,4,5,17,23),
            'E4-2':(34,2,9,8,0),'E4-3':(38,3,4,4,2)}
def estimate(group):
    counts=histograms[group]
    n=sum(counts)
    m=sum(i*c for i,c in enumerate(counts))/(4*n)
    v=sum(c*(i/4-m)**2 for i,c in enumerate(counts))/(n*(n-1))
    return m,v

if __name__=='__main__':
    gaps=[]
    var=0
    for tag,p in [('3',100),('2',50)]:
        yes,vy=estimate('E3-'+tag)
        no,vn=estimate('E4-'+tag)
        gaps.append(yes-no)
        var+=vy+vn
        print('Told %3d%%   shown %.2f   absent %.2f   gap %.2f points'%(p,yes*100,no*100,gaps[-1]*100))
    d=100*(gaps[0]-gaps[1])
    e=100*sqrt(var)
    print('Difference %.2f, SE %.2f, approximate interval %.2f to %.2f points'%(d,e,d-1.96*e,d+1.96*e))
    assert 5.59<d<5.60 and 8.15<e<8.16
