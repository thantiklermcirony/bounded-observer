# What survives when space and time exchange places?

**Daniel John Murray · The Bounded Observer · R325 · Mathematical study for review**

[Research guide](README.md) · [Calculation](seam.py) · [Results](seam.txt) · [Formal proof](Seam.lean) · [Lean report](Seam-log.txt)

A label that appears at every corner can give the exact curvature weight and the same entropy at a cut. In an explicit model with all four axes treated alike, the full neutral transfer nevertheless has **rank one**. An observer confined to the states that can propagate has no independent neutral record.

This example leads to a more general result. Suppose two finite theories on the products below have positive transfer operators. Require that either circle can serve as time, and that at equal spatial volume and duration their relative partition sum depends on the shape only through the proposed curvature weight. The ratio of their numbers of propagating states must then be **independent of the volume**. In particular, exact agreement on all these geometries excludes an added independent propagating register at every square. This comparison still allows a common volume cost, global sectors, constraints and arbitrary interactions in the two theories.

## 1. A local construction at a fixed step

Use a closed regular cubical four-manifold with one cyclic link around each square. A four-cube has eight bounding three-cubes called walls. Each wall carries six neutral indices, one for each square on the wall. Each index has $D$ possible values. Across a glued wall contract matching indices by the ordinary sum with no normalization. The label is neutral under any pre-existing gauge group.

Within a four-cube each square lies on two of its walls. Contract the two indices at this corner with the matrix

```math
 C_{ij}=\delta_{ij}\,p_i^{1/4},\qquad p_i>0,\quad\sum_i p_i=1.
```

