"""R359. Two separate prospective studies. No measurements.
Pure Python. Exact rational tests of all probability certificates.
Rows are summary counts after protocol validation, not a raw data audit.
"""
from fractions import Fraction as F
from math import factorial,comb
from itertools import product

ONE = F(1)
BLOCKS = 1200
N = 330000
MIN_CELL = 105000
CONTACT = [F(3,4)*800/801,F(800,801),F(5,4)*800/801]
SCORE = [F(2294135,100000),-F(9,4),-F(44134,100000)]
FACTORS = [1+F(11,10000)*(F(522,1000)-s) for s in SCORE]


def exp_minus(x):
    """Upper bound on exp(-x), x positive."""
    assert x>=0
    return 1/sum(x**k/factorial(k) for k in range(100))


def triple(counts,total):
    return len(counts)==3 and all(type(x) is int and x>=0 for x in counts) and sum(counts)==total


def intervention(rows):
    """Each row counts -1,0,+1 blocks. All route pairs required."""
    if len(rows)!=16 or not all(triple(row,BLOCKS) for row in rows):
        raise ValueError('Expected 16 route pairs, each with 1200 two-launch blocks.')
    return any(600**u*800**v*1000**w >= 4000*801**BLOCKS for u,v,w in rows)


def log_bounds(x):
    assert 1/ONE/2<=x<=2
    z = (x-1)/(x+1)
    mid = 2*sum(z**i/i for i in range(1,27,2))
    err = 2*abs(z)**27/(27*(1-z*z))
    return mid-err,mid+err


LOGS = [log_bounds(t) for t in FACTORS]
T = 8*log_bounds(F(2))[1]+log_bounds(F(25,16))[1]


def main_score(rows,cells):
    """Rows count 0,1,2 matches for each route pair, order (left,right).
    cells[side][route][setting]=(number of matches, number of trials).
    Both are summaries of the SAME fully validated launches.
    """
    if len(rows)!=16 or not all(triple(row,N) for row in rows):
        raise ValueError('Expected 16 complete route pairs.')
    if len(cells)!=2 or any(len(side)!=4 for side in cells):
        raise ValueError('Expected four local routes at both positions.')
    passes = True
    all_matches = 0
    for side,part in enumerate(cells):
        for i,counts in enumerate(part):
            if len(counts)!=12 or sum(n for k,n in counts)!=4*N:
                raise ValueError('Local settings missing or invalid trials.')
            if not all(type(n) is int and type(k) is int and 0<=k<=n for k,n in counts):
                raise ValueError('Invalid local counts.')
            subtotal = sum(k for k,n in counts)
            all_matches += subtotal
            paired = [rows[4*i+j if side==0 else 4*j+i] for j in range(4)]
            if not sum(w for u,v,w in paired)<=subtotal<=sum(v+w for u,v,w in paired):
                raise ValueError('Impossible marginal count.')
            passes &= all(n>=MIN_CELL and 7330*n<=10000*k<=7481*n for k,n in counts)
    if all_matches!=sum(v+2*w for u,v,w in rows):
        raise ValueError('Inconsistent total matches.')
    return passes and all(sum(k*log[0] for k,log in zip(row,LOGS))>=T for row in rows)


def contact_check():
    # If the conditional mean sign is at most .005, factors have mean <=1.
    assert (1+F(5,1000)/4)*800/801==1
    # Alternative. Contact table gives P(+)=71/384 and P(-)=9/128.
    p,b = F(71,384),F(9,128)
    inv = b/CONTACT[0]+(1-b-p)/CONTACT[1]+p/CONTACT[2]
    assert inv<1
    miss = 4000*inv**BLOCKS
    pert = 4000*(inv+F(1,1000)*(1/CONTACT[0]-1/CONTACT[2]))**BLOCKS
    assert miss<F(141,100000) and pert<F(27,10000)
    print('Uniform test launches',16*2*BLOCKS,'false rejection <=',16/4000)
    print('Target miss <= %.9f. With .001 block TV <= %.9f.'%(float(miss),float(pert)))
    assert intervention([(84,894,222)]*16)
    assert not intervention([(140,920,140)]*16)


