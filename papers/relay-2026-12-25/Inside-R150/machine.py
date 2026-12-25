"""R150. Reversible local streaming, relays and order records. Python >=3.10."""
from copy import deepcopy
from itertools import product

N, SLOTS = 2097176, 32
# One excitation per named route and one marker per marker track.
SPEED = dict(A=0, B=4, late=0, wait=0, short=0, earlier=0, near=0, far=0, bn=4, bf=4)
H, WAIT, F, G = ('late', 12), ('wait', 12), ('B', 12), ('B', 6)
TAGS = 'alpha beta b y4 x5 y5 G30 F40 F41 F50 F51 G31 X4 Y4 X5 Y5'.split()
CODE = {v: 1 << i for i, v in enumerate(TAGS)}


def routes(no_wait=False, separate=False):
    paths = {}
    for bit in range(2):
        prefix = [H] * bit
        fast = [F] if no_wait else [F, WAIT]
        tags = {len(prefix)+i*len(fast)-1: 'F'+str(i)+str(bit) for i in (4, 5)}
        if bit:
            tags[0] = 'b'
        paths['f'+str(bit)] = 'A', prefix+fast*5, tags
        prefix = [('late' if separate else 'earlier', 12)] if bit else [('short', 12)]
        tags = {3: 'G3'+str(bit), 0: 'beta' if bit else 'alpha'}
        paths['g'+str(bit)] = 'A', prefix+[G]*3, tags
    for home, near, far in [('A', 'near', 'far'), ('B', 'bn', 'bf')]:
        for letter, a, b in [('X', far, near), ('Y', near, far)]:
            for m in (4, 5):
                tag = letter+str(m)
                later = tag in (('Y4', 'X5') if home == 'A' else ('Y4', 'Y5'))
                lead = [('short' if home == 'A' else 'bn', 12)] if later else []
                names = {m+2+int(later): tag}
                if later:
                    names[0] = tag.lower()
                paths[home+tag] = home, lead+[(a, 6)]*3+[(b, 12)]*m, names
    return paths


def initial(paths, distance, shift=0, scale=1):
    pos = dict(A=0, B=distance, near=24, far=72, short=12, earlier=612, late=624, wait=768,
               bn=distance+16, bf=distance+32)
    pos = {h: (scale*x+shift) % N for h, x in pos.items()}
    rays = {key: (pos[h], 0, False) for key, (h, _, _) in paths.items()}
    logs = {h: [0, [0]*SLOTS] for h in 'AB'}
    return pos, rays, logs


def stream(paths, state, sign):
    pos, rays, _ = state
    for h, v in SPEED.items():
        pos[h] = (pos[h]+sign*v) % N
    for key, (x, i, back) in rays.items():
        v = -12 if back else paths[key][1][i][1]
        rays[key] = ((x+sign*v) % N, i, back)


def scatter(paths, state, reverse):
    # Within each bank the pairs are disjoint. Invert in reverse bank order,
    # including for coincident home and mirror markers.
    pos, rays, _ = state
    for key, (x, i, back) in rays.items():
        home, legs, _ = paths[key]
        for mirror in ((False, True) if reverse else (True, False)):
            if mirror:
                if x == pos[legs[i][0]]:
                    back = not back
            elif x == pos[home]:
                if back and i+1 < len(legs):
                    i, back = i+1, False
                elif not back and i > 0:
                    i, back = i-1, True
        rays[key] = (x, i, back)


def record(paths, state, reverse):
    pos, rays, logs = state
    clicks = dict(A=0, B=0)
    for key, (x, i, back) in rays.items():
        home, _, tags = paths[key]
        if back and x == pos[home] and i in tags:
            clicks[home] |= CODE[tags[i]]
    for home, mask in clicks.items():
        if mask:
            pointer, cells = logs[home]
            slot = (pointer-int(reverse)) % SLOTS
            cells[slot] ^= mask
            logs[home][0] = (pointer+1-2*int(reverse)) % SLOTS
    return clicks


def step(paths, state, reverse=False):
    if reverse:
        scatter(paths, state, True)
        record(paths, state, True)
        stream(paths, state, -1)
    else:
        stream(paths, state, 1)
        clicks = record(paths, state, False)
        scatter(paths, state, False)
        return clicks


def word(mask):
    return '+'.join(tag for tag in TAGS if mask & CODE[tag])


def run(d, ticks=9100, shift=0, scale=1, **options):
    paths = routes(**options)
    state = initial(paths, d, shift, scale)
    start = deepcopy(state)
    # External audit only. No time or deadline enters step().
    traces = dict(A=[], B=[])
    for t in range(1, ticks+1):
        for h, mask in step(paths, state).items():
            if mask:
                traces[h].append((t, word(mask)))
    for h, (ptr, cells) in state[2].items():
        assert len(traces[h]) == ptr < SLOTS
        assert [word(k) for k in cells[:ptr]] == [k for _, k in traces[h]]
        assert not any(cells[ptr:])
    for _ in range(ticks):
        step(paths, state, True)
    assert start == state
    return traces


def complete(trace):
    return ([w for _, w in trace['A']] ==
            'alpha+y4+x5 Y4 X4 X5 Y5 beta b G30 F40 F41 F50 F51 G31'.split())


def main():
    actual = run(144)
    assert actual == run(144, shift=N-21)
    assert complete(actual)
    assert [t for t, _ in actual['A']] == [
        2, 68, 70, 76, 78, 102, 104, 2396, 2460, 4124, 5084, 8412, 8796]
    assert actual['B'] == [(3, 'y4+y5'), (54, 'Y4'), (60, 'Y5'), (66, 'X4'), (69, 'X5')]
    for h, rows in actual.items():
        print(h, 'memory:', ' '.join(w for t, w in rows))
        print(h, 'external audit ticks:', ' '.join(str(t) for t, w in rows))
    separate = run(144, separate=True)
    assert not complete(separate)
    assert separate['A'][5] == (104, 'beta+b')
    assert separate['A'][-1][0] == 8924
    print('Late launches tied: both nestings survive, strict launch test abstains.')
    bare = run(144, no_wait=True)
    assert not complete(bare) and (540, 'F40') in bare['A']
    print('Removed the fast delay line: no nested witness.')
    failed = run(145)
    assert failed['A'] == actual['A'][:7] and failed['B'] == actual['B']
    print('One cell off: local races survive, distant comparison lost.')
    result = {d: complete(run(d)) for d in range(137, 145)}
    assert result == {d: d==144 for d in range(137, 145)}
    print('Point contact, cells 137 to 144:', *(int(ok) for ok in result.values()))
    # Test arbitrary labels, coincident markers and dirty memory.
    paths = routes()
    for flag, back, idx in product((0, 1), (False, True), range(11)):
        state = initial(paths, 0)
        pos, rays, logs = state
        for h in pos:
            pos[h] = (N-2-flag*SPEED[h]) % N
        for k, (_, legs, _) in paths.items():
            j = idx % len(legs)
            v = -12 if back else legs[j][1]
            rays[k] = ((N-2-flag*v) % N, j, back)
        for log in logs.values():
            log[:] = [31, [123]*SLOTS]
        start = deepcopy(state)
        step(paths, state)
        step(paths, state, True)
        assert start == state
    print('Reverse recovery passed on all 13 trials and 44 extra configurations.')


if __name__ == '__main__':
    main()
