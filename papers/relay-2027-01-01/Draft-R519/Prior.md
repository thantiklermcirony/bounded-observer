# R519 · Which protected records describe a subsystem?

A **positive** observation rule can preserve precisely the wrong four directions. A rule that remains positive beside an untouched two-level reference faces a stronger test. The distinction already occurs inside a single complex four-level system.

These are conditional finite-matrix arguments. The ambient complex system, available operations and allowed reference tests require separate justification. No priority claim or experimental result is implied.

## Two embeddings and a positive counterexample

Use $H_n$ for complex Hermitian matrices, $M_n$ for all complex matrices, $\tau=\mathrm{Tr}/4$ on $M_4$ and $a\circ b=(ab+ba)/2$. A unital copy of the spin factor $V_3$ has real basis $I,S_1,S_2,S_3$ with $S_i\circ S_j=\delta_{ij}I$. The central involution $K=-iS_1S_2S_3$ commutes with all three. On each of its eigenspaces two generators exchange the positive and negative eigenspaces of one another. The dimensions are therefore even. Diagonalize $S_3$, use $S_1$ to pair its two eigenspaces, and recover $S_2$ from $K$. This gives exactly two types up to unitary conjugacy and reversal of the common axis convention.

| Type | Triple in Pauli coordinates | Generated complex algebra | Commutant |
|---|---|---|---|
| Equal orientation | $I_2\otimes\sigma_j$ | $I_2\otimes M_2$ | $M_2\otimes I_2$ |
| Opposite orientations | $Z\otimes\sigma_j$ | $M_2\oplus M_2$ | $\mathbb C\oplus\mathbb C$ |

In the second row $K=Z\otimes I_2$ supplies both central block projections. The corresponding real space $J$ consists of $a\oplus a^\sharp$ with $`a^\sharp=(\mathrm{Tr}\,a)I_2-a=Y a^{\mathsf T}Y`$. Conjugating the lower block by $Y$ gives $a\oplus a^{\mathsf T}$. The transpose acts complex linearly.

For a block matrix $B$, set

$$
d=(B_{11}+B_{22}^{\sharp})/2,\qquad E(B)=d\oplus d^\sharp .
$$

This is unital, trace preserving, idempotent and positive because both compressions and $\sharp$ preserve positivity. It is the trace-orthogonal projection onto the complex span of $J$, since $\sharp$ is a self-adjoint involution for the trace pairing. For $a\in J$ the identity $E(a\circ B)=a\circ E(B)$ follows by pairing both sides with $J$ and moving Jordan multiplication across the trace. Even this Jordan conditional expectation allows the twist.

In transpose coordinates apply $`\mathrm{id}_2\otimes E`$ to a normalized Bell projector supported on the reference and upper block. The lower block is half the partial transpose of that projector, hence one quarter of the swap. The singlet expectation there is $-1/4$. This rules out **2-positivity**. The input is a two-level reference test, distinct from the normalized four-level Choi matrix.

## What can select the embedding?

* **A partner inside the room.** Two noncommuting observables that each commute with all three $S_i$ force the equal case. One nonscalar observable is insufficient because $K$ survives in the opposite case. The ordinary commutation test has a Jordan expression
  $$
  \tau(A^2B^2)-\tau((A\circ B)^2)=\tfrac14\tau([A,B]^\dagger[A,B]).
  $$
  This identifies an algebraic partner. Physical access to that partner is a further requirement.
* **A protected space measured exactly.** A unital 2-positive map $\Phi$ fixing the three involutions fixes every product of them by equality in the Schwarz inequality. Each fixed involution satisfies equality on both sides because its square is $I$. Consequently the opposite case forces at least eight real fixed Hermitian directions. A four-dimensional fixed space excludes it. In the equal case averaging over the first qubit gives exactly the claimed four directions.
* **Why the fixed-space qualifier matters.** Pinching to the two diagonal blocks is completely positive (CP) and fixes the entire twisted copy along with four extra directions. A recovery channel preserving the three axes can therefore succeed even in the opposite case. It is the exclusion of the extra fixed observables, or an independently testable partner, that decides between the two. A gap measured at one time cannot identify a whole microscopic dynamics.

## A finite-precision test for the opposite case

The following calculation gives a check independent of the exact multiplicative-domain argument. It applies to a **specified exact triple** in the opposite case, even if the dynamics only approximately fixes it. For a unital 2-positive complex-linear map define

$$
c_R=\tau(R\Phi(R)),\qquad T_j=KS_j=I_2\otimes\sigma_j .
$$

The seven numbers $c_{S_j},c_{T_j},c_K$ have exactly the feasible set of the seven nonconstant moments of three classical signs $u_1,u_2,u_3$. More explicitly, $c_{S_j}=\mathbb E u_j$, $c_{T_k}=\mathbb E u_i u_j$ for distinct indices, and $c_K=\mathbb E u_1u_2u_3$.

**Derivation.** Form the normalized Choi matrix $D=\sum_{r,s}e_{rs}\otimes\Phi(e_{rs})/4$. Discard its off-diagonal blocks **only on the input block label**. Each remaining principal block is positive by 2-positivity applied to a two-dimensional input maximally entangled with a reference. Their sum after pinching has trace one by unitality. No positivity of the full $D$ is needed. This pinching preserves the expectation of $R^{\mathsf T}\otimes R$ for all seven block-diagonal observables, and that expectation is $c_R$.

