"""A dimensionless three-setting test. Fixed phases +/-pi/20, no derivative or velocity input."""
import argparse
import spectrum as s

def ratio(L,a,b):
    # q=(2,1). s.ground uses phase units theta=2*pi/5. pi/20 divided by theta is 1/8.
    def E(sign):
        return s.ground(L,a,b+sign/4)[0]+s.ground(L,b,-a+sign/8)[0]
    gap=E(0)-2*s.ground(L,0,0)[0]
    assert gap>0
    return -10*(E(1)-E(-1))/gap

def run(long=False):
    print('Fixed twist. No measured speed. Scaling limits +3 +4 -5 0.')
    print(' L       R3          R4          L5          L0        largest error')
    for L in ((6,10,14,18) if long else (6,10)):
        values=[]
        for a,b in [(2,-1),(1,2),(2,1),(-1,2)]:
            values.append(ratio(L,a,b))
        error=max(abs(x-y) for x,y in zip(values,[3,4,-5,0]))
        print(f'{L:2d}',*(f'{v:11.7f}' for v in values),f'{error:12.8f}')
        s.ground.cache_clear()

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--long',action='store_true')
    run(parser.parse_args().long)
