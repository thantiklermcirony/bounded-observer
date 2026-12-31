# Do the parts discovered by comparisons also move independently?

**Daniel John Murray · Bounded Observer R544 · A connected error bound**

[Preparation test](Frame.md) · [One wait and a spectator](Spectator.md) · [Computation](join.py) · [Transcript](join.txt)

A danger in joining two arguments is that each could use a different meaning of “the same part”. Here we follow one choice of parts from a fallible comparison of preparations into an estimate of the strength of the interactions between them.

## One device, two measured frequencies

Assume a stable finite quantum device of dimension **at most 27**. The cap is an input, for instance from the identity weight in the One Law representation. It is a bound on everything that can carry information between steps, not just the size of an output display. The probe operations and the evolution must act on the same space. Plan two independent tests.

1. Run the six-action [preparation comparison](Frame.md) with failure probability $p$. Assume $0\le p\le1/2$ and $\delta=16p(1-p)<1/27$. Thus the dimension equals 27. Write $\beta=\sqrt{2-2\sqrt{1-\delta}}$ and $e=2\sqrt p+2\beta$. Fix **one** unitary identification supplied by that proof. Denote the six physical probes by $G_i$ and their ideal counterparts under that identification by $R_i$. Their root mean square error in normalized Hilbert–Schmidt norm is at most $e$.
2. Choose one of the 24 ordered pairs $(i,j)$ of probes on different proposed digits uniformly. Independently choose a fresh preparation uniformly from the same 27 names, with the same source statistics. Put $`G_i(t)=U(t)^*G_iU(t)`$ and compare $G_i(t)G_j$ against $G_jG_i(t)$ on two coherent paths. Let $f$ be the mean probability of the negative outcome. This design requires inverse evolution or a validated implementation of the conjugated gate. The forward-only alternatives in [Spectator](Spectator.md) use different resources.

Set
$$
 b=\beta+2e,\quad a_-=\max(0,\sqrt f-b),\qquad a_+=\min(1,\sqrt f+b).
$$
Take $U(t)=\exp(-itH)$ in units with $\hbar=1$ and assume an independently justified upper bound $\Lambda$ on the spectral diameter of $H$. Choose $0<\Lambda |t|<\pi$. Let $\Gamma$ be the residual after projecting $H$ onto the sum of the three one-part operator spaces in the **same identification**. With $\mathrm{sinc}(x)=\sin(x)/x$,

```math
 \boxed{\quad
 \frac{2a_-}{3|t|}\le\|\Gamma\|_2
 \le\frac{4a_+}{\sqrt3\,|t|\mathrm{sinc}(\Lambda|t|)} .
 \quad}
```

The upper bound can always be capped at $\Lambda/2$ since an overall energy shift is free. The lower bound can rule out independence. When $p=f=0$ independence follows exactly in this class. With noisy data the result is an interval for the interaction in the identification supplied by the table. It does not bound the least interaction over all possible changes of variables.

## Derivation

Write $`f_*`$ for the second test with $R_i,R_j$ in place of the physical probes, evolving under the same $U$, with tracial input. First replace only the prepared input by the tracial one. Half a difference of unitaries has operator norm at most one, so the last part of the [preparation proof](Frame.md) gives a change of at most $\beta$ in the square root of the failure. Next replace the two actual probes by their ideal versions. For each pair the change of the half commutator in normalized norm is at most $`\|G_i-R_i\|_2+\|G_j-R_j\|_2`$ by adding and subtracting the mixed products. Evolution preserves these norms and each probe occurs equally often in each position. Taking the root mean square gives $`|\sqrt f-\sqrt{f_*}|\le b`$.

Let $L$ be the sum, over the six evolved ideal probes, of the squared residuals after projection onto their respective original one-digit algebras. For a fixed evolved probe expand it in the orthonormal basis of products of the three clock and shift systems. Terms supported only on its own digit commute with all four probes on the other two. Each other term fails to commute with at least one and at most four of them. Its contribution per noncommuting generator is three times its squared coefficient. Distinct products remain orthogonal after multiplication by the same generator. Consequently

```math
 3L\le 96 f_*=\sum_{i,j\ {\rm on\ different\ digits}}\|[R_i(t),R_j]\|_2^2\le12L.
```

There is no unused spectator here. Otherwise a coupling to that spectator alone could escape these comparisons.

By the [one-wait estimate](Spectator.md), $`L\le18t^2\|\Gamma\|_2^2`$. The lower estimate there uses the sum of interaction weights over the digits they touch. With no spectator, every residual term touches at least two digits, hence $`L\ge6t^2\mathrm{sinc}^2(\Lambda|t|)\|\Gamma\|_2^2`$. Combining with $`8 f_*\le L\le32 f_*`$ gives the result.

## How strong is the inference?

At $t=\pi/(2\Lambda)$ the upper bound in units of $\Lambda$ is $4a_+/\sqrt3$. The [script](join.py) prints three illustrative budgets, including a case where the trivial upper bound wins. The constants lose information through worst-case triangle inequalities. The number of trials to witness dimension alone greatly understates the cost of a precise interaction bound.

For two fixed sample sizes, one elementary zero-failure plan spends significance 0.025 on each frequency. For $n$ independent trials with zero failures use $1-0.025^{1/n}$ as the upper limit on the corresponding rate. Add any justified absolute calibration errors, and recompute all prerequisites. The two limits then hold together at confidence at least 95 percent. Sample sizes and all readout rules must be fixed in advance. A single missed event cannot be silently dropped. These examples concern idealized devices, not observations.

## Two ways this can fail

* A hidden spectator can couple to digit one while digits two and three remain free. Every measured cross-digit commutator can vanish for every wait. The cap or an independent check of the unobserved space is essential. [Spectator](Spectator.md) tests leakage into the rest of the device using a different set of measurements.
* A genuinely interacting generator can produce a product unitary after a sufficiently long wait. The [script](join.py) builds an example at the cutoff. The time scale assumption cannot be inferred from the two error rates.

The link to the [R543 storage argument](README.md) is now precise. In the exact case the parts and their independence can be certified on one device. The capacity, hiding and full local resolution required for the storage result remain further tests. In particular matching energy gaps have not been inferred from a noisy version of perfect hiding.
