"""Aggregate the proposed R362 rule. Does not certify the apparatus."""
import csv
import sys

HEADER = ['trial', 'left', 'right', 'x', 'y', 'a', 'b', 'initial_L', 'end_L', 'initial_R', 'end_R',
          'handoff_L','handoff_R','complete_L','complete_R']
N, TWICE_THRESHOLD = 9600, 720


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


def classify(total):
    if total<=384:
        return 'Outside the stated protected quantum bound at the chosen risk level'
    if total<=TWICE_THRESHOLD:
        return 'Separating range for the specified models'
    return 'No rejection of the specified alternatives'


def decide(rows):
    total=count=0
    for count,row in enumerate(rows,1):
        if len(row)!=15 or int(row[0])!=count or count>N:
            raise ValueError('invalid launch order or width')
        if any(int(v)!=1 for v in row[11:]):
            raise ValueError('missing handoff or completion flag')
        total+=charge(row[1],row[2],*map(int,row[3:11]))
    if count!=N:
        raise ValueError('incomplete launch count')
    return total, classify(total)


def fixtures():
    def rows(t):
        for i in range(1,N+1):
            if 2*i-1==t:
                yield [i,'P','U',0,-1,0,-1,0,0,0,1,1,1,1,1]
            else:
                yield [i,'P','P',0,0,int(2*i<=t),0,0,0,0,0,1,1,1,1]
    for value,prefix in [(384,'Outside'),(385,'Separating'),(720,'Separating'),(721,'No rejection')]:
        total,msg=decide(rows(value))
        assert total==value and msg.startswith(prefix)
    for field,value,expected in [(0,9,'invalid launch'),(1,'S','inconsistent'),(2,'W','unknown'),
                                  (7,2,'invalid endpoint'),(11,0,'missing'),(14,0,'missing')]:
        data=list(rows(500))
        data[5][field]=value
        try:
            decide(data)
        except ValueError as exc:
            assert str(exc).startswith(expected)
        else:
            raise AssertionError
    for size in [N-1,N+1]:
        data=list(rows(500))
        if size<N:
            data.pop()
        else:
            data.append([size]+data[-1][1:])
        try:
            decide(data)
        except ValueError as exc:
            assert str(exc).startswith('invalid' if size>N else 'incomplete')
        else:
            raise AssertionError
    assert charge('S','S',-1,-1,-1,-1,1,1,0,0)==2
    print("Four threshold cases and eight invalid launch cases checked. Synthetic data only.")


def read(path):
    with open(path,encoding='utf-8-sig',newline='') as stream:
        reader=csv.reader(stream,strict=True)
        if next(reader,None)!=HEADER:
            raise ValueError('unexpected header')
        return decide(reader)


if __name__=='__main__':
    if len(sys.argv)==1:
        fixtures()
    elif len(sys.argv)==2:
        try:
            total,msg=read(sys.argv[1])
        except (ValueError,csv.Error,OSError) as exc:
            raise SystemExit('Inconclusive input: '+str(exc))
        print('Score',total/2,'on',N,'launches.')
        print(msg+'. Conditional on the specified apparatus and stopping rule.')
        print('A log alone cannot establish those conditions.')
    else:
        raise SystemExit('Supply one CSV path or omit it for synthetic checks.')
