# One short public program for remembering and reading

**Bounded Observer R570 · Conditional written proof for independent review**  
[Reset](../Draft-R569/Blank.md) · [Decoding](../Draft-R569/Stream.md) · [Checks](table.py) · [Output](table.txt)

One old state and one new reply can coexist. Almost all the clean space goes to those two records. Even the route list for both operations can be replaced by a single polynomial. The order in which the old state and the public program are chosen matters.

## 1. Assumptions and accounts

Condition on any fixed set of compiled routes satisfying [R569, Blank §2](../Draft-R569/Blank.md). Each of the nine one-sided letters and its inverse costs $O(D)$ door calls. Assume coherent selection, controlled waits, paired conjugate routes, reversible logic and an ordered gate schedule as there. The gap bound is a fixed input. No realized matrix entries are needed.

Let $d=q^2$ and $L=\lceil\log_2 q\rceil$. For sufficiently large $q$ choose

$$
 b=\lceil\log_2(d L^2)\rceil,\quad N=2^b,\qquad
 m=\lfloor\log_2(d/L^6)\rfloor,\quad M=2^m .
$$

Use 64 equally likely letters, one copy of each directed nontrivial route and 46 waits. The new averaging channel is $\mathcal C=(28/64)\mathrm{id}+(36/64)\mathcal E$ for the channel of Blank. Its contraction on traceless operators in Frobenius norm is at most $\gamma=(28+36\rho)/64<1$. Choose $k=\lceil6\ln q/(-\ln\gamma)\rceil$, so $\gamma^k\le q^{-6}$. Set $s=\lceil\log_2(1+63k)\rceil$.

| Account | Sufficient resource |
|---|---|
| Previous pair, transferred coherently | $b$ clean output qubits |
| One new classical message, recovered while the previous pair is retained | $m$ clean output qubits |
| Reusable sign workspace | $s$ clean qubits |
| Selector, flags and borrowed bit | At most 16 further qubits in the gate convention of §5 |
| Public random program | $2h$ bits for an input fixed before sampling, or $2Lh$ bits for a guarantee simultaneous over all old inputs |
| Reset, write and read | $O(qD\log q)$, $O(D\log q)$ and $O(\sqrt M D\log q)$ door calls respectively |

Here $h$ is the least power of two at least $\max(b,6k)$, hence $h=O(L)$. The coherent clean peak, including both outputs, is at most

$$
 b+m+s+16\le4\log_2 q-3\log_2 L+O(1).
$$

The inequality is asymptotic and the gap affects its constant. With a hard budget of $\lfloor4\log_2 q\rfloor$ clean bits, reduce $m$ to $\min(m,\lfloor4\log_2 q\rfloor-b-s-16)$ whenever needed and still positive. This changes no asymptotic statement. The public program, classical sender's data, clock and the original pair are separate resources. A fully autonomous implementation must account for those too. This is the random-route protocol of [Stream §§3–4](../Draft-R569/Stream.md), with no assertion about its chronological four-pulse code.

## 2. Constructing the words

Use the field with $2^h$ elements in a fixed binary basis. An explicit tower starts with the two-element field and $c=1$. Adjoin a root $z$ of $z^2+z=c$, replace $c$ by $cz$ and repeat to dimension $h$. At each step $c$ has absolute trace one, whereas $x^2+x$ has trace zero. Thus the quadratic is irreducible. The two roots differ by one, so the relative trace of $cz$ is $c$ and the induction continues. Use the inherited basis for the two coefficients of $1,z$.

Choose one polynomial $f$ with $t$ independent uniform field coefficients, in degrees zero through $t-1$. Take $t=2$ or $2L$. Embed a label by padding with zeros, evaluate $f$, retain its first $6k$ bits and read consecutive groups of six as letters. Use the same rule for both label widths. Any $r\le t$ distinct addresses give independent uniform words because the first $r$ coefficient columns form an invertible Vandermonde matrix. This statement is within each list. We use no independence between the lists.

For the reset words write $P=|\Omega\rangle\langle\Omega|$ for the matched pair,

$$
 P_x=(W_x^\dagger\otimes I)P(W_x\otimes I),\quad
 H_N=N^{-1}\sum_x P_x,\qquad H=\mathbb E P_x .
$$

Reversibility and contraction give $H=(\mathcal C^k\otimes\mathrm{id})(P)$ and $`\|H-I/d\|_{\rm op}\le q^{-6}`$ by the Frobenius estimate in Blank. All probabilities below are conditional on the good routes.

## 3. What two coefficients buy

Since $P_x^2=P_x$, pairwise independence alone gives the operator identity

$$
 \mathbb E (dH_N-I)^2
 =\frac{d^2}{N}(H-H^2)+(dH-I)^2
 \ \preceq\ (2d/N+q^{-8})I .
$$

