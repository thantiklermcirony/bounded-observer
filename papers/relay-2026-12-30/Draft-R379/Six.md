# The sixth call

**Daniel John Murray · Bounded Observer · R379 local result · 29 December 2026**

[Five-call obstruction](Parity.md) · [History matrices and simulation](parity.py) · [Report](parity.txt) · [Reset calculation](Reset.lean) · [Cycle calculation](Cycle.lean)

Imagine a device that promises a new start every time. You are allowed just one yes-or-no report and you cannot open the box. You know its capacity and its first four uses have been specified exactly. Can you choose a test that works for every possible mechanism inside it?

**Six uses are necessary and sufficient for a common binary test with strictly positive separation in the two models below.** This is an exact threshold for detectability. The effect is small. One binary answer cannot establish the underlying physics with high confidence.

## 1. Scope and answer

Take a qubit port and an initially independent maximally mixed reservoir of dimension $D$. The same joint unitary acts every time. No other persistent device, refreshed hidden input or feedback path is present. Require four calls to implement independent uses of the target for every fixed-order tester, including one with coherent memory. The target is either dephasing in a known basis or full replacement by $I/2$. Use the respective minimal dimensions from [R378](../Draft-R378/Room.md).

Let $r$ be the target's normalized Choi rank. The state is flat on that support. Here $D^2=r^4$. The test receives six calls, performs a controlled cyclic permutation and reports a single sign. Its expectation is

| Target | $r$ | $D$ | Independent service | Every finite device in this class | Difference in probability of a positive sign |
|---|---:|---:|---:|---:|---:|
| Dephasing | 2 | 4 | $1/32$ | $1/16$ | $1/64$ |
| Replacement | 4 | 16 | $1/1024$ | $1/256$ | $3/2048$ |

One test works in both rows. Its implementation is independent of the hidden unitary. A randomized product measurement using one running sign can attain the **same horizon** at smaller separation.

