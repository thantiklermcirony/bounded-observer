OPENQASM 3.0;
include "stdgates.inc";

// R577 Repaired Adaptive 4/5-CNOT Collective Readout for 2-2 Balanced Flag Branches
// q[0], q[1] are one like-flag pair (z = +1); q[2], q[3] are the other (z = -1).
// The first qubit of each pair is the HIGH bit of its 2-bit register.
// Register d = b_mid (q[2] high, q[3] low); e = m_out (q[0] high, q[1] low).
// Classical sign is +1 iff (d == 0 and e == 0) or (d != 0 and e != d), else -1.
// Multiply this sign by the product of all four observed left parities prod_r p_r.
// Classify positive as same axes (S), negative as different axes (D).
// Uses 4 CNOTs on d=01,10 and 5 CNOTs on d=00,11 (avg 4.5 on 2-2, exact 31/16 across
// all outer-parity-averaged flag strings). Gate minimality is open (no minimality claim).
qubit[4] q;
bit[2] b_mid;
bit[2] m_out;

cx q[0], q[1];
cx q[2], q[3];
h q[0];
h q[2];
cx q[0], q[2];
cx q[1], q[3];
b_mid[1] = measure q[2];
b_mid[0] = measure q[3];

if (b_mid == "01") {
    h q[1];
}
if (b_mid == "10") {
    h q[0];
}
if (b_mid == "11") {
    cx q[0], q[1];
    h q[0];
}
if (b_mid == "00") {
    ry(-5.176036589385496) q[0];
    ry(-5.176036589385497) q[1];
    cx q[0], q[1];
    ry(0.729727656226966) q[0];
}
m_out[1] = measure q[0];
m_out[0] = measure q[1];
