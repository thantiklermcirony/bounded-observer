"""Exact finite tests for Resource.md. Python 3.10+, standard library only."""
from fractions import Fraction
from itertools import permutations, product
from math import comb


def check_reversible(cycles=3):
    # One memory bit, one auxiliary bit, request passes unchanged.
    # Each request selects one of the 24 permutations on (M, F).
    seq = range(1 << cycles)
    d = len(seq)
    gates = list(permutations(range(4)))
    readers = list(product(range(2), repeat=2))
    checked = 0
    weights = [3**(cycles-x.bit_count()) for x in seq]  # noise 1/4
    threshold = [sum(w for w,x in zip(weights,seq) if x.bit_count() <= k)
                 for k in range(cycles+1)]
    for gate in product(gates, repeat=2):
        inverse = [[g.index(i) for i in range(4)] for g in gate]
        for reader in readers:
            channels = [[0]*d for _ in seq]
            images = set()
            for initial, raw, aux in product(range(2),seq,seq):
                m, err, dump = initial, 0, 0
                for t in range(cycles):
                    w, f = (raw >> t) & 1, (aux >> t) & 1
                    m, out = divmod(gate[w][2*m+f], 2)
                    err |= (w ^ reader[m]) << t
                    dump |= out << t
                channels[aux][err] += 1
                images.add((m,err,dump))
                # Inverse using only the final memory, errors and exports.
                recover, tape = 0, 0
                for t in reversed(range(cycles)):
                    w = ((err >> t) & 1) ^ reader[m]
                    out = (dump >> t) & 1
                    m, f = divmod(inverse[w][2*m+out], 2)
                    recover |= w << t
                    tape |= f << t
                assert (m,recover,tape) == (initial,raw,aux)
            assert len(images) == 2*d*d
            assert all(sum(row)==2*d for row in channels)
            assert all(sum(col)==2*d for col in zip(*channels))
            dist = [sum(w*x for w,x in zip(weights,col)) for col in zip(*channels)]
            for k in range(cycles+1):
                assert sum(v for x,v in enumerate(dist) if x.bit_count()<=k) <= 2*d*threshold[k]
            checked += 1
    print(f'{checked} controllers, {checked*2*d*d} histories, every inverse and error tail passed.')


def check_optimum(cycles=8):
    # E=F gives simultaneous equality at every threshold for the iid example.
    total = [0]*(cycles+1)
    for noise in range(1<<cycles):
        wgt = 3**(cycles-noise.bit_count())
        error, memory = 0,1
        for t in range(cycles):
            raw, f = ((117>>t)&1), (noise>>t)&1
            old = memory
            out, memory = memory, raw^f
            assert (out, raw^memory) == (old,f)
            error |= (raw^memory)<<t
        assert noise == error
        total[error.bit_count()] += wgt
    assert total == [comb(cycles,k)*3**(cycles-k) for k in range(cycles+1)]
    assert sum(k*v for k,v in enumerate(total))*4 == cycles * 4**cycles
    print(f'At p=1/4 and T={cycles}, sharp no-error fraction',Fraction(total[0],4**cycles))


