# How one spare qubit constrains motion

**Daniel John Murray · Bounded Observer · R338 · Mathematical result under exact recovery assumptions**

[Guide](README.md) · [Wave model](Speeds.md) · [Algebra](Memory.lean) · [Massive extension](Clock.md)

A signal can leave a trace of its journey. How much can it change while carrying a message it must deliver untouched? The strongest assumption below is that *one reader*, without the journey log, recovers any quantum message. This tests preservation of every superposition, including correlations with another system.

## A finite list that suffices

Take a logical space of dimension $d\ge2$, a physical carrier of dimension $N\le 2d$, and an isometric encoding $E$. All pulses act unitarily on this carrier. Take one available pulse $T$ with $TE$ different from $E$ even up to phase. Suppose a single decoding channel returns the input perfectly on the following isometries for every tested pulse $U$,

$$
E,\qquad TE,\qquad UE,\qquad UTE .
$$

For a finite menu this list is finite. Perfect recovery means equality of channels, a much stronger claim than passing a finite sample of noisy trials. There is no side information identifying the pulse. The requirement on $T$ only asks for two distinct encodings. They need not be orthogonal.

**Theorem.** Necessarily $N=2d$ and in one fixed basis each tested $U$ acts as $u\otimes I_d$ for a two-level unitary $u$. This suffices for unknown words in the pulses of arbitrary length.

**Proof.** Dilate the decoder to an isometry $W$ into logical space times environment, by retaining its Kraus index. For each tested encoding $V$, purity of the output gives $WV\psi=\psi\otimes s_V$ for a unit vector $\psi$. The environment vector is independent of $\psi$ because applying the map to superpositions of pairs of basis vectors forces their environment vectors to agree. In particular

$$
V^\dagger V'=\langle s_V,s_{V'}\rangle I_d.
$$

The vectors for $E,TE$ are linearly independent, or the encodings would coincide up to phase. Their logical copies span $2d$ dimensions in the range of $W$. The capacity bound now gives equality. Every other environment vector is in that same plane. Each $U$ sends the two spanning copies to the copies for $UE,UTE$, acting identically on the logical factor. This defines its two-level unitary, after reordering the factors. Conversely a tag rotation followed by discarding the tag preserves the message. A larger carrier has this conclusion only on an invariant reachable space of the stated size.

This is a specialization of standard error correction and noiseless subsystem ideas. See [Knill and Laflamme](https://arxiv.org/abs/quant-ph/9604034) and [Knill, Laflamme and Viola](https://arxiv.org/abs/quant-ph/9908066). Our question concerns the implications of that resource constraint for the measured slopes.

## What follows for a generator

For a differentiable pulse family obeying the same conditions, differentiate at identity. Alternatively infer each Hermitian generator from a tested pulse if its spectrum lies in a known common logarithm interval of length strictly less than a full turn in phase. Without this restriction discrete tests do not identify a generator.

For a real linear first-order response $A(\xi)$ remove the scalar trace $\ell(\xi)$. The remaining matrix is

$$
K(\xi)=(b_1(\xi) X+b_2(\xi)Y+b_3(\xi)Z)\otimes I_d,\qquad
K(\xi)^2=q(\xi)I,\quad q=\sum_j b_j^2 .
$$

This uses only the general traceless Hermitian matrix of size two, with $X,Y,Z$ the Pauli matrices. Polarization gives the scalar anticommutator. [Memory.lean](Memory.lean) proves the operator expansion, centered square and polarization from completeness and four scalar blocks. The decoding and dimension argument above supplies those blocks after orthonormalizing the environment pair.

The response has **rank at most three**. No distance was assigned to the controls. A rank-three frequency response with three independent momentum controls gives a Weyl-type equation $(\omega-\ell)^2=q$. The quadratic in frequency and the active coordinates has one positive and three negative signs. A time evolution and the physical interpretation of its controls were supplied. The calculation neither chooses exactly three directions nor identifies their measured units across carriers.

## The converse can fail even at common speed

Suppose only that all centered squares are scalar. Orthogonalize the independent coefficients in the quadratic form and normalize. They become anticommuting Hermitian involutions. With two such matrices, the second exchanges the equal-size sign spaces of the first. Choose a basis in one and carry it to the other. Up to a two-level basis change the matrices are $X\otimes I,Y\otimes I$. Two directions hence admit a protected multiplicity.

A third matrix must be $Z\otimes J$ for a Hermitian involution $J$, by expanding in the four Pauli basis elements and imposing the two anticommutators. A full protected multiplicity exists for these generators exactly when $J=\pm I$. Indeed the oriented product $-iK_1K_2K_3=I\otimes J$ would have to be scalar for a common two-level action. The two signs can coexist with identical frequencies yet fail this condition. For example $J=\mathrm{diag}(1,-1)$ passes every single-control spectral test. An ordered product of three quarter-turn pulses acts differently on the two labels. Equal spectra alone miss this phase. A coherent comparison to a bypass or a superposition across labels can detect it. The orientation test concerns a common protected factor of dimension $d$, not every smaller code.

## What breaks the inference

* Extra capacity allows $\mathrm{diag}(\xi\cdot\sigma,2\xi\cdot\sigma)\otimes I_d$ on $4d$ levels. The two speeds differ and an arbitrary message survives. A tag state with components in both sectors can visit both.
* On four levels a classical bit can select one of two independent two-level rotations of different speeds. The label always survives. The coherence of the labels generally changes, because the outgoing tags depend on the label.
* The commuting generator $p_1Z\otimes I_d$ meets the exact quantum premise with only one active coordinate and a nonstationary tag. Rank three is optional.
* [Stability](Stability.md) supplies a more physical counterexample to a weaker claim. Long-lived storage with a permitted readout can coexist with unequal speeds and actual conversion between waves.

Insisting that the message be preserved by an unobserved environment forces that environment to learn nothing about the message. The protected factor can therefore be a completely passive spectator. A theory of an observer needs to explain why a particular signal should preserve that factor, how it can be written and read, and how it would interact at other times.
