"""R509. Generate and replay both experiments with Python 3.10+ and no dependencies."""
import argparse
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import re

HEADER = ['OPENQASM 2.0;', 'include "qelib1.inc";', 'qreg q[9];', 'creg c[3];']
READ = [f'measure q[{6+i}] -> c[{i}];' for i in range(3)]
LABELS = ['z0', 'z1', 'x0', 'x1']  # 00, 11, ++, --
DIRECT = ('z0', 'z1', 'z0')


def circuit(mode, sources):
    lines = HEADER.copy()

    def gate(name, *args):
        lines.append(name + ' ' + ','.join(f'q[{i}]' for i in args) + ';')

    def cswap(control, a, b):
        gate('cx', b, a)
        gate('ccx', control, a, b)
        gate('cx', b, a)

    for j, state in enumerate(sources):
        for k in (2*j, 2*j+1):
            if state[1] == '1':
                gate('x', k)
            if state[0] == 'x':
                gate('h', k)
    gate('h', 6)
    if mode == 'local':
        gate('h', 7)
    cswap(6, 0, 2)
    cswap(6 if mode == 'whole' else 7, 1, 3)
    gate('h', 6)
    if mode == 'local':
        gate('h', 7)
    gate('h', 8)
    cswap(8, 0, 4)
    cswap(8, 1, 5)
    gate('h', 8)
    return '\n'.join(lines + READ) + '\n'


def replay(source):
    """Exact amplitudes with one common denominator. Accept only the emitted subset."""
    lines = source.splitlines()
    assert lines[:4] == HEADER and lines[-3:] == READ
    v, denominator = [1] + [0]*511, 1
    for line in lines[4:-3]:
        op, operands = line.split()
        assert re.fullmatch(r'q\[[0-8]\](,q\[[0-8]\])*;', operands)
        bits = [1 << int(x) for x in re.findall('[0-8]', operands)]
        assert len(set(bits)) == len(bits) == {'x': 1, 'h': 1, 'cx': 2, 'ccx': 3}[op]
        target, controls = bits[-1], sum(bits[:-1])
        for i in range(512):
            if i & target or (i & controls) != controls:
                continue
            j = i | target
            x, y = v[i], v[j]
            v[i], v[j] = (x+y, x-y) if op == 'h' else (y, x)
        if op == 'h':
            denominator *= 2
    totals = [0]*4
    for i, amplitude in enumerate(v):
        first = ((i >> 6) ^ (i >> 7)) & 1
        second = (i >> 8) & 1
        totals[2*first + second] += amplitude**2
    assert sum(totals) == denominator
    return tuple(F(n, denominator) for n in totals)


def main():
    if not __debug__:
        raise SystemExit('Run without -O. This replay uses assertions.')
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--emit', type=Path, help='write the 130 schedules into a new directory')
    folder = cli.parse_args().emit
    if folder:
        folder.mkdir(parents=True, exist_ok=False)
    print('Ideal circuits, no device data. Joint order ++, +-, -+, --.')
    marginals = []
    for mode, p, q in [('whole', F(3,4), F(61,88)), ('local', F(5,8), F(59,88))]:
        def run(sources, name):
            code = circuit(mode, sources)
            if folder:
                (folder/name).write_text(code, encoding='ascii', newline='\n')
            return replay(code)

        name = 'R509-' + mode + '.qasm'
        direct = run(DIRECT, name)
        example = Path(__file__).with_name(name)
        if example.exists():
            assert example.read_text(encoding='ascii') == circuit(mode, DIRECT)
        assert direct == (p/2, (1-p)/2, p/2, (1-p)/2)
        print(mode, 'direct', *direct, 'first +', sum(direct[:2]), 'second +', direct[0]+direct[2])
        data = [run(s, mode+'-'+'-'.join(s)+'.qasm') for s in product(LABELS, repeat=3)]
        marginals.append([sum(row[:2]) for row in data])
        mix = tuple(sum(col)/64 for col in zip(*data))
        first = sum(mix[:2])
        assert first == F(11,16) and mix[0]/first == q
        print(mode, 'mixture', *mix, 'first +', first, 'second + given first +', mix[0]/first)
    assert marginals[0] == marginals[1]
    print('130 schedules passed. The direct setting also occurs in each 64-setting mixture.')


if __name__ == '__main__':
    main()
