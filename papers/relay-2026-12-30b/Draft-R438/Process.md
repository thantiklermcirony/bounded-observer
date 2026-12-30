# What if the next observer can ask a different question?

**Daniel John Murray · Bounded Observer R438 · Written theorem for review**

[Guide](README.md) · [One warning](Main.md) · [Implementation](process.py) · [Checks](process.txt) · [Same waiting probabilities](flag.txt)

An instrument can reproduce a complete table of waiting probabilities yet leave a different state behind after a quiet result. What does it cost to reproduce the state as well, including the correlations a future observer could check?

## State the access first

The device has a quiet subspace $A\otimes M$ with an accessible port $A$ of dimension $h$ and internal memory $M$ initially pure. The orthogonal red space has no port requirement. Every tick applies the same unitary to the device and checks only the binary flag by a projective measurement. There are no other discarded internal systems, hidden measurements, replacements of internal memory or outside randomness. After the first red there are no port interventions and the device must stay red through tick $N$. External test equipment is excluded from the device dimension.

Fix a completely positive trace-nonincreasing quiet operation

```math
 T(X)=\sum_{i=0}^{q-1}K_i X K_i^\dagger,\qquad
 D=I-\sum_i K_i^\dagger K_i,\qquad r=\mathrm{rank}\,D ,
```

with $q\ge1$ linearly independent Kraus matrices of size $h$. The required operation at each quiet step is the same memoryless instrument. The user may keep a reference, store every output and replace or process the port arbitrarily after any quiet outcome. All unnormalized joint output states must match under these tests. On red, only the flag and correlations with previously retained external registers are required.

**Theorem.** The minimum total device dimension through $N\ge1$ ticks is
$$
 \boxed{h q^N + r\sum_{j=0}^{N-1}q^j}.
$$
For $q=1$ this gives precisely the [single-contraction cost](Main.md). For $q>1$ the new requirement changes linear growth to exponential growth in Hilbert-space dimension. In qubit count the latter grows linearly, with leading coefficient $\log_2 q$ for fixed instrument.

## Lower bound

Use one allowed tester. Each time, supply half of a fresh maximally entangled pair on $A$ and an external reference. Keep the other half and every quiet output by coherent swaps. Resolve only the binary flags. Conditional on a specified history the combined state is an unnormalized pure vector. This purity is why the absence of discarded systems matters.

Let $Z$ be the quiet output and reference state from one pair. It has rank $q$ because its range is spanned by the independent vectors obtained by applying each $K_i$ to half of the pair. After $N$ quiet results the accessible state, including the final port, is $Z^{\otimes N}$. Its rank forces $\dim M\ge q^N$ by the Schmidt decomposition. This is the standard support argument used in [minimal quantum network implementations](https://arxiv.org/pdf/1006.1780#page=2).

If the first red comes after $j$ quiet results, the retained external state is $Z^{\otimes j}\otimes D^{\mathsf T}/h$. Indeed the last reference is obtained by contracting the tested pair with the red effect. Thus the corresponding red support $V_j$ of the device has dimension $rq^j$. It lies in the range of $RUQ$, where $R,Q$ project onto the red and quiet spaces. Exact retention keeps every vector of this support red for $N-j-1$ further ticks. To see this, sum the nonnegative escaping probabilities of a spectral decomposition of the conditional state.

The final red spaces $U^{N-j-1}V_j$ are mutually orthogonal. Remove common powers and take $v=RUx$ with $x$ quiet from the younger branch. For an older red vector $w$ with $w,\ldots,U^a w$ red and $a>0$,
$$
 \langle v,U^a w\rangle=\langle Ux,U^a w\rangle
 =\langle x,U^{a-1}w\rangle=0.
$$
Their dimensions therefore add inside the red space. The tester need not store an extra inside-device timestamp. Time translation and persistence impose this cost even if no clock label is requested.

## One stationary unitary attains the bound

Use $q^N$ quiet memory labels starting at zero. Choose $B$ into $r$ dimensions with $B^\dagger B=D$. Allocate red slots of dimension $r$ indexed by age $a=0,\ldots,N-1$ and label $`0\le k<q^{N-1-a}`$. On quiet inputs $x$ with label $`0\le k<q^{N-1}`$ prescribe

```math
 x\otimes|k\rangle\ \longmapsto\
 \sum_{i=0}^{q-1}K_i x\otimes|qk+i\rangle
 \quad\oplus\quad (Bx)_{\text{red slot }(0,k)} .
```

Advance each red slot to $(a+1,k)$ when that target exists. These prescriptions are jointly isometric. Different parents have disjoint sets of children. The shifts land in red ages at least one, orthogonal to every new entry. Complete any unused domain and range by matching orthonormal bases. The result is a single unitary.

After $j$ quiet outcomes the memory label is below $q^j$ and records the sequence of Kraus indices as digits. At fixed depth distinct histories have distinct labels even with leading zeros. The observer acts only on the port and its own registers. Tracing the private labels thus reproduces the operation and all external correlations. A red result after $j$ quiet steps has a label below $q^j$, which can advance through the required age $N-1-j$. Unspecified columns are never used in the promised horizon. If $r=0$ omit all red slots. If the quiet map is zero, the separate answer is $h(N+1)$ by [Main](Main.md). A fixed finite device can meet arbitrarily long horizons only in the unitary case $q=1,r=0$.

## Why this matters for the previous example

In [R437 Peak](../Draft-R437/Peak.md) set $Q_v=vv^\dagger$, $P_v=I-Q_v$. Averaging the quiet map over a uniform duration gives Kraus operators

```math
 K_i=P_v|i\rangle\langle i|P_v+Q_v/h,\qquad 0\le i<h .
```

These are the Fourier coefficients of the quiet contraction. Their ordinary trace Gram has entries $(\delta_{ij}-1/h)^2+1/h^2$, with eigenvalues $1$ on the uniform vector and $1-2/h$ on the complement. Thus $q=h$ for $h>2$ and $r=h$ because the first red effect is $P_v/h+(1-1/h)Q_v$.

For **waiting probabilities alone** use $`M_0=\sqrt{1-1/h}\,P_v+\sqrt{1/h}\,Q_v`$. The adjoint quiet map sends $P_v,Q_v$ to $(1-1/h)P_v,Q_v/h$ respectively, so $(M_0^j)^\dagger M_0^j$ gives the same quiet effects for every input at every $j$. This uses only $h(N+1)$ dimensions with exact red retention. It is optimal for this restricted contract when the full first effect on the specified $h$-dimensional launch must match, by [Main](Main.md).

The replacement fails a state test. From the alternating input at $h=100$, the normalized first quiet output has purity $1/99$ under the averaged operation and one under the replacement. For $N=100$ the survival-only device uses 10,100 dimensions. The full intervention contract requires **more than $10^{202}$ dimensions**. This larger question gives an external tester access to the very register that was hidden in R437. It cannot be used to charge the original observer for powers that observer never had. Both implementations compile a specified operation. Constructing the device for an unknown law remains a different question.
