"""A coercive total energy with an invisible interior source. Standard library."""
from decimal import Decimal as D, localcontext
from math import comb
from fractions import Fraction as F


def main():
    # Verify the transfer exactly up to layer 40.
    moves=0
    for s in range(40):
        N=comb(s+2,2)
        counts={}
        for i in range(s+1):
            for j in range(s-i+1):
                v=(i,j,s-i-j)
                for k in range(3):
                    w=list(v)
                    w[k]+=1
                    w=tuple(w)
                    counts[w]=counts.get(w,0)+F(v[k]+1,N*(s+3))
                    moves+=1
        assert len(counts)==comb(s+3,2)
        assert set(counts.values())=={F(1,len(counts))}
    print(moves,"directed transfers. Uniform shell weights preserved.")
    with localcontext() as ctx:
        ctx.prec=65
        m=flux=D(1)/16
        cost=D(0)
        print("outer layer    compensation     total excess    interior residual bound")
        residual=D(0)
        for s in range(10000):
            N=D(comb(s+2,2))
            old=flux
            flux=2*old/(1+(1-4*old/N).sqrt())
            cost+=flux**2/N
            residual=max(residual,abs(old+flux**2/N-flux))
            assert flux<=D(1)/12 and abs(cost+m-flux)<D("1e-58")
            if s+1 in (1,10,100,1000,10000):
                print("%11d   %.12f   %.12f       <1e-58"%(s+1,float(flux),float(cost)))
        assert residual<D("1e-58")
    print("The compensating boundary recedes. Total excess remains positive and bounded.")


if __name__=="__main__":
    main()
