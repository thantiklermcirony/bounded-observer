"""Two-delay experiment. Pure Python. Optional export as 12 OpenQASM 3 circuits."""
from cmath import exp
from math import asin, cos, pi, sin, sqrt
from pathlib import Path
import argparse

eta = .81
a = pi/6
K = eta**2
alpha = asin(2*K-1)/2
lam = asin((K/2-.01)/(1-K))/a
E = 1+lam
# Encoding maps |00>, |01>, |10>, |11> to ground, code, minus double,
# auxiliary respectively. The left qubit in these kets is q[0].
enc = [('ry', 0, alpha+pi/4), ('cx', 1, 0), ('ry', 0, alpha-pi/4),
       ('cx', 1, 0), ('cx', 0, 1)]
dec = [(op, j, t if op == 'cx' else -t) for op, j, t in reversed(enc)]
# Energies in label order are 0, 1, E, lambda. Extra phase +2a on |11>.
phase = [('p', 0, -E*a), ('p', 1, -a), ('p', 0, a), ('p', 1, a),
         ('cx', 0, 1), ('p', 1, -a), ('cx', 0, 1)]
step = dec + phase + enc


def apply(gates, state):
    # Check in physical qubit order. A positive read is computational 0 after H.
    x = list(state)
    for op, j, v in gates:
        mask = 2 >> j
        if op == 'cx':
            x = [x[i ^ (2 >> v)] if i & mask else x[i] for i in range(4)]
            continue
        if op == 'p':
            x = [y*exp(1j*v) if i & mask else y for i, y in enumerate(x)]
            continue
        c, s = cos(v/2), sin(v/2)
        for i in range(4):
            if i & mask:
                continue
            b, d = x[i], x[i | mask]
            if op == 'ry':
                pair = c*b-s*d, s*b+c*d
            elif op == 'rx':
                pair = c*b-1j*s*d, -1j*s*b+c*d
            else:
                assert op == 'h'
                pair = (b+d)/sqrt(2), (b-d)/sqrt(2)
            x[i], x[i | mask] = pair
    return x


def check_step():
    t = sqrt(.5)
    basis = [[cos(alpha), 0, 0, sin(alpha)], [0, t, t, 0],
             [-sin(alpha), 0, 0, cos(alpha)], [0, -t, t, 0]]
    for j, (v, f) in enumerate(zip(basis, (0, 1, E, lam))):
        prep = apply(enc, [int(i == j) for i in range(4)])
        assert max(abs(x-y) for x, y in zip(prep, v)) < 1e-14
        for m in (1, 2):
            out = apply(step*m, v)
            assert max(abs(x-y*exp(-1j*m*a*f)) for x, y in zip(out, v)) < 1e-14


def program(gates, read):
    lines = ['OPENQASM 3.0;', 'include "stdgates.inc";', 'qubit[2] q;', 'bit result;']
    for op, j, v in gates:
        if op == 'cx':
            lines.append(f'cx q[{j}], q[{v}];')
        elif op == 'h':
            lines.append(f'h q[{j}];')
        elif op == 'barrier':
            lines.append('barrier q;')
        else:
            lines.append(f'{op}({v:.17g}) q[{j}];')
    lines.append(f'result = measure q[{read}];')
    return '\n'.join(lines)+'\n'


def run(output):
    check_step()
    results = {}
    stop = [('barrier', 0, 0)]
    for j in (0, 1):
        for m in (0, 1, 2):
            read = j if m == 0 else 1-j
            pair = []
            label = f"contrast_{j}" if not m else f"from_{j}_to_{read}_steps_{m}"
            for sign, name in ((1, 'plus'), (-1, 'minus')):
                if m == 0:
                    gates = [('ry', 1, sign*pi/2)] + enc + stop
                else:
                    gates = enc + stop + [('rx', j, -sign*pi/2)] + stop + (step + stop)*m
                gates += [('h', read, 0)]
                x = apply([g for g in gates if g[0] != 'barrier'], [1, 0, 0, 0])
                assert abs(sum(abs(v)**2 for v in x)-1) < 1e-13
                pair.append(sum(abs(v)**2 for i, v in enumerate(x) if not i & (2 >> read)))
                results[f"{label}_{name}.qasm"] = program(gates, read)
            delta = pair[0]-pair[1]
            theory = eta if m == 0 else K*sin(m*a)-(1-K)*sin(m*a*lam)
            assert abs(delta-theory) < 1e-13
            print(f"{label:<20s} {pair[0]:.9f} {pair[1]:.9f} {delta:.9f}")
    assert len(results) == 12
    if output:
        output.mkdir(exist_ok=False)
        for name, content in results.items():
            (output/name).write_bytes(content.encode('ascii'))


if __name__ == '__main__':
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument('--write', type=Path, help='Create a new folder for the circuit files.')
    if not __debug__:
        raise SystemExit("Enable assertions.")
    print("Ideal local simulation  P(0|plus)  P(0|minus) difference")
    run(args.parse_args().write)
    print("One and two uses of the same step. No hardware data.")
