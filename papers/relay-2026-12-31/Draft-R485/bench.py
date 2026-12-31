"""Emit 24 R485 circuits and check them exactly. No online execution."""
from fractions import Fraction
from pathlib import Path
import argparse
import math
import re


def circuit(bits, flips):
    text = ['OPENQASM 2.0;', 'include "qelib1.inc";', 'qreg q[5];', 'creg c[2];']
    text += [f'x q[{j}];' for j in range(3) if bits & (1 << j)]

    def sign(aux):
        text.extend(['barrier q;', f'h q[{aux}];', 'cx q[1],q[0];',
                     f'ccx q[{aux}],q[0],q[1];', 'cx q[1],q[0];',
                     f'h q[{aux}];', 'barrier q;'])

    sign(3)
    text.append('cz q[2],q[0];')
    for _ in range(flips):
        text += ['barrier q;', 'x q[2];']
    text += ['barrier q;', 'cz q[2],q[1];']
    sign(4)
    text += ['measure q[3] -> c[0];', 'measure q[4] -> c[1];']
    return '\n'.join(text)+'\n'


def readout(text):
    """Only the generated instructions. Amplitudes have denominator sqrt(norm)."""
    v, norm = [1]+[0]*31, 1
    lines = text.splitlines()
    assert lines[:4] == ['OPENQASM 2.0;', 'include "qelib1.inc";', 'qreg q[5];', 'creg c[2];']
    assert lines[-2:] == ['measure q[3] -> c[0];', 'measure q[4] -> c[1];']
    for line in lines[4:-2]:
        if line == 'barrier q;':
            continue
        op, xs = line[:-1].split(' ')
        assert line.endswith(';') and re.fullmatch(r'q\[[0-4]\](,q\[[0-4]\])*', xs)
        q = [1 << int(x[2]) for x in xs.split(',')]
        assert len(q) == len(set(q)) == dict(x=1,h=1,cx=2,cz=2,ccx=3)[op]
        if op == 'h':
            norm *= 2
        w = [0]*32
        for i, value in enumerate(v):
            if op == 'h':
                w[i & ~q[0]] += value
                w[i | q[0]] += -value if i & q[0] else value
            elif op == 'cz':
                w[i] += -value if all(i & mask for mask in q) else value
            else:
                j = i ^ q[-1] if all(i & mask for mask in q[:-1]) else i
                w[j] += value
        v = w
        assert sum(x*x for x in v) == norm
    return tuple(Fraction(sum(x*x for i, x in enumerate(v) if i >> 3 == label), norm)
                 for label in range(4))


def check(dest=None):
    if dest is not None:
        dest.mkdir(exist_ok=False)
    print('Exact ideal distributions in bit order c[1]c[0] = 00 01 10 11')
    for flips, name in enumerate(['AA', 'ABA', 'ABBA']):
        rows = []
        for bits in range(8):
            source = circuit(bits, flips)
            if dest is not None:
                path = dest / f'{name}_{bits:03b}.qasm'
                path.write_text(source, encoding='ascii', newline='\n')
                assert source == path.read_text('ascii')
            row = readout(source)
            same = (bits & 1) == ((bits >> 1) & 1)
            expected = (1,0,0,0) if same else ((0,1,1,0) if flips == 1 else (1,0,0,1))
            assert row == tuple(Fraction(x, sum(expected)) for x in expected)
            rows.append(row)
        p = tuple(sum(col)/8 for col in zip(*rows))
        assert p[1]+p[2] == Fraction(flips % 2, 2)
        print(name, *p, 'change', p[1]+p[2])
    n, alpha = 1024, 0.01
    print('24 exact circuit checks passed. No device data.')
    print('Independent shots per setting', n, '99% contrast radius',
          format(math.sqrt(3*math.log(2/alpha)/(4*n)), '.5f'))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable Python assertions.')
    parser = argparse.ArgumentParser()
    parser.add_argument('--emit', type=Path, help='new output directory for OpenQASM 2')
    check(parser.parse_args().emit)