The three involutions $S_j^{\mathsf T}\otimes S_j$ commute. Products of two are $T_k^{\mathsf T}\otimes T_k$, and the product of all three is $K^{\mathsf T}\otimes K$. Their joint spectral measure in the pinched matrix supplies the signs. Conversely every deterministic sign triple is implemented by unitary conjugation. Pauli conjugation on the second factor supplies every even sign flip. Conjugating also by $X$ on the first factor flips all three. Mixing these operations realizes every distribution, even with a trace-preserving CP map. This equivalence concerns seven overlaps only.

**Consequences.** The eight inequalities

```math
1+\sum_j u_j c_{S_j}+\sum_{i<j} u_i u_j c_{T_k}
   +u_1u_2u_3 c_K\ \ge 0,\qquad u\in\{-1,1\}^3
```

are necessary and sufficient, with $k$ the remaining index in each pair. Dividing by eight gives the associated probabilities. In particular,

1. If $\Phi$ has range in the twisted space then $c_{T_j}=c_K=0$ by orthogonality. Thus $\sum_j|c_{S_j}|\le1$. At least one axis loses **at least two thirds** of its overlap. Equality with all three overlaps $1/3$ is attained by averaging the three maps $B\mapsto\tau(B)I+\tau(S_j B)S_j$. Each measures a single axis and prepares the corresponding normalized eigenspace.
2. If $c_{S_j}\ge1-\epsilon$ for all $j$, then $c_{T_k}\ge1-2\epsilon$ and $c_K\ge1-3\epsilon$ by the union bound on sign errors. Thus any lower bound $g$ on $`\|R-\Phi(R)\|_{2,\tau}`$ for every unit vector in $J^\perp$ must satisfy $g^2\le4\epsilon$. Indeed each $T_k$ is such a unit vector and $-I\le\Phi(T_k)\le I$, so its squared residual is at most $2(1-c_{T_k})$. This needs no trace-preservation assumption.

These overlap tests are conditional on calibrated axes and on 2-positivity, or on positivity of the two specified maximally entangled inputs after amplification. Uncertainty in the axes requires its own bound. The signs are a representation of a restricted set of channel statistics. They do not provide a classical simulation of arbitrary quantum histories.

## Sources and scope

* Effros and Størmer establish the Jordan structure of positive projections. Størmer explicitly discusses the canonical trace-preserving positive projection onto a finite spin factor. The construction above specializes this known mechanism. [Effros–Størmer, 1979](https://doi.org/10.7146/math.scand.a-11830), [Størmer, p. 2 and Lemma 2](https://arxiv.org/pdf/0904.0103#page=2).
* Barnum, Graydon and Wilce treat the universal embedding $(a,a^{\mathsf T})$ and show how a different composite permits transposition, including an extra classical bit in a composite of complex systems. The chosen tensor product matters. [Embedding and summand swap, pp. 39–42](https://arxiv.org/pdf/1606.09331#page=39), [extra bit, p. 46](https://arxiv.org/pdf/1606.09331#page=46). The Hanche-Olsen theorem concerns a compatible Jordan product on a tensor space with a qubit. It addresses the abstract algebra and does not by itself fix this concrete multiplicity. [Barnum–Wilce, theorem on p. 3](https://arxiv.org/pdf/1202.4513#page=3).
* Choi supplies the Schwarz equality argument and the matrix test for CP. Generic fixed-space assertions need care when there is no faithful invariant state. Blume-Kohout and colleagues distinguish compressed fixed observables from fixed states. The argument here uses the special fixed involutions. [Choi, 1974](https://doi.org/10.1215/ijm/1256051007), [Choi, 1975](https://doi.org/10.1016/0024-3795(75)90075-0), [Blume-Kohout et al., Theorem 5](https://arxiv.org/pdf/1006.1358#page=9).
* Zanardi, Lidar and Lloyd derive a tensor structure given controllable, commuting and jointly complete observable algebras. Here the initial datum is only a Jordan subspace in an already specified $H_4$. The commutant calculation explains when a second matrix factor is available. [Proposition 1](https://arxiv.org/pdf/quant-ph/0308043#page=2).
* Bény, Kempf and Kribs give exact correctability conditions for observable algebras on a code subspace. Bény, Zimborás and Pastawski impose locality through a complementary algebra and constrain recovery. Neither assumption follows from preserving a list of individual tests. [Theorems 1–2](https://arxiv.org/pdf/quant-ph/0608071#page=2), [Theorem 8 and Corollary 9](https://arxiv.org/pdf/1806.10324#page=9).
* Bowles and colleagues show how additional joint measurements constrain relative Pauli signs in a self-testing setting. A simultaneous complex conjugation remains invisible. That setting differs from a calibrated map on $H_4$. [Sections I B–C and Lemma 3](https://arxiv.org/pdf/1801.10446#page=6).
* The overlap calculation uses familiar Pauli Fourier analysis. Its particular application here needs only two positive input blocks. The one-third scale also occurs in the optimal qubit transpose approximation, with a different optimization objective. [Flammia–Wallman, p. 8](https://arxiv.org/pdf/1907.12976#page=8), [Buscemi et al., Eq. 15](https://arxiv.org/pdf/quant-ph/0304175#page=4).
