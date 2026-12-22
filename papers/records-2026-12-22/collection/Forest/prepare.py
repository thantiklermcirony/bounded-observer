"""Can the specified starting statistics form from independent local data?"""
from domain import *
from fractions import Fraction as F

def main():
    low=sum(F(3,j) for j in range(3,21))*F(5,6)*F(9,10)
    far=F(3,62)*F(1000,49)
    assert low>F(471,100) and far<F(99,100)
    assert 8*F(91,100)**25<1 and F(91,100)*F(999,1000)>F(9,10)
    assert J>4.e5 and W<=1.e-7
    assert (3*J/(3*J+2*399*W))**2>.999
    print('low lower %.8f tail upper %.8f guaranteed total %.8f'%(float(low),float(far),float(low-far)))
    y=.05
    j=np.arange(3,150001)
    v=kernel(y,j)@base(j)/base(3)
    print('partial covariance at angle 0.05 in units A3 %.8f absolute tail bound %.8f'%(v,3/(150000*.049)))
    need=.025/np.sqrt(W)
    avail=1/(Y0*np.sqrt(R))
    print('required radius %.9f  early upper %.10f  required / upper %.5f'%(need,avail,need/avail))
    assert need>25000*avail
    late=radius(1)
    print('present accessible angular diameter %.9f'%(2*late*np.sqrt(W)))
    # The actual integral is decreasing in y. Sum right-endpoint rectangles on [1,1000].
    t=np.arange(1,1000.0001,.125)[1:]
    lower=(.125/np.sqrt(A+C*t**3+R*t**4)).sum()
    assert lower>need
    print('past radius lower rectangle bound %.7f'%lower)
if __name__=='__main__':main()
