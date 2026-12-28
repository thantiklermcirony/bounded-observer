"""Aggregate the proposed R361 rule. Does not certify the apparatus."""
import csv
import sys

HEADER = ['trial', 'left', 'right', 'x', 'y', 'a', 'b', 'initial_L', 'end_L', 'initial_R', 'end_R']
N, TWICE_THRESHOLD = 48000, 2256


def charge(left, right, x, y, a, b, i, j, k, l):
    """Return cost in half-units. -1 means unavailable on an audit."""
    if left not in ('P','U','S') or right not in ('P','U','S'):
        raise ValueError('unknown mode')
    if any(t not in (0,1) for t in (i,j,k,l)):
        raise ValueError('invalid endpoint')
    for flag,q,r in [(left,x,a),(right,y,b)]:
        allowed = (0,1) if flag=='P' else (-1,)
        if q not in allowed or r not in allowed:
            raise ValueError('inconsistent play or audit')
    if left==right=='P':
        return 2*int((a^b)!=(x*y))
    return int((left=='U' and i!=j) or (left=='S' and i==j)) + int(
               (right=='U' and k!=l) or (right=='S' and k==l))


def decide(rows):
    total=count=0
    for count,row in enumerate(rows,1):
        if len(row)!=11 or int(row[0])!=count or count>N:
            raise ValueError('invalid launch order or width')
        total+=charge(row[1],row[2],*map(int,row[3:]))
    if count!=N:
        raise ValueError('incomplete launch count')
    return total, total<=TWICE_THRESHOLD


def fixtures():
    def rows(losses):
        for i in range(1,N+1):
            yield [i,'P','P',0,0,int(i<=losses),0,0,0,0,0]
    if decide(rows(1128))!=(2256,True) or decide(rows(1129))!=(2258,False):
        raise AssertionError
    for bad, expected in (
        ([], 'incomplete launch count'),
        ([[2,'P','P',0,0,0,0,0,0,0,0]], 'invalid launch order or width'),
        ([[1,'P','U',0,1,0,-1,0,0,0,0]], 'inconsistent play or audit'),
        (list(rows(0))+[[N+1,'P','P',0,0,0,0,0,0,0,0]], 'invalid launch order or width'),
    ):
        try:
            decide(bad)
        except ValueError as exc:
            if str(exc) != expected:
                raise AssertionError(str(exc)) from exc
            continue
        raise AssertionError
    assert charge('P','S',0,-1,0,-1,0,0,1,1)==1
    assert charge('U','S',-1,-1,-1,-1,0,1,1,1)==2
    print("Synthetic scoring checks only. Cutoff and first excess passed.")
    print("Incomplete input, wrong order and mode mismatch rejected. Audit costs checked.")


if __name__ == '__main__':
    if len(sys.argv)==1:
        fixtures()
    elif len(sys.argv)==2:
        try:
            with open(sys.argv[1], encoding='utf-8-sig',newline='') as fh:
                reader=csv.reader(fh,strict=True)
                if next(reader, None)!=HEADER:
                    raise ValueError('unexpected header')
                total,reject=decide(reader)
            print('Total',total/2,'of',N)
            print('Rejection cutoff reached if protocol assumptions hold' if reject else 'Null not rejected')
        except (ValueError, csv.Error, OSError) as exc:
            raise SystemExit('Inconclusive input: '+str(exc))
    else:
        raise SystemExit('Supply one CSV path or omit it for synthetic checks.')