The good block $B$ in [Blank §4](../Draft-R569/Blank.md) has $B^\dagger B=H_N$. In its polar decomposition extend the partial isometry to an isometry $J_f$ on the whole input. This is possible since $N\ge d$. The extension is only a comparison target. With ideal signs and $j$ nearest $\pi q/4-1/2$, the squared vector error relative to $\Omega\otimes J_f$ on a singular direction with $`\lambda=d\,\mathrm{eig}(H_N)`$ is

$$
 2-2\sin((2j+1)\arcsin(\sqrt\lambda/q))
 \ \le\ C[(\lambda-1)^2+q^{-2}].
$$

On $|\lambda-1|\le1/2$ the angle differs from $\pi/2$ by $O(|\lambda-1|+q^{-1})$. Elsewhere the left side is bounded by four. This also handles zero singular values, whose prepared vectors are entirely outside the good subspace. The error Gram operator is diagonal in these directions by orthogonality of the amplification planes. The same quadratic-form bound holds with any passive reference.

Consequently, for **every old input independent of the sampled coefficients**, even with a purification, the expected squared error is $O(L^{-2})$. Its probability of vector error above $L^{-1/2}$ is $O(L^{-1})$. Equivalently the channel that retains the public seed as a classical flag is within $O(L^{-1})$ in diamond norm of the flagged ideal isometries, by convexity, purification and Cauchy–Schwarz. This comparison permits the encoding $J_f$ to depend on the flag. A hostile choice of input after inspecting $f$ falls outside this argument.

**Why the distinction is real.** Consider a separate example with $d$ orthogonal matched translates from the $q^2$ shift-and-phase unitaries. Their traces against one another vanish by a nonzero shift or a sum of roots of unity. Omit one uniformly random translate. Repeat each of the other $d-1$ translates $d-1$ times, then shuffle all $(d-1)^2$ positions uniformly. Every two distinct positions are independent and uniform. Indeed conditional on the first, the probability of a repeat is $(d-2)/((d-1)^2-1)=1/d$, with the other outcomes symmetric. Yet every list has a missing direction, on which amplification can never succeed. Its expected squared frame defect is $I/(d-1)$. This shows why the pairwise moment argument alone cannot give the simultaneous guarantee. It is a counterexample for general pairwise lists, without asserting failure of our affine list on the specified routes.

For the new message use the $M$ addresses and a uniform sender independent of the seed. Its Gram matrix $G_{xy}=\mathrm{tr}(W_x^\dagger W_y)/q$ satisfies

```math
 \mathbb E\,M^{-1}\|G-I\|_F^2 \le (M-1)(d^{-1}+q^{-6})=O(L^{-6}).
```

Average each off-diagonal squared inner product over one word given the other. The same channel bounds that mean. The singular-value estimate in [Stream §4](../Draft-R569/Stream.md) bounds the expected mean squared vector error for both decoding and restoring the matched pair by $O(L^{-6}+1/M)$. Here the decoder uses the inverse controlled word, with the iteration count nearest $\pi\sqrt M/4-1/2$. The estimate uses the ideal matched input. In the joint protocol the reset error is added just once by unitarity. Thus the two lists may be correlated arbitrarily. With storage for the additional outputs this allows $o(L^3)$ consecutive uniform messages in mean vector norm by telescoping. A retained message occupies real space. Reusing its qubits requires moving or erasing the record.

## 4. A seed good simultaneously for every old input

Choose $t=2L$. We show that with probability $1-O(q^{-5})$ the reset has operator error $O(L^{-1/2})$ on all inputs, including those chosen after the seed is published. The message bound remains a uniform-message average.

