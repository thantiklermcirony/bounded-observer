# When do records determine how a system moves beside another?

**Daniel John Murray · Bounded Observer · R506 · 31 December 2026 · Local research draft**

[Plain language](../Where-we-stand-R506.md) · [Guide](README.md) · [Proof scope](Kernels.md) · [Counterexamples](Stress.md)

## The question

An observer knows the results of every allowed preparation and reading on any finite number of similar systems. Each record held through an interval is exposed to the same apparatus. Can the observer infer what would happen if one more record could be kept outside its action?

In real quantum models there is a precise obstruction. A matrix equal to minus its transpose cannot itself be a density or a reading. Its tensor product with a second such matrix is symmetric and can enter a physical comparison. Knowing how an operation acts on all the accessible matrices need not specify its action beside a newly protected system. Earlier R505 gave this problem on a single real two-level system. Here the laws must fit together on **every finite number** of exposed systems.

The central result gives a sufficient condition for existence and uniqueness of the full continuous law. [The ordered version](Order.md) removes the numerical time and homogeneity assumptions. The next paper gives the exact remaining freedom [when the condition fails](Jumps.md). We start with a positive rule for actual records, without assuming it has a completely positive extension.

## 1. Contract

Fix an integer $d\ge2$. At each duration $s\ge0$ and each finite size $n\ge1$, an observed operation $V_n(s)$ is a **real linear positive trace-preserving map on the real symmetric matrices** on $(\mathbb R^d)^{\otimes n}$. All such density matrices and effects are allowed in the description. Probabilities use the trace rule. In addition assume the following.

1. Permuting the systems merely permutes the answers.
2. Discarding any output yields the answer from the smaller operation on the corresponding reduced input, including when the input was correlated. There is no signalling by the choice to add a slot.
3. For each size, motion starts at identity, is continuous there and satisfies the time-homogeneous semigroup law. We address complete operations over time, with no unreported device memory that changes that law.

A **completion** consists of real completely positive trace-preserving maps on all real matrices, agreeing with the visible maps and satisfying all three requirements on all matrices. Real complete positivity means a representation by real Kraus matrices. Its significance is that the operation can consistently be tensored with identity on an arbitrary protected memory. Uniqueness concerns the linear maps, without implying unique microscopic implementations.

This is an exchangeable apparatus. Arbitrary interacting systems generally violate the second requirement. We assume a real matrix cone and tensor powers, a common time parameter and access to the specified operations. The number of copies is never a physical infinity. Requiring compatible laws for every finite size is a strong mathematical hypothesis that no finite sample can verify.

## 2. The observable condition

Pick **one two-dimensional plane** of the single-system real vector space. On it use the interchange $X$ and sign $Z$ and their four pure eigenstates, taken with equal probability. For each of two exposed slots independently choose one such state, prepare it and later check if it returns to that same ray. Leaving the plane counts as failure. Let $F(s)$ be the probability that **both** checks fail in one call, computed using $V_2(s)$. Each trial starts from the specified product input. Other slots may be discarded.

**Theorem.** If
$$
F(s)=o(s)\qquad(s\downarrow0),
$$
then every $V_n$ has a common completion, and there is exactly one such family. This holds for every finite $d$. For a two-level system existence holds even without the condition. The condition is sufficient and can fail for a unique completion.

The test excludes a first-order rate of coincident failures on the chosen plane. It allows independent first-order losses on each copy, and permits some correlated motion. The value $F(0)=0$ alone is automatic. A single finite-duration frequency cannot establish a zero derivative.

**A finite formula for any hidden generator entry.** Use Hermitian coordinates in which ordinary real symmetric basis elements are even and imaginary skew basis elements are odd under transpose. On the chosen plane write $Y=iXZ$, extended by zero. Its coefficient for a map $M$ is $y=\mathrm{Tr}(YM(Y))/2$. For a matrix entry $a$ from an odd input word to an odd output word on $n$ slots, let $V_s[a y^j]$ denote the measured coefficient on $n+j$ slots obtained by adjoining $j$ copies of $Y$ to both words. Use the same scalar normalization for $a$ and divide by two for each extra slot. For $j$ odd these are symmetric input and output words, recoverable by real state and effect tomography. Linear combinations of states are only used to calculate the coefficient.