The tensor of the four-cube is the product over its 24 corners. It is invariant under every permutation and reflection of the axes, with the indices carried along. This is a higher-dimensional version of the familiar corner double-line construction. See [Gu and Wen, section III](https://arxiv.org/abs/0903.1069) and [Evenbly and Vidal, equation 6 and Figure 7](https://arxiv.org/abs/1412.0732). The following calculations concern it as a model for a geometric count. No claim of priority for the tensor is made.

Each square $f$ of the closed geometry carries one loop of length $r_f$, the number of four-cubes touching that square. Distinct loops are independent. Thus

$$
 Z=\prod_f z(r_f),\qquad z(r)=\sum_i p_i^{r/4}.
$$

This realizes the fractional moments from R324 by actual finite contractions, including at three and five corners. For $p_i=1/D$, if there are $N_2$ squares and $N_4$ four-cubes,

```math
 Z=D^{\,N_2-6N_4},\qquad N_2-6N_4=\tfrac14\sum_f(4-r_f).
```

The normalization is local. The factor $D^{-6}$ per four-cube makes a flat square contribute one. A different scalar per cube changes the volume cost. Associativity of the sums makes gluing along a complete wall independent of the order of contraction. Replacing a physical lattice by one with more cells is a distinct operation.

## 2. Open the history

Take space to be a closed regular cubical three-manifold $M$ with $V$ cubes, $3V$ faces and $E$ edges. Form one step $M\times[0,1]$. Around each spatial edge $e$, a complete loop at the square $e\times[0,1]$ contributes $z(r_e)$. On each end, each spatial face is half a loop with two corners, giving the normalized pair

```math
 |\phi\rangle=\sum_i\sqrt{p_i}\,|i\rangle|i\rangle .
```

The two indices belong to the two adjacent cubes on that time slice. Writing $|\Psi\rangle$ for the product of these pairs over all faces gives the complete one-layer transfer

$$
 T_M=\left(\prod_e z(r_e)\right)|\Psi\rangle\langle\Psi|.
$$

The count follows directly by closing any number $q$ of steps. Each join contributes $\langle\phi|\phi\rangle=1$, and $\mathrm{tr}(T_M^q)=(\prod_e z(r_e))^q$. At uniform weights the multiplier per step is $D^{E-3V}$.

There are three different readings of this construction.

* **At a spatial cut** the displayed boundary vector has reduced probabilities $p_i$ for each pair it splits. A cut splitting $b$ pairs has entropy $-b\sum_i p_i\log p_i$, equal to $b\log D$ for uniform weights.
* **In the history** the closed weight grows as $D^{q(E-3V)}$ for uniform weights. The small loops in successive layers are independent sums. There is no persistent value connecting those loops.
* **For a propagating observer** the auxiliary slice has $D^{6V}$ basis states. Only one direction has nonzero transfer. The transfer quadratic form is nonnegative, so gluing a half-history to its reflection gives a nonnegative result. Quotienting the null space of this form leaves one neutral dimension. Every linear observable preserving this line acts on it by a scalar. An operation distinguishing all $D$ labels on one half-pair generally leaves the line.

In particular the transfer is positive semidefinite but singular for $D>1$. No exponential of a finite Hermitian Hamiltonian on the full auxiliary space can equal it. On the propagating line alone the uniform model gives the scalar energy $-(E-3V)\log D/a$ for step $a$. This scalar drops out of isolated real-time measurements. A comparison between geometries needs further physical couplings and a common normalization. The kinematic entropy is not a proof of an internal observer's access to the neutral labels.

## 3. Exchange of the circles gives a rank test

Let $S_\ell$ be the square mesh on the surface of an ordinary cube of side $\ell$, with $6\ell^2$ faces. Let $C_p$ be a circle of $p$ cells. Space is $M_{\ell,p}=S_\ell\times C_p$, and the closed history has an additional circle $C_q$. Take positive integers $\ell$ and $p,q\ge3$. The number of spatial cubes is $V=6\ell^2p$. The surface has $12\ell^2$ edges and $6\ell^2+2$ vertices, hence $E=3V+2p$. The curvature count of the whole history is $2pq$.

### Assumptions

For each spatial array let $T_{\ell,p}$ and $B_{\ell,p}$ be the nonzero finite positive semidefinite transfer matrices of a candidate and a baseline theory. Their dimensions can differ. They are fixed as $q$ varies. Use ordinary traces of powers without a twist or boundary insertion. Define the positive ratio

$$
 R_{\ell,p}(q)=\frac{\mathrm{tr}(T_{\ell,p}^{q})}
                       {\mathrm{tr}(B_{\ell,p}^{q})}.
$$

1. Interchanging the two equal-step circles leaves the ratio unchanged, $R_{\ell,p}(q)=R_{\ell,q}(p)$.
2. At fixed spatial cube count and duration the only shape dependence of the ratio is $w^{2pq}$ for one positive $w$. Thus if $\ell^2p=j^2r$, then $R_{\ell,p}(q)w^{-2pq}=R_{j,r}(q)w^{-2rq}$.

The second condition is a testable hypothesis. The first alone does not imply it. Arbitrary volume and duration dependence is allowed before the test. The baseline can contain interacting fields. There is no assumption of a tensor product between the candidate and baseline.

### Result

There are two fixed finite lists of positive numbers $\alpha_i,\beta_j$, including multiplicities, such that throughout this family

$$
 \boxed{R_{\ell,p}(q)=w^{2pq}
 \frac{\sum_i\alpha_i^{Vq}}{\sum_j\beta_j^{Vq}}.}
$$

In particular the relative transfer rank is independent of the spatial array,

```math
 \frac{\mathrm{rank}\,T_{\ell,p}}{\mathrm{rank}\,B_{\ell,p}}
 =\frac{\#\{\alpha_i\}}{\#\{\beta_j\}}.
```

For the trivial baseline of one state and weight one, the nonzero spectrum itself must be a fixed list $w^{2p}\alpha_i^V$. The rank need not be one if the common volume factor is left free. This is a spectral conclusion. It imposes no common choice of eigenvectors.

### Proof

Put $A_{\ell,p}=w^{-2p}T_{\ell,p}$ and $F_{\ell,p}(q)=R_{\ell,p}(q)w^{-2pq}$. Write $u=\ell^2p$ and $v=j^2r$. First use the shape condition $F_{\ell,p}(q)=F_{1,u}(q)$. For every positive integer $h$ interchange the circles and compare at equal volume as follows.

$$
 F_{1,u}(h^2v)
 = F_{1,h^2v}(u)
 = F_{h,v}(u)
 = F_{h,u}(v)
 = F_{1,h^2u}(v)
 = F_{1,v}(h^2u).
$$

The steps use only the two stated conditions, at integer durations. Cross multiplication equates the power traces of

$$
 A_{\ell,p}^{v}\otimes B_{j,r}^{u}
 \quad\text{and}\quad
 A_{j,r}^{u}\otimes B_{\ell,p}^{v}
$$

at those powers. Two finite multisets of positive eigenvalues with equal power sums along any unbounded positive sequence coincide. Otherwise remove common terms and divide by the largest remaining base raised to that power. The limit is a nonzero signed multiplicity. Thus for every real $t>0$,

$$
 F_{\ell,p}(tv)=F_{j,r}(tu)
$$

where on noninteger arguments the expressions denote ratios of spectral sums only. Taking $t\downarrow0$ counts nonzero eigenvalues and proves the rank assertion. Fix the reference array $(j,r)$, take $t=q/v$, and let $\alpha_i,\beta_j$ be the nonzero eigenvalues of its $A,B$ raised to the power $1/(6v)$. This proves the formula. For a trivial baseline equality of power sums identifies the spectrum itself by the same largest-term argument.

### A finite witness

An unbounded family was convenient for the proof. To test a known rank increase one can use a finite family. Set $j=2,\ell=1,r=p$ and use $n=3,4,\ldots$. Then

$$
 F_{1,p}(4n)=F_{1,4n}(p)=F_{2,n}(p)=F_{2,p}(n).
$$

After cross multiplication the two matrices to compare are $X=A_{1,p}^{4}\otimes B_{2,p}$ and $Y=A_{2,p}\otimes B_{1,p}^{4}$. If their ranks differ, some $n$ between 3 and $2+\mathrm{rank}(X)+\mathrm{rank}(Y)$ must witness unequal power traces. Otherwise the Vandermonde matrix on the distinct positive eigenvalues, multiplied by the diagonal of their cubes, would annihilate a nonzero multiplicity difference. This is an exact finite upper bound, usually too large for a direct experiment.

The [Lean statement](Seam.lean) **circle_ranks** proves this relative-rank equality for the two meshes of side 1 and 2 at every fixed $p$ from the two comparison hypotheses and the spectral lists of the normalized candidate and baseline. It works directly with lists indexed by finite types and needs no lower spectral bound. Its auxiliary statement **rank_from_powers** proves that as many consecutive matching power sums as the combined list length suffice to give the same rank. The formal proof eliminates one list entry at a time instead of inverting a Vandermonde matrix. The hypotheses that a physical apparatus supplies those spectral lists and those comparison rules are separate.

If all nonzero eigenvalues after a common positive rescaling lie in $[\eta,1]$, a finite precision estimate is also possible. Take $J\ge1$ and put $P(x)=[1-(1-x)^J]^3$. It vanishes at zero and differs from one by at most $3(1-\eta)^J$ on that interval. Only degrees 3 to $3J$ occur and the sum of absolute coefficients is at most $(2^J-1)^3$. For $r_X,r_Y$ the ranks, the rescaled matrices satisfy

$$
 \max_{3\le n\le 3J}|\mathrm{tr}(X^n)-\mathrm{tr}(Y^n)|
 \ \ge\ \frac{|r_X-r_Y|-3(r_X+r_Y)(1-\eta)^J}{(2^J-1)^3}.
$$

This follows by approximating the two ranks with the traces of $P$ and applying the triangle inequality. It concerns raw power sums after a specified scale choice, not relative errors of small ratios. Without a lower spectral bound it gives no finite accuracy guarantee.

### Interpretation and sharpness

If both transfers are strictly positive on their whole finite rooms, rank equals dimension. Independent extra physical labels on a positive density of sites produce a dimension ratio growing with $V$, which contradicts the rank test. At least one premise must fail. For example there can be additional finite-size effects or nonpropagating directions, or the two circles may be physically inequivalent. A leading large-size approximation to a curvature term is entirely compatible with this result.

For a trivial baseline every finite positive list $\alpha_i$ is realizable at the level of these spectra when $w=D$ is an integer. Append to the corner model a single label copied by a local equality constraint across all eight walls of each four-cube. Multiply its local tensor by $\alpha_i$ for label $i$. A connected history has one global label with weight $\alpha_i^{Vq}$. There is one propagating direction per global label. This is a persistent memory of fixed size alongside independent small loops. It saturates the classification without introducing a separate persistent label per square.

## 4. How strict positivity can change the answer

Two deformations isolate different assumptions.

**Keep the local symmetry.** Add $\epsilon S$ to the local four-cube tensor of section 1 with $\epsilon>0$. In $S$ each pair of opposite walls copies all six indices straight across to corresponding positions. This has the same axis and reflection symmetries as the corner tensor. Every term of a layer's expansion selects some cubes for $S$ and the rest for the original corner tensor.

In such a term the indices on the temporal walls of an $S$ cube go straight from bottom to top. At a corner cube the temporal-wall indices turn onto spatial walls. They either meet another corner or pass straight through any intervening $S$ cubes until they meet one. This pairs the remaining boundary indices in identical patterns at the bottom and top, with identical factors. The other wires close internally and give positive scalars. The term is a positive scalar times a tensor product of an identity and a positive outer product. The term with all cubes straight supplies a strictly positive multiple of the full identity. Thus the uninserted transfer is strictly positive for any finite product slice. The spatially local tensor is axis symmetric, although the logarithm of the transfer need not be a local Hamiltonian.

As $\epsilon\downarrow0$, every fixed finite contraction converges to the exact corner answer. For every $\epsilon>0$ the transfer rank is $D^{6V}$. By section 3, if $D>1$ **some** equal-volume comparisons must deviate from a pure curvature ratio. There is no uniform positive lower bound on the deviation on any fixed finite set of tests as the smallest transfer eigenvalue tends to zero.

**Keep the desired shape dependence at fixed duration.** Choose a preferred time direction instead, take uniform weights and replace the transfer by

$$
 T_{M,\epsilon}=D^{E-3V}\bigotimes_{f=1}^{3V}
 \left[Q_f+\epsilon(I-Q_f)\right],\qquad
 Q_f=|\phi\rangle\langle\phi|,\quad 0<\epsilon<1 .
$$

This has a local Hermitian generator made of commuting terms with excitation gap $-\log\epsilon/a$ and the previous scalar energy. Its ground state has exactly $\log D$ of entanglement per severed pair. At fixed $V,q$ every shape ratio still agrees exactly with the curvature count. The full partition sum is

$$
 Z_{M,\epsilon}(q)=D^{q(E-3V)}[1+(D^2-1)\epsilon^q]^{3V}.
$$

This model fails the exchange test. For example take $(\ell,p)=(1,3)$ and $(2,3)$, and durations $4n$ and $n$ respectively. On exchanging the circles these become two equal-volume spatial arrays at duration three. The extra logarithmic difference before exchanging, after removing the curvature factor, is

$$
 54\left[4\log(1+(D^2-1)\epsilon^n)
           -\log(1+(D^2-1)\epsilon^{4n})\right]>0 .
$$

It vanishes after exchange. At $D=2$ and $\epsilon=0.4$ it is about 37.93 for $n=3$ and 0.01087 for $n=12$. The ratio of the propagating dimensions on the original two slices is $4^{162}$. A long time circle can hide the discrepancy.

## 5. Scope and checks

[The script](seam.py) contracts the actual four-dimensional equality wires including an irregular bent surface with both three- and five-corner squares. It tests open and closed layers, exchange of circles and patterns mixing corners and straight wires. Direct two-dimensional matrix contractions check the normalized boundary spectrum and the change from rank one to full rank. The finite-gap example checks the residual in section 4. The tensor construction, full spectral classification over arbitrary meshes and finite-precision estimate remain paper arguments.

This is a finite lattice calculation with a specified local tensor. It does not derive a physical time direction, a Lorentz-invariant continuum, an accessible gauge index or a gravitational coupling. Its immediate use is to test a purported equality of two counts by changing which direction closes the history.
