"""Five successes out of six. Exhaustive, standard-library only."""
from itertools import combinations, product
from math import sqrt
from fractions import Fraction as F


def optimum(size):
    # Encode an unordered pair before seeing which endpoint will be queried.
    # The decoder gets the stored symbol and the given endpoint.
    edges = list(combinations(range(3), 2))
    best = 0
    checks = 0
    for code in product(range(size), repeat=3):
        for bits in product(range(2), repeat=3*size):
            wins = 0
            for msg,(a,b) in zip(code,edges):
                for i,j in ((a,b),(b,a)):
                    choices = [x for x in range(3) if x!=i]
                    wins += choices[bits[3*msg+i]]==j
            checks += 1
            best = max(best,wins)
    return checks,best


def main():
    for size in (1,2,3):
        checks,best = optimum(size)
        assert best == [0,3,5,6][size]
        print(size,'possible stored values.',checks,'strategies. Best',best,'of 6.')
    p = F(5,6)
    ceiling = (1+2*p)/3
    sharp = (13+2*sqrt(2))/18
    assert ceiling == F(8,9) and abs(float(ceiling)-sharp-(3-2*sqrt(2))/18)<1.e-15
    print('Bit. Routing bound',ceiling,'joint optimum',format(sharp,'.9f'))
    print('Bit. Strict gap',format(float(ceiling)-sharp,'.9f'))
    pq = (2+sqrt(3))/4
    assert abs((1+2*pq)/3 - (4+sqrt(3))/6)<1.e-15
    print('Qubit. Routing success',format(pq,'.9f'),'joint optimum',format((1+2*pq)/3,'.9f'))


if __name__ == '__main__':
    main()