The missing generator entry equals

```math
\left.\frac{d}{ds}\frac{3V_s[a y]-V_s[a y^3]}2\right|_{0+}.
```

Thus a fixed entry uses at most three additional **moving** systems once the hypotheses hold. Section 6 gives a refinement using one. The theorem does not infer the law of an arbitrary interaction with a new system. It determines the extension by identity under the stated completion rule.

## 3. The representation supplied by the records

Fix a duration and suppress it. Extend the observed law for calculation by
$$
C_n(B)=V_n\big((B+B^T)/2\big),
$$
using complex linearity on the symmetric part. For positive Hermitian $B$ its symmetric part is a real positive matrix. Thus $C_n$ is positive and trace preserving. This operation is unchanged under a global transpose at the input or output. Symmetrization commutes with partial trace, so the extensions are consistent. They are auxiliary positive maps and need not themselves be completely positive.

The following representation is useful. There is a unique probability measure $\nu$ on a compact set of trace-preserving Hermiticity-preserving single-system maps such that

```math
C_n=\int M^{\otimes n}\,d\nu(M).
```

Almost every $M$ is **tensor-stable positive**, meaning that every $M^{\otimes k}$ is positive on complex positive matrices. The measure is invariant under either precomposition or postcomposition with transpose. Individual maps in it need not be real or completely positive.

**Proof.** Use normalized Choi matrices $J_n=(\mathrm{id}\otimes C_n)(|\Phi\rangle\langle\Phi|)$ for a unit maximally entangled vector, arranged as input-output pairs. They have trace one, input marginal $I/d^n$, and are consistent on deleting pairs. They are block positive across all inputs versus all outputs, meaning
$$
\mathrm{Tr}((A\otimes B)J_n)\ge0 \quad(A,B\ge0),
$$
because this is $d^{-n}\mathrm{Tr}(B C_n(A^T))$. We do not treat them as positive density matrices.

Choose linearly independent informationally complete positive measurement effects summing to identity on each side. Such a basis follows by taking the rank-one projectors of a basis and of its pairwise real and imaginary sums, then normalizing by the inverse square root of their total. Their products on a pair give a basis. Applying this fixed test on every pair gives an ordinary consistent exchangeable probability distribution. Classical de Finetti on a finite alphabet gives a mixture of independent repetitions with probability vector $q$. Inverting the measurement basis gives a Hermitian trace-one matrix $J(q)$, not yet known to be positive. By spanning, $J_n=\int J(q)^{\otimes n}d\nu(q)$. Uniqueness follows from the same tomography or compact moment determinacy.

To check its powers, fix positive tests $A,B$ on $k$ input and output registers and put $g(q)=\mathrm{Tr}[(A\otimes B)J(q)^{\otimes k}]$. Weight the outcomes of the fixed test on $N$ further pairs by any nonnegative continuous function $h$ of their empirical frequencies. Each term is nonnegative by block positivity of $J_{k+N}$. In the integral this gives $`\int g(q)\,\mathbb E_q[h(\hat q_N)]\,d\nu(q)\ge0`$. Bounded convergence gives $`\int g h\,d\nu\ge0`$. Take $h=\max(0,-g)$. Countably many dense tests and all integer $k$ now give block positivity of every power almost surely. The first two moments of each input marginal coordinate have zero variance since the full input marginal is a product of identities. Thus almost every map preserves trace. Compactness follows from the probability simplex and linear inversion. Transpose invariance follows by uniqueness of the compact moment law, applying each transpose to the whole family. This proves the representation.

