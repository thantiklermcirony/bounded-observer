"""Source recovery and failures using direct Laurent products."""
from circuits import kernel, moments, spectra

def check():
    pos,neg=[spectra(sig)[0] for sig in (1,-1)]
    for rates,counts in [((7,), (1,)), ((7,), (2,)), ((2,3),(1,1)), ((2,3),(3,2)),
                         ((1,4,6,9),(1,1,1,1)),((1,2,4,8),(1,1,1,1))]:
        r=[(x,) for x in rates]
        K=kernel(r,counts)
        pair=any(n>1 for n in counts) and len(K)==1
        order=sum(counts)
        p,q=[moments(r,counts,[],terms) for terms in (pos,neg)]
        print('rates',rates,'copies',counts,'nonzero relations',len(K)-1,
              'scaled moments',format(p,'.10f'),format(q,'.10f'))
        if pair or len(K)>1:
            assert q-p>0.021*0.221**(order-2)
            for i in range(101):
                measured=(p*i+q*(100-i))/100
                assert abs((q-measured)/(q-p)-i/100)<1e-12
        else:
            assert p==q==0
    for t in (2,3):
        K=kernel([(1,),(1,),(t,)],(1,1,1))
        assert (1,-1,0) in K and ((1,1,-1) in K)==(t==2)
    for terms in [pos,neg]:
        assert moments([(1,),(2,)],(2,1),[0,1],terms)==moments([(17,),(34,)],(2,1),[0,1],terms)
    print("Three informative profiles x 101 prior probabilities, three blind profiles,")
    print("one-bank counterexample, minimal-profile ambiguity and scale invariance passed.")

if __name__=='__main__':
    check()
