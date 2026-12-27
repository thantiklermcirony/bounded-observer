"""Independent validation of the paired-mixture witness using five counts.
Hypothetical records only. Pilot direction fixed to the singlet.
"""
from math import sqrt,log
from scipy.stats import beta

def reject(aa,bb,empty,full,hits,mean,bound,alpha=.05):
    counts=[aa,bb,empty,full,hits]
    assert all(isinstance(k,int) and k>=0 for k in counts)
    assert bound>0 and abs(mean)<=bound and 0<alpha<1
    if not hits:return None
    n=sum(counts)
    delta=alpha/6
    high=lambda k:beta.isf(delta,k+1,n-k)
    a,b,c,d=[high(k) for k in counts[:-1]]
    low=beta.ppf(delta,hits,n-hits+1)
    up=mean+bound*sqrt(2*log(1/delta)/hits)
    return low*max(0.,-up)-sqrt(a*b)-sqrt(c*d)

if __name__=='__main__':
    # For a Bell middle state and a singlet partial transpose witness,
    # the per-AB scores are -1 or 0 on the ideal settings, of mean -1/2.
    for name,counts in [('small',(5,0,10,0,20)),('cutoff',(500,0,1000,0,2000)),
             ('paired',(0,0,1000,1000,2000)),('passive',(1000,1000,0,0,2000))]:
        margin=reject(*counts,-.50,1.)
        print(f'{name:9s} {str(counts):30s} margin {margin:+.7f}')
        assert (margin>0)==(name=='cutoff')
    assert reject(1,0,0,0,0,0,1.) is None