The argument adapts the [tomographic de Finetti proof for test spaces](https://arxiv.org/abs/0712.2265) and the [process representation of Fuchs, Schack and Scudo](https://arxiv.org/abs/quant-ph/0307198). The extra localization step is needed because the initial Choi matrices here are only block positive. Using complex coordinates is essential for this argument. A [purely real state decomposition can fail](https://arxiv.org/pdf/quant-ph/0104088#page=21). No physical access to the auxiliary complex tests is postulated.

## 4. A two-level test forces a choice of orientation

Write $\tau$ for transposition. The four maps $M,\tau M,M\tau,\tau M\tau$ form an orbit, with possible repetitions. Simultaneous transpose $\tau M\tau$ is complex conjugation in real coordinates and preserves complete positivity. A one-sided transpose of a completely positive map is completely positive exactly when its Choi matrix has positive partial transpose (PPT). An orientation means a choice between the two simultaneous-transpose classes in this orbit. The visible record law fixes the orbit distribution.

**A useful corner lemma.** Let $J$ be a Choi matrix with every power block positive. Suppose local linear filters on input and output reduce it to a two-by-two pair with trace $q>0$ and overlap $B>q/2$ with a maximally entangled unit vector. Then $J$ is positive semidefinite. Its partial transpose cannot be positive semidefinite because the partial transpose of that rank-one projector has largest eigenvalue $1/2$.

Here are the details for positivity. Average the corner over matched local changes of basis preserving the chosen vector. In a Bell basis, local Pauli operations remove the other off-diagonal entries and local Clifford permutations equalize the other three weights. The result is $B\Phi+(q-B)(I-\Phi)/3$ for the Bell projector $\Phi$. This remains block positive. A product vector orthogonal to the chosen vector gives $B\le q$, so the twirled corner really is positive. After normalization its fidelity $p=B/q$ exceeds $1/2$.

By the [two-qubit distillation argument](https://arxiv.org/abs/quant-ph/9607009), local filters and classical selection on sufficiently many copies approximate any desired finite maximally entangled vector. In detail, the [bilateral recurrence](https://arxiv.org/pdf/quant-ph/9511027#page=2) on two independent Bell-diagonal pairs, with the three other weights all $(1-p)/3$, keeps equal bit-error labels and adds the phase-error labels modulo two. Twirling again gives
$$
p'=\frac{10p^2-2p+1}{8p^2-4p+5}.
$$
The success probability is the denominator divided by nine. The numerator of $p'-p$ is $(1-p)(4p-1)(2p-1)$. These iterates approach one. [The scalar convergence is formalized](Record.lean). Use enough nearly perfect pairs to reach dimension at least $d$ and project onto equal first $d$ basis indices on the two sides. Every finite stage has nonzero probability.

Keep one original copy of $J$ aside during these filters. A sum of product congruences preserves block positivity across the full input/output split. Taking the limit gives block positivity of $J\otimes\Phi_d$. This implies $J\ge0$. Indeed contract the two extra indices against local vectors with coefficient matrices $A,B$. The result on the original pair tests $J$ on a vector proportional to the entries of $AB^T$. By choosing one matrix to be identity all vectors are possible. These filters are used in the mathematical proof, with no laboratory control over Choi matrices presumed.

**Two-dimensional existence.** For $d=2$ every tensor-stable positive map is completely positive in at least one orientation. This is [Müller-Hermes, Reeb and Wolf, Theorem 2](https://arxiv.org/pdf/1502.05630#page=3). To see this here, if the partial transpose has a negative vector, write it as a local filter of the maximally entangled vector. Move the filters onto $J$, conjugating the filter on the transposed factor. The resulting block-positive matrix has negative expectation against swap, since the partially transposed Bell projector is half the swap. Thus the singlet has weight greater than half the trace. Its trace is positive, since a trace-zero block-positive matrix vanishes by averaging nonnegative product expectations and using spanning. The corner lemma forces $J\ge0$. If the partial transpose was positive, that orientation already works.

In each orbit with a completely positive representative, choose one such representative and mix equally with its simultaneous transpose. This gives a real channel after averaging its tensor powers at each size, since the resulting Choi matrices are real positive. One can order the finite list of matrices lexicographically to make a measurable choice. The visible blocks agree with the supplied ones. Indeed the tuple of powers restricted to even inputs and even outputs is unchanged by either transpose, while terms with opposite input/output parity cancel in the conjugate average.

**All dimensions with a good plane.** Compress the input and output of $M$ to the chosen plane. Write $q=\mathrm{Tr}(M_{\rm plane}(I_2))/2$ and $x,y,z$ for the three diagonal Pauli transfer coefficients, each with divisor two. The trace of the normalized two-level Choi corner is $q\le1$. We use a unit entangled vector on the plane, so the compressed normalized Choi matrix is rescaled by $d/2$. Its conditional failure probability in the four-state test is
$$
f=1-q/2-(x+z)/4.
$$
Indeed the two $X$ preparations have average survival $(q+x)/2$, and likewise for $Z$. Each orientation is positive on real preparations and all have the same $f$. The Bell overlaps in the two orientations are $(q+x+z\pm y)/4$. If $f<1/4$, then $x+z>3-2q\ge q$. Here $q>0$ because survival is bounded by the mean chance of remaining in the plane, which is $q$. Choose the larger overlap. It exceeds $q/2$ and the corner lemma forces **one and only one** completely positive orientation on the whole space. This step uses positivity of every tensor power. Positivity of an isolated two-by-two corner alone does not prove the claim.

In the representation of section 3 the measured probability of simultaneous failure is exactly

```math
F(s)=\int f(M)^2\,d\nu_s(M).
```

Here the preparation choices are independent conditional on the common map. The two outcomes can be strongly correlated after averaging. The mass where $f\ge1/4$ is at most $16F(s)$. On this part one may temporarily replace the whole orbit by identity. The resulting real completely positive family $T_n(s)$ agrees with the observed action up to trace norm $32 F(s)$ on every density matrix, uniformly in $n$. Indeed, each removed component gives a positive trace-one output by tensor stability, and two density matrices differ by at most two in trace norm. At $d=2$ one may instead choose an exact orientation everywhere.

## 5. From separate durations to a single law

A different choice at each duration need not obey the semigroup law. We need a common motion.

For any fixed real matrix dimension, a real channel $T$ satisfies

```math
\|T-I\|\le C\,\|(T-I)|_{\rm sym}\|
```

for a finite dimension-dependent $C$ and any fixed compatible choice of norms. Otherwise normalized differences $`(T-I)/\|T-I\|`$ have a subsequential limit $L$ of norm one vanishing on every symmetric input. The exponentials of any positive multiple of $T-I$ are real channels by their Poisson series. Hence $\exp(uL)$ is a real channel for every $u\ge0$ and fixes every real pure state. Every Kraus matrix must map each real vector into its own span, by positivity of the contributions to that pure output. Testing sums of basis vectors makes each Kraus matrix scalar. The channel is identity on all matrices, so differentiation gives $L=0$, a contradiction.

Take $s\downarrow0$. The visible maps have finite generators by the elementary continuous finite-dimensional semigroup theorem. For example, integrate $V_n$ from zero to a short $h$. The integral is invertible for small $h$ since its average tends to identity. Multiplication by this integral writes $V_n(s)$ times a fixed invertible matrix as $`\int_s^{s+h}V_n(v)\,dv`$, giving differentiability. Thus the visible deviations are $O(s)$. With $F(s)=o(s)$ the replacement error in section 4 is negligible, or use the exact choices when $d=2$. By the norm bound, $(T_n(s)-I)/s$ is bounded for each fixed $n$.

Use a diagonal subsequence to obtain simultaneous limits $L_n$. They preserve the linear permutation and disposal identities and agree with the visible generators. The family $\exp(uL_n)$ consists of channels by the Poisson argument and finite-dimensional closure. Its restriction is exactly $V_n(u)$, and all compatibility identities persist under exponentiation. This proves existence, without requiring a continuous selection of the intermediate orientations.

## 6. What actually determines the missing entries

In any completion, complexify the real Kraus maps. The full discard and permutation identities persist. By [the channel de Finetti theorem](https://arxiv.org/pdf/quant-ph/0307198#page=4), each duration now has a directing law $\mu_s$ on complex channels. It is invariant under simultaneous transpose by uniqueness and reality. Averaging also over the other orientation gives exactly the canonical $\nu_s$ of section 3, by uniqueness. Thus $F(s)$ is also $\int f^2d\mu_s$.

Consider any one normalized odd-to-odd coefficient $a(M)$ of $M^{\otimes n}$, with $|a|\le1$ for channels. Such coefficients span the missing block. For example one may use a trace norm one Hermitian input word and an operator norm one Hermitian output word, then rescale. The transfer coefficient $y$ satisfies $|y|\le1$ by trace norm contraction. Positivity of the corner Choi matrix on the Bell state obtained by applying $Y$ on one side gives $x+z-y\le q$, so
$$
0\le1-y\le4 f.
$$
Multiply $a$ by the scalar polynomial $h(y)=(3y-y^3)/2$. The resulting terms have even parity on both sides and can be read using exposed systems alone. The identity
$$
1-h(y)=(1-y)^2(2+y)/2
$$
gives a **finite-duration, dimension-independent error bound**
$$
\left|\mathbb E_{\mu_s} a-\frac{3 V_s[a y]-V_s[a y^3]}2\right|\le24 F(s).
$$
This is an entrywise statement for the stated normalization. Its constant is not claimed optimal. Since the two sides agree at duration zero, $F(s)=o(s)$ makes the derivatives coincide. Even-to-even entries were already observed. Mixed-parity entries vanish by reality and adjoint preservation. This proves uniqueness of every generator, hence of the continuous family. The integral error and the limiting step are [machine checked](Kernels.md).

**Only one extra exposed system is needed for an exact derivative.** Let $a_0$ be the value at identity. Use the alternate visible expression
$$
V_s[a y]+\tfrac12a_0(1-V_s[y^2]).
$$
Its pointwise residual is $(1-y)(a-a_0(1+y)/2)$. The second moment of the first factor is at most $16F(s)=o(s)$. The second moment of the other factor is $O(s)$, since its expansion consists of polynomial channel entries in the completed hierarchy, differentiable in expectation at zero and vanishing there in combination. Cauchy–Schwarz gives an $o(s)$ residual. For a finite-time error reading, use $D=V[a^2]-2a_0 V[a y]+a_0^2V[y^2]$. The residual can be written $(1-y)(a-a_0 y)-a_0(1-y)^2/2$, so its absolute mean is at most $4\sqrt{F D}+8|a_0|F$. Estimating $D$ can require $2n$ slots. The cubic formula uses only $F$ for its error estimate.

**For a two-level carrier**, measure the change probability $m(s)$ of the relative sign $Y\otimes Y$ with a tracial start and an ideal first projective measurement. Then $m(s)=(1-V_s[y^2])/2$. With $g(s)$ the unobserved single-system gain on $Y$,
$$
0\le1-g(s)-m(s)=\tfrac12\mathbb E_{\mu_s}(1-y)^2\le 8 F(s).
$$
This constant is sharp, even at the derivative level. The [paired counterexamples](Stress.md) attain both limits. In particular, the rate $\lambda=-g'(0)$ satisfies $m'(0)\le\lambda\le m'(0)+8 F'(0)$. For finite $s$ one may directly compare the inequality with a separately protected reading $p_{\rm prot}$ satisfying $2p_{\rm prot}=1-g(s)$. This makes a concrete consistency test without estimating a derivative. See [the protocol](Trial.md).

## 7. What the result closes

Inside this class the observer can replace a protected comparison by moving comparisons under a precise joint-failure condition. For two-level carriers the requirement of positive consistent answers at every finite size already supplies a real completely positive completion. Demanding consistency changes the answer beyond studying each visible law in isolation. It does not always make the answer unique. When the two failures occur together at a first-order rate, the [exact classification](Jumps.md) decides which freedoms survive if a completion exists.

In particular there is no derivation here of an unrestricted physical dynamics. A static universe and many different reversible laws pass this test. The real state cone, composition into similar slots, the disposal identity and the time law carry substantial information. A bounded apparatus cannot inspect all sizes or rule out arbitrarily rare common shocks. The [finite majority test](Majority.md) drops the infinite extension assumption at the price of starting with a specified channel and a finite error interval. The [memory test](Memory.md) studies how a physical record can justify a channel approximation by a different route.

These are conditional mathematical results. No laboratory tested them in this study. The approach builds on the earlier results cited in the text, and we make no claim to priority.
