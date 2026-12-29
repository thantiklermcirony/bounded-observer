"""Regenerate interactive comparison values from both joint Hamiltonians."""
import json
from pathlib import Path
from math import pi
import sys
import numpy as np
from device import I, UNITS, hamiltonian, close
from alias import alternative


def readings(channel):
    p0 = channel(I/2)[0, 0].real
    f = sum(np.vdot(u, channel(u)).real for u in UNITS)/4
    assert -1e-10 < p0 <= 1+1e-10 and -1e-10 < f <= 1+1e-10
    return [float(round(p0, 9)), float(round(f, 9))]


def main():
    first, second = hamiltonian(), alternative()
    trace = []
    for j in range(361):
        t = (57+j/120)*pi/60
        trace.append(readings(first(t))+readings(second(t)))
    for j in range(0, 361, 120):
        close(trace[j][:2], trace[j][2:])
    close(trace[40][2:], [1., .25])
    close(trace[80][2:], [.5, 1.])
    if '--values' in sys.argv:
        print(json.dumps(trace, separators=(',', ':')))
        return
    page = Path(__file__).with_name("index.html").read_text(encoding='utf8')
    data = json.loads(page.split("const data=")[1].split(";")[0])
    close(data, trace, 1.1e-9)
    print("All 1,444 interactive values agree with both joint diagonalizations.")
    print("Times 57, 58, 59 and 60 match. Hidden reset and return passed. Synthetic only.")


if __name__ == "__main__":
    main()
