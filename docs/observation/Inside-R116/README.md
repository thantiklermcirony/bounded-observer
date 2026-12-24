[All studies](../README.md) · [Original source](../../../papers/observation-2026-12-24/Inside-R116/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Which wave laws preserve a shared record?

**Daniel John Murray · Bounded Observer R116 · 24 December 2026 · Research in progress**

[Try the two signals](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R116/index.html) · [Mathematical classification](Material/README.md) · [What Lean checked](Material/Kernel.md) · [Replay](Checks.md)

## Why this question matters

Two waves can each carry a reliable message while their relative phase drifts. An observer who keeps only the name of the wave can miss that drift. An observer who records the symmetry under exchanging two copies can see it. We ask what the world in this model would have to be like for that second record to survive every specified comparison.

**Conditional result.** At fixed field values, take at least two unconstrained real scalar fields with a regular local action depending on their first derivatives in four spacetime dimensions. Give the observer access to every mode of the frozen quadratic wave problem, in both traveling directions, with positive energy. Suppose exchange records survive the tests below on six independent rays at every background in an open neighborhood of zero gradient. The propagation cone must then be common to all modes. Its shape can depend on the background.

For an action with five continuous derivatives, the common cone fixes all local gradient dependence from derivatives through order four. After normalizing the measured cone and field response at zero, the remaining propagation law is locally a quadratic or a determinant square root, possibly with a change of variables mixing coordinates and fields. There is additional freedom invisible to the wave test. If the action is polynomial in gradients, even the square root and the mixing disappear. The common cone hypothesis has a physical price. Ordinary observation does not imply it.

## 1. Three routes to the same comparison

Select a wave normal and a nonzero Fourier magnitude in the frozen model. Within each traveling sign group, test the full one-excitation band separately. Dividing frequency by the common wave number gives the positive speeds. A choice of coordinate scale does not affect whether they agree. Test both groups. Treating them as interchangeable can hide a tilt or mistake it for a disagreement.

| Exact condition within each group | Experimental assumptions |
|---|---|
| The initial exchange sign always survives a second exchange reading at two delays of irrational ratio. | Full population support, identical independent copies, controlled relative evolution and a second measurement of symmetry. |
| Even after recording an interference port the initial sign can be recovered perfectly at three pairwise incommensurate delays. | Coherent rate control, access to the port and both copies, and potentially a different optimal decoder at each delay. |
| The mean exchange sign of two thermal copies equals its minimum at a known dimension, or is unchanged between two distinct positive inverse temperatures. | Restricted Gibbs states on a complete band, with the same modes at both temperatures. No rate control is required. |

Each criterion is equivalent to equal speeds within the group in its stipulated experiment. These are statements about distributions. One observed sign cannot certify perfect preservation. [The two-copy calculation](Physical/README.md) derives the probabilities and quantization. [Timing and precision](Physical/Precision.md) gives exact aliases, a sharp equilibrium error bound and a continuous random-delay option. [Six directions](Six/README.md) proves that three independent covectors and their three pairwise sums suffice to decide whether one cone fits all directions. Five directions can fail.

No comparison here requires that the speeds in the two opposite traveling groups be equal to one another. Their difference measures the drift when the two groups are calibrated. The bare equality test alone does not measure the numerical speed.

## 2. From the test to an action

Write $X$ for the matrix of gradients. At each fixed field value let $L$ be the Lagrangian density. The six-ray result and the invertible Legendre transformation give

```math
 \sum_{\mu,\nu} L_{X_{a\mu}X_{b\nu}} k_\mu k_\nu
 =P_{ab}\,h(k,k)
```

for a positive field matrix $P$ and a Lorentzian form $h$. The time direction and three translations are inputs. The spatial quadratic form and drift are determined by the waves, without specifying Euclidean distances between observers.

Normalize the two forms at zero gradient. Put $m=\mathrm{diag}(1,-1,-1,-1)$ in these coordinates and

```math
 L_c(Y)=
 \begin{cases}
 \mathrm{tr}(YmY^\top)/2 & c=0,\\
 \big(1-\sqrt{\det(I-cYmY^\top)}\big)/c & c\ne0.
 \end{cases}
```

The [general local solution](Material/Shear.md) near zero is
$$
 \boxed{L(X)=\det(I+BX)L_c\big(X(I+BX)^{-1}\big)+N(X).}
$$
Here $N$ is a linear combination of minors of all orders up to four, including constant and linear terms. They have zero second variation along a rank-one gradient change. Field dependence of their coefficients can still affect motion. The matrix $B$ measures the first change of the cone with load. If that change vanishes, $B=0$. In that case the formula extends throughout the connected regular domain. Additional invariance of the vacuum Taylor coefficients restricts the minors to a constant and four-row determinants.

- [Why the fourth order suffices](Material/README.md) includes the continuation argument and the role of the positive branch. At fixed field values with $B=0$, a single well-chosen comparison of a loaded characteristic with the vacuum cone excludes $c\ne0$ if they agree.
- [The fifth-order kernel](Material/Kernel.md) is the key algebraic step that survives removal of vacuum symmetry. Lean checks it for every field count above one.
- [Finite polynomial test](Material/Polynomial.md) gives a sufficient number of exact backgrounds for a known degree bound. In the smooth class no finite list suffices. [Stability](Six/Stability.md) bounds the error if sixth derivatives, conditioning, coverage and the initial response through fourth order are controlled independently.

## 3. What this settles in the earlier experiments

The [earlier scalar classification](https://github.com/thantiklermcirony/bounded-observer/blob/971555ab80befa53dc4dec4a5db85d62d68847a5/papers/records-2026-12-22/collection/Common-Cone/Scalars.md) supplied an independent metric cone. [R101](https://github.com/thantiklermcirony/bounded-observer/blob/971555ab80befa53dc4dec4a5db85d62d68847a5/papers/return-2026-12-24/R101/Cone/README.md) studied unconstrained first-order unitary amplitudes. R116 uses the actual longitudinal degrees of freedom of scalar waves and permits the cone to change together across all polarizations. A naive comparison of opposite momenta at equal times would give identical phases for reciprocal positive-frequency waves even when different species have different speeds. This failed test is retained in the [physical argument](Physical/README.md).

The squared three-form of R111–R115 can be present without changing a whole family of planar observations. For that particular model, the additional interaction is sextic in gradients. A transverse wave detects it on a suitable rank-two background. **A nonzero interaction of that form added alone to the common quadratic law is incompatible with perfect exchange protection across those modes.** Reliable species labels survive nonetheless. Thus the two branches of the project impose different requirements. The [interactive example](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R116/index.html) compares a split cone with an alternative that slows both signals together. Only the comparison exposes the difference.

## 4. What is still missing

The detector requires matched copies, complete modes, a controlled background and a justified relationship between a finite frequency experiment and the principal symbol. The mathematical model treats this relationship as exact. Real media can disperse and have additional degrees of freedom. The scalar classification fixes neither the number of fields nor their potential, quantum interactions, gravitational response or the origin of a conscious observer.

The crucial unanswered question is whether a physical system that **must** compare different carriers to keep a record can tolerate any nonzero failure probability with finite resources and repair. A working observer that tolerates errors need not protect exchange symmetry exactly. A new derivation of a universal cone must confront this possibility.

## Relation to established work

Two-copy quantum measurements of purity use established exchange operations. [Ekert and colleagues, 2002](https://arxiv.org/abs/quant-ph/0203016). Common sound speed in a multifield Dirac–Born–Infeld model is also established in a cosmological setting. [Langlois and colleagues, 2008](https://arxiv.org/abs/0806.0336). The question examined here is the converse under full variation of gradients. A separate classification in electromagnetic theory uses different constrained variables. [Russo and Townsend, 2023](https://link.springer.com/article/10.1007/JHEP01%282023%29039). No claim of priority or independent experimental validation is made.
