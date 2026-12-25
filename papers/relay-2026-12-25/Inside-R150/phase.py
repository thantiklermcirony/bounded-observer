"""Alignment cost of a point mirror. Uses the same streaming and scattering banks."""
from fractions import Fraction as Q
from math import lcm
from machine import run, complete


def schedule(d):
    # Time and distance in original ticks and cells.
    times = []
    result = {}
    for name, starts, speed, count in [('F', (0,104), 12,5), ('G',(2,102),6,3)]:
        for bit, t in enumerate(starts):
            for i in range(1,count+1):
                meeting = Q(d+speed*t, speed-4)
                home = Q(d+16*meeting, 12)
                t = home + (128 if speed==12 else 0)
                times.extend([meeting, home, t])
                if name=='F':
                    assert meeting.denominator in (1,2,4,8)
                else:
                    assert meeting.denominator in (1,2,4)
                assert 4 % t.denominator == 0
                if i >= (4 if name=='F' else 3):
                    result[name+str(i)+str(bit)] = t
    return lcm(*(a.denominator for a in times)),result


def main():
    for d in range(1,4097):
        factor, marks = schedule(d)
        assert factor == Q(d,8).denominator
        assert marks['F40']-marks['G30'] == 64-12*(d-144)
        assert marks['G31']-marks['F51'] == 384+8*(d-144)
        observed = (marks['G30'] < marks['F40'] and marks['F51'] < marks['G31'])
        assert observed == (97<=d<=149)
    print('4096 integer spacings: exact minimum subdivision for this schedule = denominator of D/8.')
    print('Strict moving test with fixed wiring iff 97 <= D <= 149, ignoring wrap and deadline.')
    # A detector is still a point. No rounding or filtering of contacts.
    for d in (96,97,137,138,139,140,141,142,143,144,145,149,150):
        factor, marks = schedule(d)
        f = factor
        trace = run(d, ticks=9100*f, scale=f)
        for key,t in marks.items():
            assert any(key in w.split('+') and tick == f*t for tick,w in trace['A'])
        assert complete(trace)==(97<=d<=149)
        print('D',d,'factor',f,'strict',complete(trace))
    print('13 complete forward and reverse replays including all eight residues and both boundaries.')


if __name__=='__main__':
    main()
