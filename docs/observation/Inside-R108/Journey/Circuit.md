[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R108/Journey/Circuit.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# A finite circuit for the decision

[Journey](README.md) · [Error budget](Accuracy.md) · [Check](../../../../papers/observation-2026-12-24/Inside-R108/Journey/check.py) · [Sites and bounds](../../../../papers/observation-2026-12-24/Inside-R108/Journey/results.txt)

For each 24-qubit phase register use the positive discrete Fourier transform. A binary fraction $j l/N$ splits into the contributions of the bits of the output index $l$. Factoring $e^{2\pi i j l/N}$ this way yields the usual Hadamard and controlled-phase circuit with final reversal, at most 24 Hadamards, 276 pair phases and 12 swaps per register. Equivalently define these three finite unitaries directly. The exact phases and their implementation at the assigned bonds are assumptions.

Let $x,y,z$ be the three unsigned 24-bit bin indices. On zero input to any one slot set the flag to zero. Otherwise the common signal conversion factor cancels and
$$
Q=\frac{y^3(x^3+z^3+2(xz)^{3/2})}{4(xz)^3}.
$$
Set $a=103(xz)^3,\ b=25y^3(x^3+z^3),\ c=2500 y^6(xz)^3$. Then $Q>1.03$ if and only if $`a<b`$ or $`(a-b)^2<c`$. This follows by moving the radical to one side and checking the sign before squaring. Equality is assigned to E. Use unsigned comparisons and square the absolute difference. The first two integers are below $2^{151}$, the square below $2^{302}$ and $c<2^{300}$. No real root or logarithm is evaluated by the circuit.

For example, allocate 384-bit words and record the ordinary Boolean computation reversibly on clean ancillas. Fewer than 100 word operations suffice, including repeated multiplication for the small powers, constant multiplication, comparisons, conditional subtraction and zero tests. In one multiplication form the partial products by AND and add at most 384 rows by ripple carry. The stated word size covers every positive partial sum. A full adder uses two XORs, two ANDs and one XOR for the mutually exclusive carries. A NOT and a carry-in implement subtraction. Use fewer than 100 elementary gates per bit per row including copies, comparisons and bookkeeping. AND into a fresh target uses a Toffoli, XOR uses two controlled NOTs. Retaining all temporary bits until the reverse journey costs fewer than $100\cdot100\cdot384^2<10^{10}$ forward gates and that many fresh bits. Copy the result by the tip operation and let the reverse computation erase the intermediate work. The architecture allows an arbitrary internal gate at a fixed bond. A model of how to address that many internal degrees of freedom remains a separate construction.

The site calculation uses alternating rational bounds for $\pi=16\arctan(1/5)-4\arctan(1/239)$ and for the sine at fractions $(16i+1)/192$ of $\pi$. It certifies the ceilings, including the gap to the buffer and the space for the circuit after the third sensor. The numerical decoder checks are controls for the formula. The algebra covers the unsampled words.
