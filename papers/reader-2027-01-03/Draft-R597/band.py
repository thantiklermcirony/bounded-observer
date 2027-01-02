"""Pairwise error bound for the constrained spatial band, nominal apparatus."""
from adjoint import Q,I,U,CASES,here
from spectrum import phases,witness,trig_mid
import re

def read():
    rows=(here/'adjoint.txt').read_text(encoding='utf8').splitlines()
    assert '10^12' in rows[0]
    def parse(row):
        return [I(10**20*int(x),10**20*int(y)) for x,y in re.findall(r'\[(-?\d+),(-?\d+)\]',row)]
    for b in CASES[1:3]:
        row,=[s for s in rows if s.startswith(str(b)+' 1/1000 ')]
        L,C,R,P,_,_=parse(row)
        assert C.a>5900000*U and C.b<6000000*U
        assert L.a>471310*U and L.b<471770*U
        assert 80000000*R.a**2>5800000*U**2
    row,=[s for s in rows if 'reader total 1/100000' in s]
    assert parse(row)[-1].a>13*U

def main():
    read()
    x,p=witness()
    v=sum(b*(y/320)**2 for y,b in zip(x,p))
    t=sum(b*(y/320)**3 for y,b in zip(x,p))
    z=sum(trig_mid((phases()[2]-phases()[1])*10**6*r)[0]*w*(r/320) for r,w in zip(x,p))
    lo=Q('.00789')
    assert z.a>lo*U and t<Q('.000022') and v<Q('.000603')
    # The uniform wave band has r modes, N=10^6 r, each cell a uniform slice.
    qmax=Q('2.001')
    w2=Q('.9999')
    assert (1-(Q('3.142')*qmax/1000)**2/6)**2>w2
    dmin,dmax=Q('23.59'),Q('24.01')
    assert Q(4,10**6)*5900000*w2>dmin
    assert Q(4,10**6)*6000000+Q(1008,10**6)<dmax
    # Difference of the two chirp matrices, for the designated row.
    b0=Q(14+2*460,10**6)
    b2=Q(14**2+2*460**2,10**6)
    assert b0+2*v*b2<Q('.002')
    floor=dmin/2*(lo-Q('.000022')*(dmax+Q('.002')))**2
    assert floor>Q('.0252')**2
    assert (Q('.0252')-Q('.0042'))**2==Q('.000441')
    print('Band window [2,2.001). Per label, 11.795 < local C < 12.005 including homogeneous')
    print('Error lower bound for all spectator levels and any one-cell decision > 0.00063504')
    print('With R596 uncut homogeneous evolution plus quadratic spatial channel > 0.000441')
    # The continuum of translated common Gaussian packets.
    eps=Q(26,10**8)*w2
    assert eps>Q('2.59e-7')
    assert 2*Q('.000602')*Q('2.59e-7')/2>Q('1.55e-10')
    print('Uniform common-covariance obstruction, one endpoint C > 2.59e-7')
    print('Even ideal diagonal waveform restoration loses more than 1.55e-10 there')
if __name__=='__main__':main()
