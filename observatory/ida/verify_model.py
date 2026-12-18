"""Reproduce the mathematics with Fractions. Python 3.11+. No data or external packages."""
from fractions import Fraction as Q
from itertools import product

def both(a,b,c,d):
    return (max(a,c)+max(b,d)-max(a+b,c+d))/2

def run():
    if not __debug__: raise SystemExit("Please run without -O.")
    total=0
    for a,b,c,d in product([Q(i,10) for i in range(11)],repeat=4):
        gain=both(a,b,c,d)
        G=((a-b)**2+(c-d)**2)/8
        assert (gain>0)==((c-a)*(d-b)<0)
        assert 0<=gain and gain**2<=G
        total+=1
    print(total,'probability tables passed the sign and upper bound checks.')
    f,s,load,eff=Q(1,2),Q(9,10),Q(12),Q(2,3)
    def recover(prev,x,f,s,load,eff):
        S=s*(x-f*prev)/(s-f)
        F=x-S
        y0=f*F+s*S
        y1=y0+load-eff*S
        assert y0==(f+s)*x-f*s*prev
        assert (y0-y1)==eff*(y0-f*x)/(s-f)-load
        return F,S,y0,y1
    a=recover(44,36,f,s,load,eff)
    b=recover(68,36,f,s,load,eff)
    assert a==(Q('4.5'),Q('31.5'),Q('30.6'),Q('21.6'))
    assert b==(Q('31.5'),Q('4.5'),Q('19.8'),Q('28.8'))
    n=0
    for f1,s1 in product([Q(i,10) for i in range(1,10)],repeat=2):
        if f1>=s1:continue
        for F,S in product(range(11),repeat=2):
            assert recover(F/f1+S/s1,F+S,f1,s1,load,s1/2)[:2]==(F,S)
            n+=1
    print(n,'two-rate reconstruction and quiet-forecast constraints passed.')
    print('A and B. Expected tension in quiet and with sound:',*[tuple(map(float,k[2:])) for k in (a,b)])
    assert total == 14641 and n == 4356
    # In the balanced two-row example a symmetric label has accuracy q.
    # Enumerate every rule on the two labels, including both fixed choices.
    half = Q(1, 2)
    best, reversed_score = {}, {}
    pairs = 0
    for i in range(50, 101):
        q = Q(i, 100)
        outcomes = [(p*a[2] + (1-p)*b[2], p*a[3] + (1-p)*b[3])
                    for p in (q, 1-q)]
        choices = tuple(int(audio < quiet) for quiet, audio in outcomes)
        reversed_choices = tuple(int(quiet < audio) for quiet, audio in outcomes)
        costs = {rule: (outcomes[0][rule[0]] + outcomes[1][rule[1]]) / 2
                 for rule in product((0, 1), repeat=2)}
        best[q] = costs[choices]
        reversed_score[q] = costs[reversed_choices]
        assert best[q] == min(costs.values())
        assert reversed_score[q] == max(costs.values())

        # Equal probability of each label and each random offer. Centre
        # the utility at 50. The reference rule always offers quiet.
        pop = Q(0)
        for label, offer in product((0, 1), repeat=2):
            y = 100 - outcomes[label][offer]
            pop += 2*(y-50)*(int(offer == choices[label]) - int(offer == 0))/4
        assert pop == costs[(0, 0)] - best[q] == 9*(q-half)
        for k in range(50, i+1):
            base = Q(k, 100)
            # If both clues are at chance, copying the first suffices.
            flip = Q(0) if q == half else (q-base)/(2*q-1)
            assert 0 <= flip <= half
            assert q*(1-flip) + (1-q)*flip == base
            assert best[base] - best[q] == 9*(q-base)
            pairs += 1
    assert len(best) == 51 and pairs == 1326
    print(f'{len(best)} accuracies passed random-offer scoring. All {pairs} nested pairs checked.')

    # The wear cost remains due if the signal fails and the rule falls
    # back to the baseline. A reversed rule uses the opposite preference.
    base, rich, wear = Q(3, 5), Q(9, 10), Q(1)
    scores = (best[rich], reversed_score[rich], best[base])
    net, inverse, fallback = (best[base] - loss - wear for loss in scores)
    assert (net, inverse, fallback) == (Q('1.7'), Q('-5.5'), Q(-1))
    assert best[base] - best[Q(1)] == Q('3.6')
    print(f'Comparing 90% to 60%, 1 point cost. Net {float(net):+.1f}, '
          f'reversed {float(inverse):+.1f}, loss of signal {float(fallback):+.1f}.')
if __name__=='__main__':run()
