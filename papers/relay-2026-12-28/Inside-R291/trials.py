"""Fixed independent trial counts. All calibration data must be separate."""
from math import comb
from fractions import Fraction as F
from pathlib import Path
from integer import links,prove

def lower(k,p,n=2000):
    return sum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(k+1))

if __name__=='__main__':
    assert Path(__file__).with_name("links.csv").read_text().splitlines()==[
        "from,to,coupling,denominator"]+[f"{i},{i+1},{v},10000" for i,v in enumerate(links)]
    a,b=prove()
    assert 1-a<F(17,1000)**2
    # Include an additional 0.0001 for all source and readout errors.
    assert (F(17,1000)+F(576,50000)+F(2,100))**2+F(1,10000)<F(1,400)
    low=lower(9,F(1,100))
    power=lower(9,F(1,400))
    high=1-lower(12,F(1,400))
    assert low<F(5,1000) and power>F(968,1000) and high<F(2,1000)
    print("2000 independent trials, no exclusions. Link table matches.")
    print(f"At 99% success, chance of <=9 misses: {float(low):.9f}")
    print(f"At 99.75% success, chance of <=9 misses: {float(power):.9f}")
    print(f"At 99.75% success, chance of >=13 misses: {float(high):.9f}")
