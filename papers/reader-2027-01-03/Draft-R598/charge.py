"""Finite signal-spread and recovery checks. Uses bounds.txt and the R595 nominal register."""
from frame import I,Q,U,step,HIGH,NODES,root,load
from broad import root as outputs
from spectrum import witness
import re
def main():
    rows=load()
    cmin=min(r[5] for r in rows if r[1]==24)
    assert cmin>=105000000
    _,p=witness()
    nu=step**2*sum(w*j*j for w,j in zip(p,NODES))
    assert nu>Q('.0006027') and nu/step**2<20200000
    limits=(outputs/'Draft-R596'/'bounds.txt').read_text(encoding='utf8')
    assert 'Enclosures at scale 10^12' in limits
    pairs=re.findall(r'(?m)^(?:-1|-1/2|-1/3|0|1/2|1) \[([0-9]+),([0-9]+)\]',limits)
    assert len(pairs)==6 and all(501*10**12<int(x)<int(y)<504*10**12 for x,y in pairs)
    assert 'pairing magnitude [10331962573946,' in limits
    assert 2*nu*501>Q('.6039') and 2*nu*Q('10.33')>Q('.0124')
    print('Lower limiting coefficient for net-preserving recovery with inaccessible homogeneous packet')
    print('Isotropic >0.6039 in every branch. Fixed common covariance >0.0124 for at least one.')
    mx=HIGH/320
    assert 2*nu*504<1 and 2*mx*mx*504<4
    print('Blind nominal recovery in the projected model. N, pitch, conservative ceiling in parts per trillion')
    for pitch,n in [(4,224000000000),(4,10**13),(40,18*10**12)]:
        assert n//pitch>=10**8 and n%10**6==0
        d=Q('.26' if pitch==4 else '.74')
        spatial=d*root(nu/step**2*Q(pitch,n))
        global_r=root(2*nu*504/n +mx**4*Q(51041,n)**2)
        amp=spatial+global_r+Q('4.2')*root(Q(1,n))
        whole=amp**2
        label=(amp+Q('3e-12'))**2
        assert label<Q(25,10**6)
        print(n,pitch,'reference failure',int(whole*10**12)+1,'gas decision',int(label*10**12)+1)
    for pitch,d,bound in [(4,Q('.26'),5500000),(40,Q('.74'),445000000)]:
        upper=(d*root(20200000*pitch)+root(2*nu*504+mx**4*Q(51041**2,10**8*pitch))+Q('4.2'))**2
        assert upper<bound
        print('N times nominal entanglement infidelity upper, pitch',pitch,'<',bound)
if __name__=='__main__':main()
