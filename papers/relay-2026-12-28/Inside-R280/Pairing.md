# Does allowing pair creation remove the distinction?

[Overview](README.md) · [Passive theorem](Cutoff.md) · [Statistical design](Protocol.md) · [Boundary tests](paired.txt)

**With the stated hard ceiling the distinction survives. With imperfect resolution, count two more outcomes.** These are outcomes in the same detector setup, so they need no new rotation settings. They do require retaining trials discarded in the passive version.

Retain both C modes occupied. On the four remaining modes A and B count every even particle total, including zero and four. Use the same denominator throughout. Let $R$ be the AB block with one particle in each pair and $`r=\mathrm{tr}\,R`$. The other probabilities are

| Label | Occupation on A and B | Total energy including C |
|---|---|---:|
| $c$ | Empty | 10 |
| $a$ | AA | 12 |
| $r$ | AB | 14 |
| $b$ | BB | 16 |
| $d$ | All four | 18 |

The enlarged rival consists of arbitrary mixtures of fermionic Gaussian states, including parity-preserving pairing and changes of mode basis by canonical linear transformations of creation and annihilation operators. No assumption that each component is stationary is required. We test the even-sector data after fixing individual spectator occupations. Any discarded modes can be refined in an occupation basis. The argument presumes no additional coherent selection of the two-particle sector in preparation.

**Theorem.** For these measured blocks alone, a Gaussian mixture exists exactly when

$$
 K(R)\le\sqrt{ab}+\sqrt{cd}.
$$

Here $K$ is half the homogeneous concurrence as defined in [Cutoff](Cutoff.md). The weaker negative eigenvalue witness also obeys this inequality. With the ceiling at 14, $b=d=0$, so the same fixed random device violates the enlarged bound almost surely. A change of particle-hole convention within the Gaussian model cannot by itself defeat this conclusion if the five probabilities and the middle matrix refer to the same measured events. A different assignment of physical energy to those events can invalidate the cutoff.

## Derivation

Preservation of Gaussianity by individual mode readings and the four-mode convex Gaussian criterion are established results. This is their application to partially recorded sectors. [Bravyi on fermionic linear optics](https://arxiv.org/abs/quant-ph/0404180) · [Oszmaniec, Gutt and Kuś on four modes](https://arxiv.org/abs/1406.1577)

A mixed Gaussian state is a mixture of pure Gaussian states by diagonalizing its independent quasiparticle modes. Refine the unused modes as above. In a pure even four-mode component write the vacuum and full amplitudes as $w,z$ and the six middle amplitudes as $u,M_{00},M_{01},M_{10},M_{11},v$. Its Gaussian condition in this order is

$$
 wz=uv-\det M .
$$

For $w\ne0$ the exponential of a pair creation operator with coefficients given by the six amplitudes divided by $w$ has just the required vacuum, two-particle and four-particle terms after multiplication by $w$. Its last coefficient is the Pfaffian of the pair matrix times $w$. Conversely every even pure Gaussian state with vacuum overlap has this form, by solving the linear annihilation equations. In more detail the annihilator coefficients of the destruction operators must be invertible, since a pure creation operator cannot annihilate a state with nonzero vacuum coefficient. Multiplying by that inverse gives annihilators of the form $f_i-\sum_j Z_{ij}f_j^\dagger$ with $Z$ antisymmetric by anticommutation. Their common vacuum is the pair exponential.

The identity extends by continuity to the even Gaussian orbit. Equivalently, at zero vacuum amplitude there must be a certainly filled orbital by singularity of the destruction coefficients. In an orbital basis containing it the two-particle part has that orbital as a common factor, giving zero Pfaffian. Conversely when $w=0$ and the two-particle part is nonzero with zero Pfaffian, it is a determinant on two orbitals by the minor relation. Fill these and take a vacuum-plus-pair combination on the complementary two. The remaining full-only case is a determinant.

For any ensemble $K(R)\le\sum_j|\det M_j|$. Apply the triangle inequality and two Cauchy–Schwarz inequalities to obtain the stated bound. [Lean](Record.lean) checks this coefficient inequality.

Conversely choose a middle ensemble attaining $K(R)$. Split each $t_j=\det M_j$ into two demands $u_jv_j=f t_j$ and $w_jz_j=-(1-f)t_j$ where $f=\sqrt{ab}/(\sqrt{ab}+\sqrt{cd})$. If the denominator vanishes all demands are zero. Each pair of demands fits its budgets by the same magnitude allocation as in [the passive proof](Cutoff.md). Fill any leftover diagonal probabilities with pure occupation patterns. One may randomize the phases of A and B independently to remove other block coherences. All these components are Gaussian, proving sufficiency. [The construction](paired.py) additionally checks the dimension of the span produced by all creation and annihilation operators on each generated pure state.

**A trap for the passive test.** Take $w=1/2$, $z=-1/2$, $u=v=0$ and $M=I/2$. This is a Gaussian state. The AB result alone gives a Bell pair. The passive test has zero allowance, while the additional $\sqrt{cd}=1/4$ saturates the correct bound exactly. If the experiment keeps only the total-four-particle trials and discards the records at 10 and 18, this loophole is real.

## A lower bound on the part outside the rival class

For a state normalized within the declared sample, let $p$ be the total weight of arbitrary states in any decomposition whose remaining components are Gaussian. The minimum decomposition cost $K$ is subadditive on positive blocks by concatenating ensembles. On an unrestricted block it is at most half its trace by the arithmetic-geometric mean bound on the two Schmidt amplitudes. The Gaussian contribution uses at most the observed budgets. Thus

$$
 p\ge 2\max(0,K(R)-\sqrt{ab}-\sqrt{cd}).
$$

This bound also holds with $K$ replaced by $N$ or a fixed negative witness expectation. It concerns the selected state. It does not estimate the fraction in an unselected source unless the selection probability is also accounted for.

## Five-count validation

Use the independent pilot and three settings in [the trial design](Protocol.md). Retain the common C-filled even sample, with counts $n_a,n_b,n_c,n_d,n_r$. Set $\delta=\alpha/6$ for the four upper probability limits, the lower AB limit and the conditional witness upper bound. Reject only if

$$
 r_-\max(0,-w_+)>\sqrt{a_+ b_+}+\sqrt{c_+ d_+}.
$$

The same one-sided reasoning applies. [Worked hypothetical counts](five.txt) show why a small number of detections or a substantial upper tail can block rejection. [Code](five.py) computes the margin. This tests a population of repeated preparations under a trusted measurement model. Detector losses, basis mismatch and energy leakage into unobserved modes need separate characterization.
