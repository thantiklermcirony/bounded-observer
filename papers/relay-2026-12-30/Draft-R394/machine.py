"""Small exhaustive tests of the reversible payload and the two-site scheduler."""
from itertools import product
from math import comb


def words(s, l, radius):
    layers = [[] for _ in range(s+1)]
    for a in product((0, 1), repeat=s):
        layers[sum(a)].append(a)
    ks = [k for k in range(l, s+1) if abs(2*k-s) <= 2*radius]
    c = max(((comb(s, k)-1)//comb(s, k-l)).bit_length() for k in ks)
    images = {}
    for k in ks:
        target = layers[k-l]
        for i, a in enumerate(layers[k]):
            label, rank = divmod(i, len(target))
            z = tuple((label >> j) & 1 for j in range(c))
            assert label < 2**c
            images[a] = target[rank]+(1,)+z
    assert len(set(images.values())) == len(images)
    if c:
        assert any(comb(s,k) > (1 << (c-1))*comb(s,k-l) for k in ks)
    return c, images, layers


def match(pattern):
    # Working bits U and V live in the port. Addresses >= w are scratch.
    w = len(pattern)
    ops = []
    for i, bit in enumerate(pattern):
        loads = [('U', i, 1-bit)]
        if i:
            loads.append(('V', w+i-1, 0))
        ops.extend(loads + [('AND' if i else 'copy', w+i, 0)] + loads[::-1])
    return ops + [('P', 2*w-1, 0)] + ops[::-1]


def program(s, l, c, images):
    ops = []
    for a, dest in images.items():
        ops += match(a+(0,)*(c+1))
        loss = [i for i in range(s) if a[i] > dest[i]]
        gain = [i for i in range(s) if a[i] < dest[i]]
        assert len(loss)-len(gain) == l
        for i, j in zip(loss, gain):
            ops += [('exchange', i, 0), ('exchange', j, 0)]
        ops += [('exchange', i, v) for v, i in enumerate(loss[len(gain):])]
        ops += [('flag', s, l)]
        ops += [('label', i, 0) for i in range(s+1, s+c+1) if dest[i]]
        ops += match(dest)
    return ops


def execute(s, c, l, inp, ops, target):
    # All transition maps are involutions on payload and one bit.
    w = s+c+1
    data = list(inp)+[0]*(2*w-s)
    p = u = v = h = 0
    for seq in [ops, reversed(ops)]:
        for op, i, j in seq:
            if op == 'U':
                u ^= data[i] ^ j
            elif op == 'V':
                v ^= data[i]
            elif op == 'P':
                p ^= data[i]
            elif op == 'copy':
                data[i] ^= u
            elif op == 'AND':
                data[i] ^= u & v
            elif p:
                if op == 'exchange':
                    if h == j and data[i]:
                        h, data[i] = j+1, 0
                    elif h == j+1 and not data[i]:
                        h, data[i] = j, 1
                elif op == 'flag':
                    if h == j and not data[i]:
                        h, data[i] = 0, 1
                    elif h == 0 and data[i]:
                        h, data[i] = j, 0
                else:
                    assert op == 'label'
                    data[i] ^= 1
                # All other commands touch only zero-energy payload or scratch.
                assert 0 <= h <= l and h+sum(data[:s])+l*data[s] == sum(inp)
                assert data[s] or not any(data[s+1:w])
        assert not any((h,p,u,v,*data[w:]))
        assert tuple(data[:w]) == (target if seq is ops else inp+(0,)*(1+c))


def schedule(cmds, m, d):
    # Bare scheduler. Each distinct command applies the identity on payload
    # here. Generate local rules in both directions, then follow all enabled
    # moves from the first vertex. Counts include duplicate edges if present.
    P = len(cmds)
    last = P-1
    rules = []
    def rule(idx, src, dst):
        assert 1 <= len(idx) <= 2 and len(set(idx)) == len(idx)
        rules.extend([(idx,src,dst),(idx,dst,src)])
    rule([last,0], ['restart','.'], ['.','in'])
    for i in range(P-1):
        rule([i,i+1], ['out','.'], ['.','in'])
    for j in range(d):
        k = P+j
        rule([last,k], ['hold','R'], ['restart','N'])
        rule([last,k], ['out','N'], ['hold','H'])
        if j+1 < d:
            rule([k,k+1], ['H','W'], ['D','R'])
        names = cmds if j < m else ['*']*P
        for i, a in enumerate(names):
            rule([i,k], ['in','N'], ['active','S'+a])
            rule([i,k], ['active','E'+a], ['out','N'])
        for a in sorted(set(names)):
            rule([k], ['S'+a], ['E'+a])
    Q = d*(2*P+2)+P+(d-1)+m*len(set(cmds))+(d-m)
    assert len(rules) == 2*Q
    previous, state = None, tuple(['.']*last+['hold','R']+['W']*(d-1))
    seen = set()
    while True:
        assert state not in seen
        seen.add(state)
        moves = []
        for idx, src, dst in rules:
            if [state[i] for i in idx] == src:
                new = list(state)
                for i, x in zip(idx, dst):
                    new[i] = x
                moves.append(tuple(new))
        if previous is not None:
            assert moves.count(previous) == 1
            moves.remove(previous)
        if not moves:
            break
        assert len(moves) == 1
        previous, state = state, moves[0]
    assert state == tuple(['.']*last+['hold']+['D']*(d-1)+['H'])
    assert len(seen) == d*(4*P+3)
    return len(seen), Q


if __name__ == '__main__':
    print("s l c selected inputs commands names forward+reverse command visits")
    for s,l,r in [(4,1,1),(5,2,1),(6,2,1),(7,3,1)]:
        c, images, layers = words(s,l,r)
        ops = program(s,l,c,images)
        for layer in layers:
            for a in layer:
                execute(s,c,l,a,ops,images.get(a,a+(0,)*(1+c)))
        print(s,l,c,len(images),2**s,len(ops),len(set(ops)),2**(s+1)*len(ops))
    print("program real total vertices unit terms")
    for args in [('ab',1,1),('aaa',2,4),('abcba',3,7),('abab',1,48)]:
        print(*args,*schedule(*args))
    print("PASS: exact outputs, energy, clean scratch, reversal and routing multiplicities")
