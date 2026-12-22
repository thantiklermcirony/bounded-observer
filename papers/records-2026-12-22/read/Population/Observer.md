[All studies](../../ORDER.md) · [Original source](../../collection/Population/Observer.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What the field remembers and what 63 readings must lose

[Guide](README.md) · [Exact inverse](Spectrum.md) · [Counts and worked example](../../collection/Population/observer.py) · [Results](../../collection/Population/observer.txt)

A complete early density spectrum remembers the power in every initial marker degree under the specified law and preparation. Yet **any 63 continuous real summaries must identify at least 739 completely disjoint starting spectra with the same record somewhere in this model**. The two results concern exactly the same family of inputs.

The number 63 comes from the three sets of 21 [survey measurements](Survey.md). The theorem concerns the expected summaries as functions of the starting powers. It does **not** assert 739 solutions for any specific data vector, that these solutions fit BOSS, or that the data are independent. The common vector could be one that nature never produces.

## 1. Set the observer's task

Keep all inputs in [Spectrum §1](Spectrum.md) except their powers fixed. Normalize the positive total input variance to one, or multiply every member by the same sufficiently small positive constant. The unknown is a probability vector $p$ on the $L=47{,}432$ degrees $2,\ldots,47{,}433$. Its domain is a closed simplex. A coordinate may vanish. The bounded distribution of [Cost §6](Cost.md) also works for the covariance calculation, so a Gaussian tail is unnecessary. In finite dimension the bounded family of linear seeds is compact, allowing a sufficiently small common perturbation parameter in the local development. We use the ensemble spectra of the quadratic contrast coefficient throughout.

At $1+z=1060$ the full output $q$ is a continuous quadratic function of $p$. [The inverse theorem](Spectrum.md) shows that this map is injective. In particular, if the observer had the exact complete set of output powers, every starting power would be determined. The first-order contrast alone is zero for every one of these inputs.

Now allow any fixed continuous record map $F:\Delta^{L-1}\to\mathbb R^d$. Linear band averages, sampled covariance functions, continuous combinations of measured spectra from several epochs, and continuously processed expectations are examples. The survey's expected binned correlation under our test model is one such map when the external parameters are fixed. This assumes access to expectation values. One stochastic realization of the sky is a different statistical experiment and may contain other observables.

## 2. An exact obstruction even at unlimited precision

Use the prime-power case of the [topological Tverberg theorem](https://arxiv.org/abs/1605.05141). For a prime power $r$, if
$$
              (d+1)(r-1)+1\le L ,
$$
choose that many degrees and restrict $F$ to their simplex. The theorem gives $r$ pairwise disjoint faces with a common point in their images. Choose one input on each face mapping to that point. Their supports are pairwise disjoint. Their entire initial spectra differ, and by the early inverse theorem their full early output spectra differ too.

Take $r=739$, a prime, and $d=63$. We need $64\cdot738+1=47{,}233$ coordinates. There are 199 to spare. The proof applies to **any** choice of that many degrees in the allowed band. The existence argument does not compute the 739 inputs. It uses a published mathematical theorem. No claim is made for arbitrary non-prime-power multiplicities.

For two inputs the obstruction can also be seen directly by the Borsuk–Ulam theorem. On the unit sphere in the sum-zero subspace of $d+2$ coordinates, normalize the positive part of a vector by its sum. The antipode gives its normalized negative part with disjoint support. The sphere has dimension $d$. Composing with $F$ gives an antipodal pair with identical readings. It follows that even two disjoint possibilities must remain somewhere for $d\le L-2$.

## 3. How much error is unavoidable?

Let a reconstruction return a probability vector $a$ from the common record. For input $p^{(i)}$ supported on $S_i$ its total variation error is at least $1-a(S_i)$. Disjointness gives $\sum_i a(S_i)\le1$. Therefore the mean error over the $r$ equally likely alternatives is at least $1-1/r$, and some input incurs at least this error. Randomization of the output estimate cannot reduce that lower bound on the mean. For 63 readings it is at least **738/739**, approximately 0.99865. This is a worst-case result over the full simplex. A prior excluding the faces can make this example physically irrelevant.

The conclusion is robust to requiring small nonzero power at every degree. Fix any full-support distribution $u$ and $0\le\epsilon<1$. Apply the same theorem to $p\mapsto F((1-\epsilon)p+\epsilon u)$. At the common reading the mean error is at least $(1-\epsilon)(1-1/r)$ by summing the masses of the same disjoint sets. The spectra share a controlled background in this version.

The minimum length of a continuous exact **final record** of the normalized input is precisely $L-1$ real numbers if access to the whole ideal spectrum and arbitrary continuous processing are allowed. The lower bound is the two-input argument. For the upper bound, the inverse from the compact simplex to its image is continuous because the forward map is continuous and injective and the range is Hausdorff. Keep all but one of the reconstructed powers. This counts the result of the processing, not the raw measurements, computational precision or cost of obtaining it.

## 4. Replace continuous readings by bits

If the task is only to name the active degrees, every nonempty subset is possible and distinguishable by the ideal output. There are $2^L-1$ such supports. A noiseless fixed-length record that always names the support needs at least $L$ bits, and a bit mask attains that count given exact input access. Detecting arbitrarily tiny powers in noise is another problem. A discontinuous encoding into a single unbounded-precision real evades the continuous theorem but gives no finite-bit implementation.

These are three different limits. The physical evolution can preserve the information. A continuous summary can discard it exactly. A finite memory imposes an additional limit even when a measurement is mathematically invertible. Those distinctions are testable here because the forward dynamics and the observer's task are both specified.

**A small worked example.** On degrees $(2,4,6)$ put powers $(1,10,5)/16$. On $(3,5,7)$ put $(5,10,1)/16$. Each is normalized. Their first two moments in $n(n+2)$ are identical at $61/2$ and 1084, while the third moments are 43232 and $86959/2$. Even the largest active degree of the induced early density differs, 12 versus 14. This illustrates the loss for two particular continuous summaries. It is not the nonconstructive 63-reading example.
