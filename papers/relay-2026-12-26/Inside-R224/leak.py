"""R224. A contour calculation vs an independent special-function evaluator."""
import mpmath as mp

mp.mp.dps=38
pi=mp.pi
def contour(r,surplus):
    # surplus = count of positive coordinates minus count of negative
    ell=mp.log(r)-1j*pi*surplus/2
    def kern(t):
        s=mp.mpf('0.5')+1j*t
        return mp.gamma(s)**4 * mp.exp(-s*ell)/(2*pi)
    return mp.quad(kern,[-24,-10,-5,-2,-1,0,1,2,5,10,24])
def main():
    print('x=(1,1,1,-r), product shell mass 1. Normalization F/(2i).')
    print('r         lower             direct            upper')
    for raw in ('0.0001','0.01','0.04','1'):
        r=mp.mpf(raw)
        leading=pi*(mp.log(r)+4*mp.euler)**2/2+pi**3/6
        err=8*pi*mp.sqrt(r)
        a=contour(r,2)
        b=mp.meijerg([[],[]],[[0,0,0,0],[]],mp.exp(mp.log(r)-1j*(pi-mp.mpf('1e-30'))),series=1)
        assert abs(a-b)<mp.mpf('2e-22')
        assert abs(a.imag-leading)<err
        if r<=mp.mpf('.04'):
            assert leading>err
        print(f'{raw:8s}',*(f'{float(x):16.9f}' for x in (leading-err,a.imag,leading+err)))
    balanced=contour(mp.mpf('.04'),0)
    assert abs(balanced.imag)<mp.mpf('1e-27') and balanced.real>0
    assert abs(contour(mp.mpf('.04'),-2)-contour(mp.mpf('.04'),2).conjugate())<mp.mpf('1e-27')
    print('Two plus two gives zero imaginary part. Sign reversal conjugates.')
    # For the Euclidean norm calibration of R223, there is a spacelike
    # equal-time point of every prescribed small invariant product.
    for r in (mp.mpf('.01'),mp.mpf('.04')):
        a=(r/3)**mp.mpf('.25')
        assert abs(3*a**4-r)<mp.mpf('1e-30')
    print('Equal-time family (a,a,a,-3a) checked.')
if __name__=='__main__':
    main()
