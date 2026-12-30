# Can the observer verify the hidden memory assumption?

**Daniel John Murray · Bounded Observer R436 · Written boundary result**

[Guide](README.md) · [Main result](One.md) · [Exact enumeration](prefix.py) · [Output](prefix.txt)

The sharp bound uses a quantitative retention parameter. Can observations of the device establish it? There are three different questions.

## 1. All hidden distinctions

No experiment on the accessible registers can by itself certify a strict contraction on **every** hidden direction in an unrestricted realization. Extend any model by an idle, initially maximally mixed, inaccessible two-level register. Tensor each joint visit and hidden channel with identity on this register. Every accessible outcome law, including under adaptive processing, is unchanged. The new hidden channel preserves a traceless sign on the extra register exactly. Thus its full retention norm is one. This objection concerns a redundant realization. It does not rule out a more informative guarantee restricted to variables that affect future tests.

## 2. Even distinctions that matter can arrive late

Fix any positive integer $m$ and an integer $d>m$. Use a hidden register uniform on $d$ classical labels. The same marked label applies a spin flip relative to the candidate during every visit. Every other label applies the candidate exactly. Between visits the label is advanced by a permutation. Compare two arrangements.

* In A all $d$ labels form one cycle.
* In B the marked label belongs to a cycle of length $m$. All $d-m$ remaining labels are unmarked fixed points.

Both begin at normalized identity and both transitions preserve it. For $n\le m$, each binary string of length $n$ with a single marked visit has probability $1/d$ in either arrangement. The all-quiet string has probability $1-n/d$. There are no other strings. Conditioned on a string, the accessible operations are identical. Thus **every strategy with at most $m$ visits** has exactly the same outcome law on the two systems, including tests that keep quantum memory. This is an equality of probability laws, even with unlimited repetitions of the same short schedules on fresh independent launches.

At $m+1$ the standard Bell detector separates them. A has quiet probability $1-(m+1)/d$ and B has $1-m/d$. At $d$ the first has zero and the second still has $1-m/d$, which persists forever. Choosing $d=2m$ gives a difference of one half at twice the observed length. The one-visit error in the metric of [One](One.md) for this family is $2/\sqrt d$. It shrinks with increasing $d$. The example does not assert a constant error threshold for arbitrary $m$.

Replace each transition by the same mixture of its permutation with uniform replacement, retaining the permutation with probability $\lambda$. Up to $m$ visits the two laws still agree, by conditioning on replacement times. At $m+1$ the quiet probabilities differ by exactly $\lambda^m/d$. Only the path with no replacement can see the difference. For $0<\lambda<1$ even a strict common contraction bound does not make an arbitrary short prefix sufficient for exact extrapolation.

## 3. What a dimension promise buys

Fix the same Bell test and **the same** intervening channel at every step. Suppose one knows an upper bound $h$ on hidden dimension, counting any additional memory needed for the protocol to be time homogeneous. Define $\mathcal T=\Phi\mathcal B$ on Hermitian matrices. The quiet probabilities, including $s_0=1$, satisfy
$$
 s_n=\tau(\mathcal T^n I).
$$
Trace preservation allows the extra final application of $\Phi$. For two candidate realizations, their difference sequence is a linear functional applied to the powers of the direct sum of their two maps, evaluated on the pair of identities. Its real dimension is at most $2h^2$. If the probabilities agree for $n=0,\ldots,2h^2-1$, the functional vanishes on the full span of that orbit. Indeed the first linear dependence makes the preceding span invariant, and such a dependence occurs by that dimension. Consequently all future quiet probabilities agree.

This identifies the future of **one repeated question**, without identifying the generator, the full hidden dimension, or the worst hidden contraction. It needs exact probabilities. Nothing here bounds the conditioning of extrapolation from empirical frequencies.

That distinction is also useful in software. A finite sequence of equal outputs is strong evidence about those inputs. To extend it to every future input takes a bound on memory or a separate argument showing that the omitted state cannot matter.
