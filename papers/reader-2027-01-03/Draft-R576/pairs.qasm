OPENQASM 3.0;
include "stdgates.inc";
// Readout stage only. Supply the four conditional center qubits at entry.
// First label = 2*c[0]+c[1], second label = 2*c[2]+c[3].
qubit[4] q;
bit[4] c;
cx q[0], q[1];
cx q[2], q[3];
h q[0];
h q[2];
c = measure q;
