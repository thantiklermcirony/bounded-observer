"""Exact final-only frame spectra and coherence bounds for the examples."""
from fractions import Fraction as F
from itertools import product

def spectrum(p,d):
    assert d>0
    p=sorted([F(q) for q in p if q],reverse=True)
    assert all(q>=0 for q in p)
    out=[]
    while len(out)<d:
        t=sum(p[len(out):],F())/(d-len(out))
        if len(out)==len(p) or p[len(out)]<=t:
            out.extend([t]*(d-len(out)))
            break
        out.append(p[len(out)])
    assert sum(p)==sum(out) and out==sorted(out,reverse=True)
    assert all(sum(p[:i])<=sum(out[:i]) for i in range(1,len(p)+1))
    return out

def lower(p,d):
    s=spectrum(p,d)
    return sum(x*x for x in s)

def run():
    p=[F(j,200) for j in (2,6,66,22,11,33,2,2,11,33,2,2,2,2,2,2)]
    s=F()
    for j in range(5):
        q=[x for i,x in enumerate(p) if i.bit_count()==j]
        spectrum_j=spectrum(q,2)
        s+=lower(q,2)
        print("Emitted count",j,"eigenvalues",*[str(k) for k in spectrum_j])
    assert s==F(4799,20000)
    print("Final-only purity",s,"off-diagonal sum",s-sum(x*x for x in p))
    assert lower([F(1,4)]*4,2)==F(1,2)
    # Enumerate multiplicities of the illustrative doublets.
    cap=14
    D=[round(2**(10*(1-e/cap)**2)) for e in range(cap+1)]
    count=[0]*19
    selected=[]
    for bits in product([0,1],repeat=6):
        e=sum(a*b for a,b in zip(bits,[1,1,3,3,5,5]))
        count[e]+=1
        if bits[-2:]==(1,1) and sum(bits)==4:selected.append(e)
    size=sum(x*y for x,y in zip(count,D))
    assert sorted(selected)==[12,14,14,14,14,16]
    assert D[14]==1 and D[12]==1 and size==2464
    assert count[9]==8 and D[9]==2
    print("Dimension",size,"AB mean",F(4,size),"mean probability of AA or AB",F(5,size))
    # A separate degeneracy control, all eight populated patterns of energy 9
    # necessarily carry cross terms for a pure source with residual rank <=4.
    assert lower([F(1,8)]*8,4)==F(1,4)
    print("Uniform eight histories with four hidden dimensions force 1/8 squared off-diagonal sum.")
if __name__=='__main__':run()
