"""OpenQASM 3 schedules and direct simulation of the Operational test.
Run with --write NEW_DIRECTORY to export. No observations are loaded.
"""
from math import asin, cos, sin, sqrt, pi
from cmath import exp
from pathlib import Path
import argparse

eta = .811
K = eta**2
alpha = asin(2*K-1)/2
x, y = pi/6, asin((K/2-.009)/(1-K))
# As in DelayCircuit.py, with the nearby non-saturating calibration.
enc = [('ry', alpha+pi/4, 0), ('cx', 1, 0), ('ry', alpha-pi/4, 0),
       ('cx', 1, 0), ('cx', 0, 1)]
inv = [(op, -v if op == 'ry' else v, j) for op, v, j in reversed(enc)]
# Diagonal on compressed labels with energies 0, 1, 1+lambda, lambda.
delay = inv+[('p', -y, 0), ('cx', 0, 1), ('p', -x, 1), ('cx', 0, 1)]+enc
stop = [('barrier',)]
H = lambda j: ('h', j)
X = lambda j: ('x', j)


def schedules():
    for tick in range(3):
        # Reader label qubits 2 and 4 in a common superposition.
        start = enc+stop+[H(2), ('cx', 2, 4)]+(stop+delay)*tick+stop
        gates = start+[X(2), ('cx', 2, 0), X(2), ('cx', 4, 1)]+stop+[H(2), H(4)]
        yield f"op_sum_{tick}", gates, (2, 4), K
        if tick == 2:
            break
        for name, angle in (("plus", x), ("minus", y)):
            # Qubits 3,5 are early/late. Address 00 on A, 01 on B,
            # then 10 on A and 11 on B. Equal register outcomes indicate error.
            gates = start+[H(3), ('cx', 3, 5)]
            gates += [X(3), X(2), ('ccx', 3, 2, 0), X(2), X(3),
                      X(5), ('ccx', 5, 4, 1), X(5)]
            gates += stop+delay+stop
            gates += [X(2), ('ccx', 3, 2, 0), X(2), ('ccx', 5, 4, 1)]
            gates += [('p', pi-angle, 3)]
            if name == "minus":
                gates += [('p', pi, 2)]
            gates += stop+[H(j) for j in (2, 3, 4, 5)]
            yield f"op_{name}_{tick}", gates, (2, 3, 4, 5), 0.
    change = K*sin(2*x)-(1-K)*sin(2*y)
    for j in range(2):
        for name, sign in (("plus", 1), ("minus", -1)):
            gates = enc+stop+[('rx', -sign*pi/2, j)]+(stop+delay)*2+stop+[H(1-j)]
            yield f"op_kick_{j}_{name}", gates, (1-j,), (1+sign*change)/2


def qasm(gates, out):
    lines = ['OPENQASM 3.0;', 'include "stdgates.inc";', 'qubit[6] q;',
             f'bit[{len(out)}] result;']
    for op, *vs in gates:
        if op == 'barrier':
            lines.append('barrier q;')
            continue
        if op in ('ry', 'rx', 'p'):
            op += f'({vs.pop(0):.17g})'
        lines.append(op+' '+', '.join(f'q[{j}]' for j in vs)+';')
    lines += [f'result[{i}] = measure q[{j}];' for i, j in enumerate(out)]
    return '\n'.join(lines)+'\n'


def simulate(gates, out):
    # q[0] is least significant in the integer index.
    state = [1.]+[0.]*63
    for op, *args in gates:
        if op == 'barrier':
            continue
        t = args.pop(0) if op in ('rx', 'ry', 'p') else 0.
        target = 1 << args.pop()
        controls = sum(1 << j for j in args)
        c, s = cos(t/2), sin(t/2)
        for i in range(64):
            if i & target or (i & controls) != controls:
                continue
            a, b = state[i], state[i+target]
            if op == 'h':
                pair = (a+b)/sqrt(2), (a-b)/sqrt(2)
            elif op == 'p':
                pair = a, b*exp(1j*t)
            elif op == 'rx':
                pair = c*a-1j*s*b, c*b-1j*s*a
            elif op == 'ry':
                pair = c*a-s*b, c*b+s*a
            else:
                assert op in ('x', 'cx', 'ccx')
                pair = b, a
            state[i], state[i+target] = pair
    assert abs(sum(abs(a)**2 for a in state)-1) < 1e-13
    def event(i):
        bits = [(i >> j) & 1 for j in out]
        if len(bits) == 1:
            return bits == [0]
        n = len(bits)//2
        return bits[:n] == bits[n:]
    return sum(abs(a)**2 for i, a in enumerate(state) if event(i))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--write', type=Path)
    directory = p.parse_args().write
    if directory:
        directory.mkdir(exist_ok=False)
    seen = set()
    for name, gates, out, ideal in schedules():
        result = simulate(gates, out)
        assert abs(result-ideal) < 1e-13 and name not in seen
        print(f"{name:<19} {result:.9f}")
        seen.add(name)
        if directory:
            (directory/(name+'.qasm')).write_bytes(qasm(gates, out).encode('ascii'))
    assert len(seen) == 11
    print("Eleven ideal settings. No hardware results.")


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Enable assertions.")
    main()
