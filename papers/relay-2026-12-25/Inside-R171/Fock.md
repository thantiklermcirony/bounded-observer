# What can an energy-conserving quantum divider hide?

**R171 · A finite bosonic theorem with an error bound** · [Guide](README.md) · [Arithmetic in Lean](Quanta.lean) · [Calculations](fock.py) · [Output](fock.txt) · [Controller](Rotor.md)

An input can have unknown occupation and phase. Send it into one port with vacuum in the other two. Ask whether the **sum** of output energy readings equals the input energy. In a specified finite sector this question identifies the entire Hamiltonian up to terms of degree two. No Gaussian input law or independent outputs are required.

## 1. The experiment

Take $d$ bosonic modes and their Fock space through **total** occupation $N\ge1$. Each copy uses the same Hermitian energy $H$, with the vacuum expectation subtracted. A uniform constant can be restored. At readout take the sum of the three energies with no interaction. Mix the three creation operators of each mode by the real orthogonal matrix

$$
 M_{ij}=2/3-\delta_{ij},\qquad a=(-1/3,2/3,2/3)^T .
$$

Here $a$ is the first column. The matrix fixes the all-ones vector and squares to identity. This transformation preserves total occupation across all copies. Start with at most $N$ excitations in the first copy and vacuum elsewhere, so the joint cutoff never discards an occupied state. Creation and annihilation monomials below are normally ordered in the full Fock space and **then** compressed. Replacing the oscillator algebra by an exact commutator at the top level would be wrong.

Output $i$ alone is the vacuum loss channel $\Phi_{a_i}$ with signed amplitude $a_i$. This follows by expanding the transformed creation operators on vacuum. Put $`K=\sum_i\Phi_{a_i}^*`$ on observables. The energy defect is $D=H-KH$. Knowing $|\mathrm{tr}(\rho D)|\le\delta$ for all input states is exactly $`\|D\|\le\delta`$ in operator norm. Real and imaginary superpositions of occupation vectors suffice for exact tomography. Inexact tomography needs a reconstruction error budget. Energies of number states alone miss the Hermitian coupling $|0\rangle\langle3|+|3\rangle\langle0|$ entirely.

## 2. The exact selection rule

Use multi-indices $\alpha,\beta$ for creation and annihilation powers. The compressed normally ordered monomials with $|\alpha|,|\beta|\le N$ form a basis. Each has a nonzero entry at $(\alpha,\beta)$, and all other entries have the form $(\alpha+\gamma,\beta+\gamma)$ with $|\gamma|>0$. Order matrix slots by total bra plus ket occupation for a triangular invertible change of basis.

A normally ordered term of degree $k=|\alpha|+|\beta|$ acquires factor $a_i^k$ in a single output expectation. Every term involving an unused input operator vanishes against vacuum by normal ordering. Thus each coefficient of $H$ is multiplied under $K$ by

$$
 s_k=(-1/3)^k+2(2/3)^k.
$$

The constant coefficient is zero by subtraction. We have $s_1=s_2=1$, $s_3=5/9$, and $s_k\le 11/27$ for $k\ge4$. Hence $D=0$ **if and only if** $H$ is a compressed polynomial of degree at most two. Individual higher-order coefficients of $H$ have magnitude at most $9/4$ times their counterpart in $D$. This coefficient statement for real scalars is checked in [Quanta.lean](Quanta.lean). For complex coefficients use the modulus of the same real multiplier. Coefficient extraction may be ill-conditioned.

The conclusion depends on what the ports actually transform. A quadratic Hamiltonian can still contain arbitrary mass matrices, multiple frequencies, pairing terms and different spatial couplings. This theorem alone does not give a common cone.

## 3. Finite error in the energy itself

Let $Q$ be the degree-at-most-two part in that basis. Then

```math
 \boxed{\|H-Q\|\le 10N\,\|D\|.}
```

The estimate is independent of mode count at fixed **total** cutoff. It is a written proof.

