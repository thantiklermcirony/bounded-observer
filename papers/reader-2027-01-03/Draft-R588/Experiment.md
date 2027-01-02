# Two motions that agree forever can disagree with certainty

**Bounded Observer R588 · A local simulation and a test of relative orientation**  
[Reproduction](wheel.py) · [Results](wheel.txt) · [Plus circuit](plus.qasm) · [Minus circuit](minus.qasm) · [Longer comparisons](Chain.md)

A device contains two independent spins. We may read their Z signs repeatedly. For one device the spins have the same generator. For the other the second generator points the opposite way. No amount of separate Z reading can tell these devices apart, even with exact timestamps and every possible starting bit string. One extra kind of reading makes their predictions disjoint in a single ideal trial.

## 1. The two models

Let $h=(\sqrt2 X+Z)/\sqrt3$, with $X,Z$ the usual Pauli signs, and

```math
 H_s=h_0+s h_1,\qquad s\in\{+1,-1\}.
```

Use a known starting string or a completely mixed specimen followed by two individual readings. Each individual transition probability is an absolute square. Since $h$ is real, replacing the second exponential by its conjugate preserves those probabilities at every time. Inductively every branch under individual readings is conjugated on the second factor alone. This holds for omissions, repetitions and adaptive choices. Any statistics formed by classically comparing the resulting lists therefore agree.

Neither Hamiltonian includes an interaction. Both give connected configuration graphs. Their diagonal energies have different relative signs, which a common reflection or a diagonal phase change cannot remove.

## 2. The deciding experiment

1. Record both initial bits. Set $p_0=+1$ for equal and $-1$ for different.
2. Wait $t=\pi/3$ in the stated energy units.
3. Read only whether the bits agree, preserving coherence within each answer. Denote the sign by $p_1$. This requires a Lüders measurement of $Z_0 Z_1$.
4. Wait the same interval again. Record final parity $p_2$.

**Prediction.** The product $p_0p_1p_2$ is $-s$ with probability one in these ideal models. With an even starting record the plus model always changes parity between the last two readings. The minus model always keeps it. An odd starting record reverses these two statements. Ignoring the starting parity is a genuine failure for a uniformly mixed start.

| Start 00 | Middle parity | Possible final strings | Joint probability of each listed string and middle answer |
|---|---|---|---:|
| Plus | Equal | 01, 10 | 1/4 |
| Plus | Different | 00, 11 | 1/4 |
| Minus | Equal | 00, 11 | 1/4 |
| Minus | Different | 01, 10 | 1/4 |

A control that reads both bits at midpoint and then compares them gives probability one half of a parity change in both models. The same control follows from replacing the parity measurement by parity followed by complete dephasing inside its two answer spaces.

## 3. Derivation

Use Bloch vectors $a_j$ for the Z question in the Heisenberg picture at $jt$, $j=0,1,2$. Define $d=a_1\cdot a_2$ and $D=a_0\cdot(a_1\times a_2)$ for the plus spin. The opposite motion has the same dot products and opposite triple product. The signed Lüders channel is the anticommutator divided by two. Applying it to the middle and final parity signs and taking the initial expectation gives

```math
 \mathbb E[p_1p_2\mid\text{start}]=d^2-s\,p_0 D^2,\qquad
 \Pr(p_1\ne p_2\mid\text{start})=\frac{1-d^2+s\,p_0D^2}{2}.
```

The two nontrivial terms come from the scalar part and the two cross products in $(a\cdot\sigma)(b\cdot\sigma)=(a\cdot b)I+i(a\times b)\cdot\sigma$. The axis makes a squared projection $1/3$ on Z and the rotation angle has magnitude $2t$. Thus

$$
 d=\frac{1+2\cos 2t}{3},\qquad
 D^2=\frac4{27}(2\sin 2t-\sin 4t)^2 .
$$

At $t=\pi/3$, the three questions on an individual spin have mutually orthogonal axes. Hence $d=0$ and $D^2=1$. The contrast is also the squared volume of a parallelepiped of three unit vectors. This proves that certainty for this comparison requires an orthogonal triad. It fixes the angle and the squared projection in the equal-wait rotating-axis family up to periodic copies and orientation. The single-spin pair means determine the Gram matrix, so they predict the *magnitude* of the parity signal before its sign is read.

## 4. What Lean checks

[Perfect.lean](Perfect.lean) verifies the finite branch arithmetic for every initial and final bit pair, both sign choices and each midpoint parity. In the Z basis the positive one-spin propagator has diagonal entries $(1-i)/2,(1+i)/2$ and both off-diagonals $-i/\sqrt2$. Rephase the second basis vector by $e^{-i\pi/4}$ to obtain the scaled integer matrix used in the proof,

```math
 2U=\begin{pmatrix}1-i&-1-i\\1-i&1+i\end{pmatrix}.
```

Use the conjugate gauge for the opposite spin. These changes preserve all the Z projectors. Four factors of two give denominator 16 in each two-wait two-spin amplitude and 256 in its squared magnitude. The Lean result 64 or 0 therefore means probability $1/4$ or zero. Resolving a particular middle string gives 16, hence $1/16$ for each specified middle and final string. The mapping from the differential equation to the propagator and the physical measurement assumptions are written arguments. [Axiom transcript](Perfect-log.txt).

## 5. Reproduction and controls

The [two QASM circuits](plus.qasm) and [opposite orientation](minus.qasm) start in 00. Qubits 0 and 1 carry the system. Two controlled flips write the parity into qubit 2, initially zero. It is never reused. Qubit 3 is reserved for the separate-bit control. The exports omit final readout. Read in Z and compare the recorded bit on 2 to the exclusive OR of 0 and 1. Storing the parity in a fresh ancilla and reading it at the end produces the same joint probabilities as reading it in the middle.

Local Aer ran 120 ideal circuits after optimization level 2. Every complete joint probability agreed with a separate branch calculation within $10^{-11}$. Both exported files were loaded back. Four starts, four wait lengths, absent and separate midpoint controls and all four deterministic products of midpoint Z errors at the design time were included. A Z error on exactly one spin at that time reverses the answer. Two cancel. A random unobserved Z error on one spin with probability one half erases the contrast. The simulation implements the specified models with rotations. It provides no independent evidence that a physical system realizes either law.

**Limits.** A parity reader is a stronger intervention than two independent detectors. Its implementation has physical costs and can mediate correlations. Certainty holds for the named ideal alternatives with the stated preparation and timing. A different generator or a faulty reader may imitate the outcome. No result here establishes the absolute direction of time.
