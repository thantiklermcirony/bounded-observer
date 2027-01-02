OPENQASM 3.0;
include "stdgates.inc";

// Adaptive balanced-flag readout for R576 Observe section 3.
// q[0],q[1] are one like-flag pair. q[2],q[3] are the other.
// The first logical bit of each pair is the HIGH bit of the register.
// Register d = b_mid is the XOR of the Bell labels. e = m_out is the output.
// Classical sign is positive exactly when (d==0 and e==0) or (d!=0 and e!=d).
// Multiply this sign by the product of the four observed left parities.
// Choose same axes on positive result, different axes on negative result.
// Four CNOTs plus one for d=0 or 3. No minimality claim.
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
    ry(-5.176036589385496) q[1];
    cx q[0], q[1];
    ry(0.7297276562269663) q[0];
}
m_out[1] = measure q[0];
m_out[0] = measure q[1];