def score_check():
    # K=33. Cubing avoids floating-point radicals.
    a,b,q,D,l = F(3,8),F(1,2),F(5,6),F(2,25),F(3,4)
    base = l*(1-b-3*q/2+D)
    cube = (a*b+l*q/2)*l*l*(q-D)**2/4
    assert 0<(F(522,1000)-base)**3<27*cube
    # Bounds on 27 sqrt(3)/4 in V, two scores rounded upwards.
    assert (SCORE[0]-F(45,4))**2 > 3*F(27,4)**2 > (F(45,4)-SCORE[2])**2
    # All factors positive. Guard band for rational log comparisons.
    assert min(FACTORS)>0
    lo = 8*log_bounds(F(2))[0]+log_bounds(F(25,16))[0]
    assert T-lo+N*max(b-a for a,b in LOGS)<F(1,401)
    # p* = 1/2 + 5/(12 sqrt(3)).
    pmin,pmax = F(74056261,10**8),F(74056262,10**8)
    assert (pmin-F(1,2))**2<F(25,432)<(pmax-F(1,2))**2
    bot,top = F(733,1000),F(7481,10000)
    assert min(pmin-bot,top-pmax)>F(75,10000)
    assert min(bot-pmax+D/6,pmin+D/6-top)>F(57,10000)
    # False rejection if a fixed out-of-band cell happens to pass.
    outside = exp_minus(2*MIN_CELL*F(57,10000)**2)
    # Ideal target miss including random counts and simultaneous local checks.
    short = 96*exp_minus(2*4*N*(F(1,12)-F(MIN_CELL,4*N))**2)
    cell = 192*exp_minus(2*MIN_CELL*F(75,10000)**2)
    inv = (1-pmin)**2/FACTORS[0]+2*pmax*(1-pmin)/FACTORS[1]+pmax**2/FACTORS[2]
    assert inv<1
    score = 16*401*exp_minus(N*(1-inv))
    print('Low-ratio test launches',16*N,'false rejection <=',float(max(F(1,400),outside)))
    print('Miss bounds for counts, cells, score and total')
    print('%.10g %.10g %.10g %.10g'%(float(short),float(cell),float(score),float(short+cell+score)))
    assert outside<F(1,400) and short+cell+score<F(35,10000)
    # An artificial balanced aggregate tests the scorer. No observed trials.
    w = round(N*pmin*pmin)
    m = round(N*pmin/3)*3
    v = 2*(m-w)
    good = (N-w-v,v,w)
    marg = [[[(m//3,N//3)]*12 for i in range(4)] for side in range(2)]
    assert main_score([good]*16,marg)
    assert not main_score([(good[0]+1500,v-3000,w+1500)]*16,marg)
    for func,args in [(main_score,([good]*15,marg)),(intervention,([(1,2,3)]*16,))]:
        try:
            func(*args)
        except ValueError:
            pass
        else:
            raise AssertionError('Invalid input accepted')


def polynomial():
    # Independent exact Bernstein reconstruction of the supplementary certificate.
    coeff = [F(13,944),F(7,944),F(257,76464),F(119,101952),F(557,1376352)]
    for i in range(5):
        x = F(i,4)
        t = x/6
        p = F(9,59)*((1-t)**2/2+F(5,6)*t**2*(1-t)*(2-t))-(F(1,4)-t*t/3)**2
        assert p==sum(c*comb(4,j)*x**j*(1-x)**(4-j) for j,c in enumerate(coeff))
    assert min(coeff)==coeff[4]
    print('Five exact interpolation checks for the degree-four certificate at K=68.')


if __name__=='__main__':
    contact_check()
    score_check()
    polynomial()
    print('Synthetic count tests only. No trial data.')