The lower bound uses the two continuous device families of [the five-use proof, Section 4](Parity.md#4-why-a-single-preselected-binary-answer-can-always-be-fooled). For any binary tester fixed in advance, some device in each family assigns the same probability to its answer as the ideal target. This includes randomized binary decisions after averaging out any private random settings. Four or fewer calls agree by premise. A tester designed for a *known* device can already show a discrepancy after five. The requirement that one and the same binary question work for every device is essential.

## 2. Why the signal stops decaying

Let $B_a=U_{ij}/\sqrt{2}$, with $a=(i,j)$ the output-input pair of port indices, and write $B_w=B_{a_n}\cdots B_{a_1}$. Put
$$
  T(X)=\sum_a B_a X B_a^\dagger,\qquad P(X)=I_D\mathrm{Tr}(X)/D .
$$
The first map describes the hidden system under a maximally mixed input and discarded output. The visible Choi state $\rho_n$ obtained by feeding halves of independent Bell pairs and collecting the slots has entries

```math
   (\rho_n)_{wv}=\mathrm{Tr}(B_v^\dagger B_w)/D.
```

The normalized Choi state of $T^n$ has the same nonzero eigenvalues, as the two are obtained from opposite Gram products of the vectorized history matrices, with one transposition. The four-call hypothesis makes all $D^2$ eigenvalues equal. Consequently $T^4=P$. [The reset proof](Parity.md#6-the-device-supplies-its-own-reset-under-a-specified-input) includes the trace factors and the extension to an entangled reference.

As $T$ is unital and trace preserving, $TP=PT=P$. The restriction of $T$ to traceless matrices is nilpotent. Its full superoperator trace therefore equals one. In matrix units,

```math
                 \sum_a|\mathrm{Tr}\, B_a|^2=\mathrm{Tr}_{\rm op}T=1 .
```

Let $S$ move the first slot to the end. For $n\ge5$ split a history as the first letter $a$ followed by the remaining word $v$. Then

```math
\begin{aligned}
 \mathrm{Tr}(S\rho_n)
 &=\frac1D\sum_{a,v}\mathrm{Tr}(B_a^\dagger B_v^\dagger B_a B_v)\\
 &=\frac1D\sum_a\mathrm{Tr}\big[B_a^\dagger (T^*)^{n-1}(B_a)\big]\\
 &=\frac1{D^2}\sum_a|\mathrm{Tr}\,B_a|^2=\frac1{D^2}.
\end{aligned}
```

Choosing the opposite shift conjugates this real answer. Independent uses of a channel with one-slot normalized Choi state $\sigma$ give $\mathrm{Tr}(S\sigma^{\otimes n})=\mathrm{Tr}(\sigma^n)=r^{1-n}$ by contracting around the cycle. Thus the values agree at five slots and differ at six. They continue to diverge at greater lengths. The **same upper-bound argument** works at $N+2$ for any flat rank-$`r>1`$ one-use target, exact independent service through $N$ and $D^2=r^N$, using the appropriate port normalization. The lower bound is proved here for the two specified qubit cases.

## 3. Which observer can measure this?

**Coherent version.** A cyclic permutation need not be Hermitian. Prepare a control qubit in $|+\rangle$, apply the cyclic shift conditioned on it and read $X$ on the control. The expectation is the real part of the trace above. One can keep just one completed slot as a buffer and perform a controlled swap with each new slot, discarding the outgoing slot. The operations act on previously emitted systems and commute with every later interaction on the reservoir and fresh ports, so moving them forward in time does not change the result. The resulting permutation or its inverse gives the same real part. The control, Bell-pair supply and buffer are physical requirements.

**Product version.** For the replacement case each slot consists of two qubits. For dephasing each is on the two-dimensional logical support from Section 2 of Parity.md. Expand $(S+S^\dagger)/2$ in Hermitian tensor Pauli strings on these slots. Write it as $\sum_P b_P P$. The coefficients are real, $`b_P=r^{-6}\mathrm{Re}\,\mathrm{Tr}(P S)`$, and $b_I=r^{-5}$. The ideal state is maximally mixed on the joint support. Only the identity contributes to its expectation.

Choose a nonidentity term with probability $|b_P|/L$ where $L=\sum_{P\ne I}|b_P|$. Accumulate its sign and the measured signs into a single parity. An input Pauli $R$ is implemented by picking a fair sign $s$ and preparing $(I+sR^T)/2$, multiplying the running parity by $s$. For an identity input use $I/2$ with no sign. On the output use the stated measurement or ignore the identity. For logical dephasing operators use the $X,Y$ preparations of Parity.md, and for $Z$ take a random basis bit and include its sign while ignoring that output. Averaging these local procedures gives exactly the desired Pauli expectation. Discard the setting. The resulting binary sign has mean zero under the ideal and $(D^{-2}-r^{-5})/L>0$ for every specified finite mechanism.

This one-bit outcome has a cost. The program needs private randomness, a record of the chosen settings or a way to generate them in order, five transitions between calls and the preparations. The product test loses signal strength. The coherent test uses more equipment and a larger contrast. Neither measures the system in a laboratory here.

## 4. The six-call result with an imperfect beginning

The exact assumptions can be weakened. Keep the fixed joint unitary, tracial reservoir and dimension as specified. Suppose only that the actual four-call normalized Choi state is within trace distance $\epsilon$ of the ideal. This is a condition on one coherent experiment. It is stronger than accuracy on four individual output marginals. There is no assumption that an imperfect dephasing device still acts within the logical support.

Write $c_n=\mathrm{Tr}(S\rho_n)$. Use a fair coin to read the real part of the five-slot cycle or the **negative** real part of the six-slot cycle, returning just the binary sign. An unused sixth call may be ignored. Its mean is $\mathrm{Re}(c_5-c_6)/2$. Independent service gives $(r^{-4}-r^{-5})/2$.

**Claim.** In the stated finite device $|c_5-c_6|\le4\epsilon$. Thus one common binary test still separates the ideal if $\epsilon<1/128$ for dephasing or $\epsilon<3/4096$ for replacement. These are sufficient tolerances in trace distance. They are not sharp claims. As the exact class is contained in this approximate class, the impossibility through five uses still applies.

**Proof.** Use input-then-output order for a normalized Choi state $J(T^k)$ of the hidden channel. By the spectral argument of [the reset proof](Parity.md#6-the-device-supplies-its-own-reset-under-a-specified-input), $J(T^4)$ is within trace distance $\epsilon$ of $I/D^2$. The same holds at step five by applying $\mathrm{id}\otimes T$ and using unitality. Define $L_T=\sum_a\bar B_a\otimes B_a$. This is the matrix of $T$ in column vectorization, so $`\|L_T\|_{\rm op}\le1`$ by the Schwarz inequality for a unital completely positive map followed by trace preservation. The cyclic calculation in Section 2 before the reset substitution gives
$$
  c_n=\frac1D\sum_a \mathrm{Tr}\big[B_a T^{n-1}(B_a^\dagger)\big]
      =\mathrm{Tr}\big[L_T J(T^{n-1})\big].
$$
The last equality follows from $\mathrm{Tr}[(X^T\otimes Y)J(\Phi)]=\mathrm{Tr}[Y\Phi(X)]/D$. The trace norm distance between the two hidden Choi states is at most $4\epsilon$ by the triangle inequality and the factor of two in trace distance. Pairing with the contraction $L_T$ proves the claim. This argument avoids estimating how the individual eigenvalues of the hidden generator move.

The randomized product implementation also works for this difference on the **full** two-qubit slot space, by expanding the Hermitian part of $(S_5\otimes I-S_6)/2$ in Pauli operators. The identity coefficient is known and the same on all states. Removing it and rescaling by the common sum of absolute nonidentity coefficients preserves a strict difference of means.

## 5. Checks and open issues

[Order.lean](Order.lean) covers selected ingredients of the impossibility argument. [Reset.lean](Reset.lean) checks reversal of a square orthogonality identity and the factorization of every reference entry. Its square matrix is the table of orthonormalized history columns restricted to the flat support, with $s=1/D$ in the replacement formula. [Cycle.lean](Cycle.lean) checks the nilpotent trace argument, the superoperator trace and the cyclic contraction given the replacement identity. These proofs still require the physical reductions in the text. The [simulation](parity.txt) checks both cyclic expectations directly on all 34 examples. Twelve further checks compare the full complex traces with the transfer formula, including perturbed unitaries. Seven meet the sufficient separation tolerance. An earlier check used the inverse cyclic shift in the simulation. This conjugated the perturbed complex expectation, although its observed real part was unchanged. The corrected contraction now agrees on the full complex number. No samples were collected from real equipment.

The conclusion changes if the hidden capacity is greater, the input and bath are initially correlated or the interaction changes with an internal clock outside the stated dimension. What are the sharp tolerance and the largest possible separation? How much of the apparatus can be built internally without presupposing fresh Bell pairs, trusted random settings or an external record? Those are the physical limits to resolve next.
