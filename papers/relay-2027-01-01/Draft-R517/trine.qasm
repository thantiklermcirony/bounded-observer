OPENQASM 2.0;
include "qelib1.inc";
// R517. Data registers 0,1,2. Ancillas 3 and 4.
// Zero means plus. The final two-bit string is first sign then second.
qreg q[5];
creg c[2];
ry(2*pi/3) q[1];
ry(2*pi/3) q[2];
ry(2*pi/3) q[2];
h q[3];
cswap q[3],q[0],q[1];
h q[3];
h q[4];
cswap q[4],q[0],q[2];
h q[4];
measure q[3] -> c[1];
measure q[4] -> c[0];