Write $A=H-Q$. On this finite space $A=\sum_{j\ge0}K^j D$ since each higher-degree multiplier has magnitude less than one. All elements of $D$ with total bra plus ket number at most two vanish. For a branch of $j$ successive channels, the net signed amplitude $b$ is the product of the individual amplitudes. Composition follows directly from the normal monomials. For any input the probability $p_{\ge r}$ that at least $r$ particles remain obeys $p_{\ge r}\le\binom Nr |b|^{2r}$. Indeed the expectation of the binomial factorial moment of order $r$ scales as $|b|^{2r}$ and dominates this probability.

Split the matrix of $D$ into blocks from vacuum to at least three, one to at least two, their adjoints, and at least two to at least two. Cauchy–Schwarz against a positive state bounds the absolute expectation divided by $`\|D\|`$ (if nonzero) by

$$
 2\sqrt{p_{\ge3}}+2\sqrt{p_1 p_{\ge2}}+p_{\ge2}.
$$

For $\sqrt N |b|\le1$ this is at most $(2/\sqrt6+\sqrt2+1/2)N^{3/2}|b|^3$. For every $b$ we also have the trivial bound one. Hence the individual bound is $\min(1,C|b|^3)$ with $C=3N^{3/2}$.

Sum over branches by following a random path with step probabilities $a_i^2$. A prefix of amplitude $b$ has probability $|b|^2$. The sum of all individual bounds is the expected sum along that path of $\min(|b|^{-2},C|b|)$, including the empty prefix. Until $|b|$ crosses $C^{-1/3}$, sum the inverse squares backwards using ratio at most $4/9$. After crossing, sum the linear terms forwards using ratio at most $2/3$. The total on any path is bounded by

$$
 (9/5+3)C^{2/3}=(24/5)3^{2/3}N<10N.
$$

This gives the estimate without a condition number for a basis conversion.

## 4. Even the best fit needs a growing tolerance

On two modes set $H(n_1,n_2)=n_1n_2/n$ for $n=n_1+n_2>0$ and zero in vacuum. Conditional on $k$ surviving particles in one port, species counts are drawn without replacement. For $k>0,\ n\ge2$ the conditional mean energy is $(k-1)n_1n_2/[n(n-1)]$, by counting ordered unlike pairs. Average over the binomial count in each port with probability $p_i=a_i^2$. The defect is diagonal and equals

$$
 \frac{n_1n_2}{n(n-1)}\left[2-\sum_i(1-p_i)^n\right]\in[0,1].
$$

It vanishes at $n<2$. Thus every input passes a unit error test. Yet at even $N$ the energy is zero at $(N,0),(0,N)$ and $N/4$ at $(N/2,N/2)$. Any affine quadratic in the mode operators has number-basis diagonal affine in the occupations. Its middle value is the mean of its two endpoint values. At least one error is $N/8$ or larger in magnitude. This proves necessity of order $N$ even with the best possible fit for two or more modes.

[The replay](fock.txt) includes exact arithmetic on all 81 normally ordered basis elements of one mode through cutoff eight, 187 two-mode population cases and numerical tests with complex Hermitian matrices. A one-mode example $`(n-1)_+`$ exhibits growth against the specified vacuum fit only.

## 5. Relation to the apparatus

Both directions of a calibrated exchange, including preparation of the reverse input with its correlations, can supply a two-sided energy test if the apparatus cannot sustain an average energy contribution in either direction. Photon loss, missing phase references, unmeasured modes, the choice of sector and the actual transformation must be audited. A nonlinear energy could simply make the proposed device impossible.

For background on loss channels see [Ivan, Sabapathy and Simon](https://arxiv.org/abs/1012.4266). For the distinct characterization of Gaussian **states** via independence of mixed outputs see [Cuesta](https://arxiv.org/abs/1902.05298). This calculation concerns a Hamiltonian tested through the summed energy. It makes no priority claim. The [equilibrium analysis](Spectral.md) separately addresses what a pulse or constrained thermal measurement reads.
