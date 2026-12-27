# What the outside check gets right and where it needs revision

**Daniel John Murray · R245 · Review of R225**

[Research guide](README.md) · [Short paper](Detector.pdf) · [Grid calculation](grid.py) · [Reproduction notes](Checks.md)

## 1 · What actually stood up to checking

The outside review reported no flaw in R225's route from rectangles to a Lorentz cone. Rechecking the argument and the public files has not produced a counterexample to the stated theorem. The proof remains an analytical proposal awaiting independent specialist review. The [R225 replay](R225-replay.txt) covers five calculations, 20 formal steps and the browser tests. It does not certify the full proof.

The earlier argument has three dependencies worth separating.

* [Signs](https://github.com/thantiklermcirony/bounded-observer/blob/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/relay-2026-12-26/Inside-R225/Signs.md) uses the link between a distribution and its own Fourier transform to rule out a finite hyperplane cover. This supplies nonzero entries needed to orient the table even in the presence of zeros. For a finite spectral measure the displacement support already has interior. The new proof needs no such cover theorem.
* [Wedge](https://github.com/thantiklermcirony/bounded-observer/blob/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/relay-2026-12-26/Inside-R225/Wedge.md) uses two regions where the response vanishes and spectral half-space restrictions. The crucial technical issue is whether the strip estimates are uniform up to their edges and yield one Laurent degree bound independent of the test. Page 2 bypasses the growth estimates by using a finite measure. Page 4 uses the Laurent property as a separate hypothesis.
* [Shape](https://github.com/thantiklermcirony/bounded-observer/blob/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/relay-2026-12-26/Inside-R225/Shape.md) uses contact rays and support symmetries to obtain a quadratic form. The auxiliary norm picks exposed points. Varying it cannot change a recovered cone determined by the supports. The theorem concerns the sets of permitted displacements and frequencies. A numerical amplitude, a material object and a whole observer need not transform by that symmetry.

The rule assumes a real translation space with at least three total dimensions, its linear dual and Fourier pairing, temperance, spanning and universal signs. Its first formulation derives orientability and a proper cone under these assumptions. The intermediate double-support theorem starts with a proper cone of unspecified shape. Neither formulation prescribes a Euclidean spatial ruler. A translation model is substantial structure. A whole physically limitless universe is unnecessary if one can independently justify a suitable local limit. [R226](https://github.com/thantiklermcirony/bounded-observer/blob/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/relay-2026-12-26/Inside-R226/Tangent.md) makes that option explicit and assumes a smooth manifold.

## 2 · Four meanings of finite

| Restriction | Consequence |
|---|---|
| Compact support of the **entire** response or spectrum in all real coordinates | Under the spanning assumptions the analytic-transform argument in the report applies. A bounded piece of a single coordinate needs a different argument. |
| A bounded detector acting on a stationary state | Even infinite bandwidth cannot rescue (1) when the total spectral variation is finite and there are two independent frequencies. See page 2. |
| Only a finite region or menu of observations | A restriction on evidence. It does not make the underlying distribution compactly supported. Page 3 gives exact replicas for a specified class of readings. |
| A finite periodic translation group | Real additive readings vanish on torsion. Choosing representatives of phases changes which rule is being tested. See page 6. |

In particular, a finite record at a site under the [exchange law](https://github.com/thantiklermcirony/bounded-observer/blob/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L107) does not give a bound on the number of sites or the physical extent of spacetime. Each system on page 7 has a finite matrix representation and a chosen vector. The continuum response requires a growing normalization and an increasing family of experiments.

## 3 · The ring check and an exact alternative

I reran the outside review's NumPy search with its original seed. All printed results reproduced, including the five deformed shapes. These are finite searches within a small family. They do not prove a classification.

The original seven-by-seven code included $(0,0)$ among nine frequency choices for the denominator. That mode has no sine term. The [exact count](grid.txt) uses the prime seventh-root identity. An integer linear combination of the seven powers vanishes precisely when all seven coefficients agree. In the odd response this is equality of the counts of each residue and its negative. There are 48 occupied displacement points and eight occupied frequencies.

| Coordinate representatives | Negative products | Ordered rectangles | Fraction negative |
|---|---:|---:|---:|
| Original convention including zero frequency | 21,888 | 186,624 | 11.7284% |
| Same signal, occupied frequencies only | 21,888 | 147,456 | 14.84375% |
| New 81-point example, occupied points and frequencies only | 0 | 360,000 | 0% |
| New example with principal total phase instead | 65,280 | 360,000 | 18.1333% |

The new example is an exact counterexample to a blanket claim about the **coordinate representative convention** on finite periodic groups. It does not contradict R225 on real translations. A detector measuring small increments along a path can keep a running sum. With each true increment strictly between minus and plus half a turn, the observed phase has a unique lift in that interval. Different complete paths on a periodic group can differ by whole turns.

There is also a finite search bound on the real translation model. Write $F(x)=\sum_{j=1}^d a_j e^{ip_j(x)}$. Choose $y$ with $F(y)\ne0$ and independent occupied $p,q$. Pick two directions with readings $(1,1)$ and $(1,-1)$. Set $N>|p(y)|+|q(y)|$ an integer. Test the **next $d$ positions along each ray**, starting at $N$, retaining the common base point $y$. At least one response on each ray is nonzero. Their products have opposite signs. This proves exact failure even without using dense sampling. The one-way argument alone gives no sensitivity guarantee. Page 8 of the [paper](Detector.pdf) adds a sharp relative amplitude bound for two-sided sampling. [Ten exact families](leak.txt) attain equality.

To prove the count, a length-$`d`$ block of zeros of a $d$-term exponential sequence with nonzero bases forces zero at the start. Subtract the sequence multiplied by one base from its one-step shift. One term disappears, leaving a zero block of length $d-1$. Induct and propagate backward by the discarded nonzero base. [Lean](Record.lean) proves this without distinctness of the bases.

## 4 · What would justify the rule in nature?

The [work argument](https://github.com/thantiklermcirony/bounded-observer/blob/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/relay-2026-12-26/Inside-R225/Work.md) needs a stationary reference, physical identification of a translation generator with work, suitable weak drives, repeatability within a common budget and access to enough directions. The assertion that work cannot be extracted cyclically from one chosen equilibrium does not supply all of those hypotheses. A simultaneous test across species remains important.

The two-speed countermodel on page 7 has a useful feature. Each speed separately has an ordinary positive-frequency description with its own causal support. Their sum has a forbidden rectangle using displacements of the fast front and frequencies of the slow one. A common clock energy alone treats both spectra as positive. A moving clock with speed strictly between the two propagation speeds can assign a negative increment to the slower wave. A proof must explain whether preparing that clock and coupling to that wave are both possible under the stated resource rules.

## 5 · Credit and limits

[Borchers and Buchholz (1985)](https://doi.org/10.1007/BF01206185) addressed the lower boundary of the energy-momentum spectrum in sectors with broken Lorentz symmetry. [Borchers (1985)](https://hrcak.srce.hr/file/477001) and [his 1986 Strasbourg account](https://www.numdam.org/item/RCP25_1986__36__81_0/) describe support covariance from locality and the spectrum condition. [Bros and Epstein](https://arxiv.org/abs/hep-th/0204118) derive constraints on dispersion laws from microcausality and energy positivity in Lorentz frames. These precedents distinguish covariance of spectral sets from invariance of field amplitudes. R225 asks an additional inverse question about the shape of an initially unspecified cone. No priority claim follows from this comparison.

The finite replica argument uses the positive cubature result of [Bayer and Teichmann, Corollary 2](https://arxiv.org/abs/math/0502473). The shell estimate addresses general signed or complex measures under the two hypotheses on page 4. In the special positive odd setting, [R226 Spectrum](https://github.com/thantiklermcirony/bounded-observer/blob/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/relay-2026-12-26/Inside-R226/Spectrum.md) gives a stronger symmetry threshold. Its scaling result uses homogeneity. The shell lower estimate here needs no such assumption.
