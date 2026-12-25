[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R129/Edge/Lean.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# What the formal proof identifies

**Extension.** [A local gap](Gap.md) uses five additional results through Edge.gap_identify to move unobserved higher poles below a transformed edge. The extra anchor reading supplies the change of coordinates.

[Lean source](../../../../papers/signal-2026-12-25/Inside-R129/Edge/Edge.lean) · [Dependency reports](../../../../papers/signal-2026-12-25/Inside-R129/Edge/Edge-log.txt)

**Edge.strengths** proves uniqueness of both the gain and the normalized spectral weights from exact readings. The rival may use any finite number of energy levels. The proof never assumes the two measures have the same support or the same gain.

Let $S$ be the finite union of their energy locations, padding either measure by zeros. The candidate is supported on the edge $u$ and a finite set $K$ of other points. All locations in $S$ are at most $u$. Let $n=1+|K|$ and let $J$ be a set of $2n$ distinct readings, all above $u$. For each $x\in J$ the given relative strength is $j(x)$. The hypotheses include the two exact secular equations
$$
 g\sum_{e\in S}\frac{w(e)}{x-e}=\frac{1}{j(x)}
 =h\sum_{e\in S}\frac{v(e)}{x-e}.
$$
Both gains are positive and both sets of weights sum to one. Only the rival weights $v$ need a separate sign hypothesis in Lean. The result is $g=h$ and $w(e)=v(e)$ throughout $S$.

* **Edge.partial_fractions** uses mathlib's Lagrange interpolation theorem to decompose any proper fraction with denominator $\prod_{x\in J}(e-x)$. The even count makes this equal to $\prod_{x\in J}(x-e)$. **Edge.same_integrals** transfers all such weighted sums from one measure to the other.
* **Edge.restriction** uses numerator $(u-e)\prod_{z\in K}(e-z)^2$. Its degree, zeros and strict positivity away from the proposed support are proved. Nonnegative rival masses cannot occur where this fraction is strictly positive.
* **Edge.recover** uses one Lagrange basis polynomial for each support point. **Edge.identify** combines restriction and recovery for arbitrary scaled masses. **Edge.strengths** then sums the recovered masses and divides by the recovered gain.
* **Edge.bound_mass** gives a separate conditional estimate. If a nonnegative certificate has weighted sum at most $\varepsilon$ and is bounded below by $d>0$ on a subset, the rival mass on that subset is at most $\varepsilon/d$. It requires those two bounds as inputs.

All 21 dependency reports use only standard Lean axioms. The formalization starts at the scalar measurement equations. Construction of the probe, derivation of the secular equations, continuous spectra, hidden directions of zero weight and conversion of noisy line measurements to residual bounds lie outside these statements.