def check_autonomous(cycles=6):
    # Deliberately different tasks under one passing-lane XOR rule.
    count = 1 << cycles
    raw_wins = [0]*cycles
    once, repeated = 0, 0
    for request in range(count):
        memory, parity = 0, 0
        for t in range(cycles):
            w = (request>>t)&1
            old = memory
            memory ^= w
            parity ^= w
            assert memory == parity and (memory^old) == w
            raw_wins[t] += memory == w
        for auxiliary in range(count):
            # Intervention after update and before the same turn's action.
            for every in (False,True):
                m, aim, success, waste = 0,0,True,[]
                for t in range(cycles):
                    w = (request>>t)&1
                    m ^= w
                    aim ^= w
                    if every or t == 0:
                        waste.append(m)
                        m = (auxiliary>>t)&1
                    success &= (m == aim)
                if every:
                    repeated += success
                else:
                    once += success
    assert raw_wins == [count]+[count//2]*(cycles-1)
    assert once == count*count//2 and repeated == count
    print('Raw XOR successes by time', raw_wins, 'of', count)
    print('Parity task, all-correct after one or repeated swaps',
          Fraction(once,count*count), Fraction(repeated,count*count))


def quantum_channel(cycles=3):
    # Integer amplitudes. Memory is the low bit, auxiliaries occupy bits 1..T.
    # An orthogonal basis with Bell correlation between memory and the first
    # auxiliary has squared norm 2 before normalization.
    d = 2 << cycles
    n = 1 << cycles
    raw_rows = []
    for w in range(n):
        for label in range(d):
            state = [0]*d
            state[label & ~1] = 1
            state[(label & ~1)^3] = (-1)**(label & 1)
            outputs = {0:state}
            for t in range(cycles):
                bit = (w>>t)&1
                next_states = {}
                for err, v in outputs.items():
                    # Request controls the order of the 3-4-5 rotation coefficients.
                    # A controlled memory flip couples F_t, then memory is projected.
                    a,b = ((3,4),(4,-3))[bit]
                    phi = [0]*d
                    for i in range(0,d,2):
                        flip = (i>>(t+1))&1
                        phi[i+flip] = a*v[i]-b*v[i+1]
                        phi[i+1-flip] = b*v[i]+a*v[i+1]
                    for guess in (0,1):
                        next_states[err | ((bit^guess)<<t)] = [
                            x if (i&1)==guess else 0 for i,x in enumerate(phi)]
                outputs = next_states
            raw_rows.append([sum(x*x for x in outputs[e]) for e in range(n)])
    denom = 2 * 25**cycles
    assert all(sum(row)==denom for row in raw_rows)
    assert all(sum(col)==denom*d for col in zip(*raw_rows))
    # Correlate the request tape with the state by assigning nonproduct weights.
    weights = [1+((j*j+7*j+23)%53) for j in range(n*d)]
    sums = [sum(a*b for a,b in zip(weights,col)) for col in zip(*raw_rows)]
    ordered = sorted(weights, reverse=True)
    for mask in range(1<<n):
        score = sum(v for i,v in enumerate(sums) if (mask>>i)&1)
        assert score <= denom*sum(ordered[:d*mask.bit_count()])
    print(f'Quantum example: {n*d} joint basis inputs and {1<<n} error events verified.')


def check_shared_noise(cycles=6):
    # Correlated auxiliary bits have uniform single-use marginals.
    n = 1<<cycles
    correct = 0
    for common, r0, b0, tape in product(range(2),range(2),range(2),range(n)):
        r, b = r0, b0
        errors = []
        for j in range(cycles):
            w = (tape>>j)&1
            old = (r,b,common)
            r,b,dump = common,w^r^common,b
            assert (w^b^r,dump,r) == old
            errors.append(w^b)
        assert errors == [r0^common]+[0]*(cycles-1)
        correct += not any(errors)
    assert correct == 4*n
    print('One common fair auxiliary value, all-correct fraction',Fraction(correct,8*n))


def check_rings():
    total = 0
    for length in range(1,7):
        n = 1 << length
        shift = [((x<<1)&(n-1)) | (x>>(length-1)) for x in range(n)]
        successful = [0]*(2*length+1)
        for w0 in range(n):
            traces = set()
            for m0, f0 in product(range(n),repeat=2):
                w,m,f = w0,m0,f0
                record = 0
                for j in range(2*length):
                    mark = w^m^f
                    record |= ((mark^w)&1)<<j
                    w,m,f = shift[w],mark,shift[m]
                traces.add(record)
                assert (record==0) == (m0==f0 and shift[m0]==w0)
                errors = (m0^f0)
                discrepancy = shift[m0]^w0
                # Read backwards from the time trace of a single site.
                for k in range(length):
                    x = (-k)%length
                    assert (record&1)==((errors>>x)&1)
                    assert ((record^(record>>1))&1)==((discrepancy>>x)&1)
                    record = (record>>1)^(record>>2)
                total += 1
            assert len(traces) == n*n
            for j in range(2*length+1):
                successful[j] += sum((r&((1<<j)-1))==0 for r in traces)
        assert successful == [2**(3*length-j) for j in range(2*length+1)]
    print('Autonomous rings 1 through 6:',total,'configurations, all one-site inverses passed.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O.')
    check_reversible()
    check_optimum()
    check_autonomous()
    quantum_channel()
    check_shared_noise()
    check_rings()