First draw completely independent words and let $S=\sum_x(P_x-H)$, $a=N/d$. The centered terms have norm at most one and the norm of the variance sum is at most $2a$. Applying [Tropp, Theorem 6.1(ii)](https://arxiv.org/pdf/1004.4389#page=23) to both signs gives

```math
 \Pr(\|S\|\ge u)\le 2d\exp[-u^2/(4a+2u/3)]
 \le 2d\left(e^{-u^2/(8a)}+e^{-3u/4}\right).
```

Integrate $2Lu^{2L-1}$ against this last bound, using $`\mathrm{tr}(S^{2L})\le d\|S\|^{2L}`$. Then

```math
 \mathbb E\,\mathrm{tr}(S^{2L})
 \le 2d^2[(8a)^L L!+(4/3)^{2L}(2L)!].
```

The very same trace moment holds for the polynomial list. Each term in the ordered expansion touches at most $2L$ distinct addresses, regardless of repeats or noncommuting factors. Since $`\mathrm{tr}(S^{2L})\ge\|S\|^{2L}`$, Markov at $u=64a/\sqrt L$ bounds the failure probability by

$$
 2d^2\left[(8/64^2)^L
       +\left(\frac{8}{3\cdot64\sqrt L}\right)^{2L}\right]=O(q^{-5}),
$$

using $a\ge L^2$ and $d^2\le 2^{4L}$. Hence $`\|dH_N-I\|\le64/\sqrt L+q^{-4}`$ except on this event. Apply §3 spectrally. All rates here are large-size rates. For a fixed distribution of good doors averaging gives fixed seeds with high joint success over doors and messages. This proof supplies a sampling procedure and no efficient deterministic test for a seed good on all tuples.

## 5. How to apply an address with little clean space

Count elementary reversible gates, Hadamards, phase signs and single-control door calls as available. Each word letter is computed into six clean bits, used in a fixed list of conditional routes, then uncomputed. A constant number of clean flags implements the routes with one-bit controls. Word preparation uses Hadamards on the label and reversal uses the same program backwards. The comparison is exact in this gate model.

* For $t=2$ each output bit is an affine binary function. At most one constant toggle and one controlled toggle per input bit are needed.
* For $t=2L$ express $x^j$ as the product of $x^{2^i}$ for the occupied bits of $j$. Squaring is linear over the binary field. For $x=\sum_r x_r e_r$ expand each factor as $\sum_r x_r e_r^{2^i}$. Each output bit therefore uses at most $t h^{\lceil\log_2 t\rceil}$ controlled toggles, each controlled on at most $\lceil\log_2 t\rceil$ bits. Repeated coordinates within a term collapse because $x_r^2=x_r$. Contributions are XORed. A classical compiler can enumerate the terms and compute the field coefficients one at a time in space polynomial in $L$. This needs $2^{O((\log L)^2)}=q^{o(1)}$ elementary logic gates per letter even counting the controls.

For completeness, a toggle with $n$ controls uses just one extra borrowed bit, returned exactly, and $O(n^2)$ elementary gates. For $n\ge3$ split into groups of sizes $\lceil(n+1)/2\rceil$ and the remainder. Toggle the borrowed bit by the first group's AND, then the target by the AND of the second group and that bit. Repeat both operations. The contribution of the old borrowed value cancels. Recurse using the target as temporary borrow for the first operation and a first-group bit for the second. Stop at two controls. Each of four subcalls reduces $n-1$ to at most $\lceil(n-1)/2\rceil$. This works coherently because it is an identity of permutations. A multi-bit equality flag and its reversal also implement the clean-label reflection with one flag and a borrowed bit.

For the paired sign use [Blank §4](../Draft-R569/Blank.md) with $k$ steps and 63 failure states per step. At step $i$ use a permutation of the $s$ scratch bits sending zero and its 63 designated failure addresses to the first 64 addresses, keeping zero fixed. It suffices to exchange at most 63 pairs. Exchange two addresses by following a path of single-bit changes and undoing all edges except the last, using controlled toggles. On those first 64 addresses apply six Hadamards, the selected paired letter and six Hadamards, conditioned on the higher bits being zero. A controlled pair of Hadamards uses $S_c H_1 S_c H_1$ with $S_c$ the controlled swap of the two bits. Group the six into three pairs. Undo the permutation. All earlier failures are untouched. The clean block after all steps is the matrix of $\mathcal C^k$. Flip zero's sign and undo the steps. Each sign differs on clean scratch from the ideal sign by at most $2q^{-6}$ in vector norm. Telescoping against the ideal trajectory charges $O(q^{-5})$ including leakage for reset and one read.

These operations use, beyond $b+m+s$, six route bits, a bit for borrowing, a higher-address flag, a route-equality flag and room for single-bit route control and a phase flag within the stated 16. Inactive space is left alone. The paired routes are implemented by two controlled sequences. The label operations and sign permutations use at most $`O(qk\,q^{o(1)})`$ ordinary logic gates over reset and one reply, in addition to the controlled route sequences.

**Timing and program storage.** Treating the seed as a fixed read-only program is essential to the clean-space account. For $t=2$ the affine coefficients may be expanded into $O(L^2)$ fixed binary gate choices, or generated on demand by classical field arithmetic. For larger $t$ the above expansion can likewise be streamed. Neither procedure requires a public list of $q^2$ words. The unfiltered compiled pulses in [Orbit §3](../Draft-R569/Orbit.md) use a fixed number of short loops, signed counts and $q^2$ identical cycles as in [Pulse §5](../Draft-R567/Pulse.md). Those integer counts require $O(\log q)$ static bits. A serial schedule with controller instructions expanded has $`T=O(qDk+qk\,q^{o(1)})`$ steps for reset and a reply. An external timing index for that schedule takes $\lceil\log_2(T+1)\rceil$ bits, about $48.5\log_2 q+O(\log\log q)$ for the padded baseline $D=q^{47.5}$. A cyclic advance and a classical rule for generating each instruction are additional hardware. If the compiler runs in real time, its memory and evaluation time must also be paid. Including a clean reversible timing index inside the apparatus increases the clean requirement above the displayed peak. No autonomous clock or source of clean controls follows from the route gap.

[The finite checks](table.py) test the tower arithmetic, polynomial independence, two moment identities, borrowed-bit toggles and example resource counts. They do not sample the equilibrium law or establish physical implementation.
