# When motion certifies the measurement algebra

**Daniel John Murray · Bounded Observer · R391 · Mathematical draft for review**

[Rank certificates](rigidity.py) · [Output](rigidity.txt) · [Reconstruction](Parts.md) · [Bounded waits](Window.md)

One assumption in the reconstruction can be removed for a large class of motions. Suppose a device can scramble hidden memory after each answer. It need not perform the ideal Lüders update. Under a condition on the source, **the motion can force the Pauli algebra and every observable consequence of that update**.

The size of the device and a tensor product of sites remain unspecified. The result concerns exactly matching probability tables. The generic statement below concerns coefficients in a specified Hamiltonian family. It is not a probability estimate about nature.

## 1. What changes

Use a fixed finite system, a fixed Hamiltonian during waits and binary quantum instruments with no additional persistent memory outside the system. An instrument is a pair of completely positive maps summing to a trace-preserving map. Require

* immediate repeatability on the test state,
* a common faithful calibration state $\rho$ restored **on average** by each individual unread instrument, including on hidden degrees of freedom.

For example arbitrary unital unread operations meet the second condition with the maximally mixed source. The condition is physical. Identical visible marginals alone cannot certify it.

Find a grouping of the labels into $n$ triples. For distinct groups require zero outer disagreement in every $A,B,A$ test. Measure the full two-word table $K$ as in [Parts](Parts.md), using at most one label from each group in each word. Require $K(0)=I$ and that on a nontrivial interval starting at zero it equals the visible Pauli table $e^{tL}$ of a candidate $L=i[h,\cdot]$ in some chosen outcome conventions. [Window](Window.md) gives equivalent population checks, including a separate check on the proposed generator. One can search the finite groupings and conventions. Under success, the within-group disagreements are automatically one half, so the groups are also readable from those tests.

**Claim.** If the rank test of section 3 passes, the three signs on each group pairwise anticommute, even with this wider class of updates. The tensor and common-orientation conclusions of [Parts](Parts.md) follow. All sign histories on the calibration state have the visible predictions, including adaptive ones. For $n\ge 1$, the rank test passes for generic $h$ on **any connected graph** with independently variable one-site fields and two-site coefficients. The model permits arbitrary real coefficients for the three Pauli axes and the nine products on each allowed edge.

## 2. Turning measured histories into operator equalities

Write $E_s$ for the effects of a probe and $\rho_s$ for the state after outcome $s$, including its probability. Repeatability puts the range of $\rho_s$ inside the eigenvalue-one space of $E_s$. The ranges for opposite outcomes are orthogonal. Since $\rho_++\rho_-=\rho>0$, they span the space, so the effects are complementary projections $P_s$. Also $\rho_s=P_s\rho=\rho P_s$. Each Kraus operator of branch $s$ is supported on both sides by $P_s$, using the effect on the input side and faithfulness on the output side.

Zero outer disagreement for $A,B,A$ now implies that every Kraus operator of $B$ preserves both eigenspaces of $A$. Indeed the first outcome fills its whole eigenspace with a faithful conditional state. Every wrong return probability is a sum of nonnegative terms. Thus across groups all signs commute and each update respects every sign of the other groups. Within a group no relative algebra has yet been assumed.

Products $F_p$ of signs from distinct groups are Hermitian involutions. A sequence of first-word outcomes leaves $\rho$ times the product of its projections, by the preceding commutations. The final word effects also multiply. Hence

$$
K_{pq}(t)=\langle F_p,U_t F_q\rangle_\rho,\qquad U_t Q=e^{itH}Qe^{-itH}.
$$

$K(0)=I$ makes $J:P_p\mapsto F_p$ an isometry on the real Hermitian basis. Since $U_tF_q$ has unit norm, equality to an orthogonal coefficient table leaves zero squared projection error. Thus $U_tJ=Je^{tL}$ and differentiation gives $i[H,Jx]=JLx$. Extend $J$ complex linearly. No operator product rule for $J$ was assumed.

## 3. A rank test on the fitted generator alone

Let $M_n$ here mean the full matrix algebra on $n$ qubits, of vector dimension $m=4^n$. Use the ordered-pair space $W_n=M_n\otimes M_n$. For an ordered pair $P,Q$ of Pauli words form a raw label on each site. Delete identities, cancel two equal letters, and retain the order of two unequal nonidentity letters. This leaves ten possibilities per site. Let $R_n$ be the span of differences of basis pairs with identical raw strings. Equivalently it is the kernel of the map to the formal basis of $10^n$ raw strings.

Set

```math
D=L\otimes 1+1\otimes L,\quad
N_n(h)=\mathrm{span}_{j\ge 0}D^j R_n,\qquad
\mu_n(P\otimes Q)=(PQ,QP).
```

The actual map $P\otimes Q\mapsto J(P)J(Q)$ kills $R_n$ by the static relations already proved. It intertwines $D$ with $i[H,\cdot]$ by the product rule. It therefore kills $N_n(h)$. The same reasoning for ordinary and reversed multiplication gives $N_n(h)\subseteq\ker\mu_n$. The image of $\mu_n$ consists of pairs with equal trace. Indeed $(P,P)$ is obtained using the identity as one input, and differences span the traceless matrices by commutators. Thus the test is

$$
\boxed{\dim N_n(h)=m^2-2m+1.}
$$

Iterate until there is no increase. On passing, **every** relation shared by the two multiplication orders holds for the actual pair products. For distinct labels $A,B$ on one site, the formal sum $A\otimes B+B\otimes A$ lies in $\ker\mu_n$. Hence the true signs anticommute. This settles the algebra required in [Parts](Parts.md). The common state commutes with the signs, so already has the required form $I/2^n\otimes\omega$. The earlier projection and hidden-sign proof applies.

For the update, consider any measured sign $S$ and any word. Its factors on other groups commute with every Kraus operator. The local letter is either the identity, $S$, or anticommutes with $S$. In the last case its compression to either outcome space vanishes. In all three cases the adjoint outcome map on the word acts exactly as $Q\mapsto P_s Q P_s$. This stays within the word span. So do all waits. Working back from the final identity computes every branch probability, including when hidden memory changes on the branch. This certifies the visible action only.

## 4. Small exact calculations

[The script](rigidity.py) uses the generator divided by two, which leaves the span unchanged. The matrices below have integer entries. Elimination modulo 101 gives lower bounds on rational rank by nonvanishing minors. Independent dimension bounds give equality. These are finite calculations, separate from the Lean results.

1. On one site $X+2Y+3Z$ gives rank **9** through the second derivative in dimension 16.
2. On two sites let $h=XX+2YY+3ZZ+XI+2IY+3ZI+2IX+IZ$. The 156 raw relations and their first derivatives give rank **225** in dimension 256, the required maximum.
3. For an old site $a$ and an added site $b$ use just $v=XX+2YY+3ZZ$. Rearrange the two input copies so that $W_2=W_1^{(a)}\otimes W_1^{(b)}$. On the first factor apply $\mu_1$ and on the second keep raw labels. The projection thus has target dimension $7\cdot10=70$. Apply the derivative for $v$ to $W_1^{(a)}\otimes R_1^{(b)}$ first, then project. The 96 rows have rank **39**. This is the full kernel of the remaining multiplication map from those 70 coordinates onto the 31-dimensional image of $\mu_2$.

For the last calculation the code stores a commuting old product and an anticommuting old product in separate slots for each nonidentity word. These encode $(P,P)$ and $(iP,-iP)$ up to real signs. Only one slot is needed for the identity. They are a basis of the equal-trace pairs over the complex numbers. The site being added still uses all ten raw labels.

For contrast the two-site isotropic $XX+YY+ZZ$ alone gives exact rational ranks 156, 206, 206. Equality at consecutive stages stops the iteration. Failure of this sufficient test does not imply failure of the algebra in a particular device.

## 5. Propagation through any connected graph

Here generic means outside the zero set of a nonzero real polynomial in the allowed coefficients. All ranks can be tested on finitely many powers by dimension. It suffices to show the existence of one full minor, even with some couplings set to zero. Grow a spanning tree one vertex at a time. The first calculation starts the induction.

**An auxiliary spanning fact.** On a connected old graph of $k$ sites fix the site $a$ which will receive the new edge. For generic old $h_0$, the span of the iterates of $L_0=i[h_0,\cdot]$ on all words nonidentity at $a$ is the entire traceless matrix space. To see it, choose
$`h_0=\sum_e J_e(XX+YY)_e`$
with nonzero pairwise distinct absolute strengths. The orthogonal complement inside the traceless space would be invariant since $L_0$ is skew-adjoint. Every element $B$ of it is identity on $a$, meaning that site factors out. Since $[h_0,B]$ also has that property, the coefficients of $X_a,Y_a$ require $B$ to commute with both weighted neighbour sums $\sum_j J_{aj} X_j$ and $\sum_j J_{aj} Y_j$. Their commutator supplies $\sum_j J_{aj}^2 Z_j$ up to a scalar. Repeated commutation supplies the odd powers of the weights for both transverse axes. Vandermonde inversion in the distinct squares gives each $X_j,Y_j$ separately. Thus every such $B$ is identity on each neighbour as well. Repeat at each newly exposed site. Connectivity leaves only scalars, hence zero in the traceless space. This proves the auxiliary rank condition at one choice and therefore generically. A one-vertex graph needs no propagation.

Choose $h_0$ satisfying both this condition and the old induction hypothesis. The product of their nonzero minor polynomials is nonzero, so the two requirements can be met together.

**Add a weak edge.** Write $h=h_0+\epsilon v_{ab}$ with $v$ from the third calculation and $D=D_0+\epsilon D_1$ on ordered pairs. Consider all limits at $\epsilon=0$ of rows in $N_{k+1}(h)$ obtained by finite linear combinations with rational dependence on $\epsilon$ and finite limits. This limiting span is invariant under $D_0$. Any independent list of limits gives at least that rank at sufficiently small nonzero $\epsilon$ by continuity of a minor.

The span contains
$$
N_k(h_0)\otimes W_1+W_k\otimes R_1,
$$
by applying powers at zero to the old and new static relations. It also contains
$D_1(W_k\otimes R_1)$.
Indeed $D_0$ takes that static subspace into itself, so subtract its contribution from the derivative at $\epsilon$ and divide by $\epsilon$. No derivative of an experimental control is required. This is an existence argument for a minor.

**What remains in the quotient?** Divide out the displayed sum. By induction the remaining space is $\mathrm{im}(\mu_k)\otimes B$, with $B$ the ten-dimensional raw space on $b$. On $B$ let $m_+,m_-$ be multiplication in ordinary and reversed order. Each has rank four. The joint map has rank seven. The remaining kernel of $\mu_{k+1}$ thus splits as follows.

* For the old identity the two orders have one common coefficient. Its required kernel is $\ker(m_+,m_-)$ of dimension three.
* For each traceless old Pauli output the two ordered products have independent coordinates over the complex numbers. Their kernels are $\ker m_+$ and $\ker m_-$ separately, six dimensions each.

The third calculation gives exactly the identity block and all twelve required directions per old Pauli on $a$ alone, since $3+3\cdot12=39$. Multiply the **first old input** of every relation used there by an arbitrary Pauli word on the other $k-1$ old sites. This commutes with the new edge and the two anchor inputs. Thus it multiplies both old ordered outputs by that word. It gives all twelve directions for every old word nonidentity at $a$. Finally $D_0$ descends in this quotient to $L_0$ on each old output coordinate, acting trivially on $B$. The auxiliary spanning fact supplies the missing traceless outputs in both orders. This exhausts the kernel and completes the induction.

The graph in this argument describes the support of the candidate coefficients. It was not assigned as the actual device layout. A connected model with every edge restricted to the same isotropic coupling is a different parameter family. The generic result for unrestricted coefficients says nothing automatic about it.

## 6. What might fake the experiment?

Without a condition on the unread state, even an arbitrarily long experiment on one moving qubit can be imitated by three commuting sharp probes with nonideal updates. Start three qubits maximally mixed. Evolve each by the candidate one-qubit Hamiltonian. Read $X$ on the first, $Y$ on the second, $Z$ on the third. After each answer prepare **all three** in the corresponding known eigenstate of the chosen axis with that sign. This measure-and-prepare operation is repeatable. Given the last answer every next probability, at every delay, is the target one, so the whole history matches. The three projectors commute. The unread operation changes the common mixed state by creating correlations. It copies a classical label and never copies an unknown quantum state.

A different route to the source condition is available for unital unread maps. Mix them with positive weights and a continuous range of unitary waits with positive density. Cesàro averages of the iterated mixture converge in finite dimension to a stationary state. Indeed the map is a Hilbert–Schmidt contraction by the Schwarz inequality and trace preservation, and only the fixed subspace survives averaging. A fixed state commutes with every Kraus operator of the mixture. Expand the sum of squared commutator norms, using trace preservation and unitality, to obtain twice its squared norm minus twice its overlap with its image, hence zero. The continuous waits obey the same conclusion by continuity. The state is therefore preserved by each unread operation, and its support reduces them and the Hamiltonian. Restrict there for faithfulness. This limiting preparation has no dimension-independent convergence guarantee here.

## 7. A finite test against commuting devices

Keep the source, repeatability, cross-group and $K(0)$ conditions exact. The dynamical match can now be imperfect. Here is a particularly simple witness. Suppose the candidate predicts that some measured word evolves to $(X+Z)/\sqrt2$ on one site. Use the two measured correlations at that one wait and put

$$
s=(K_{Xq}+K_{Zq})/\sqrt2.
$$

**Commuting actual $X,Z$ imply $s\le1/\sqrt2$**. Indeed on the common eigenspaces their sum vanishes where they disagree and has absolute value two where they agree. Orthogonality at zero gives probability one half of agreement. The evolved word is a Hermitian contraction and $\rho$ commutes with both signs. The ideal response is one. The time need not be known if both trials draw the same independent distribution of delays. The witness tests the two devices actually used. Its premise does not require the proposed generator to be correct.

**Drop the exact orthogonality calibration for this decision.** With only repeatability and a common faithful unread-invariant state, the same argument gives

$
 K_{Xq}(t)+K_{Zq}(t)-K_{XZ}(0)\le 1.
$

The probability of agreement under commutation is now $(1+K_{XZ}(0))/2$. This has the familiar three-correlation form of a [Leggett–Garg inequality](https://arxiv.org/abs/1605.09241). The null here uses the specified state and commuting initial signs. The last read may be incompatible with them.

Choose one of those three schedules uniformly and independently on every fresh trial. Use the product of the recorded signs, negating it only for the third schedule. The probability of a positive score is at most $2/3$ under the commuting explanation. The ideal orthogonal alternative gives $1/2+\sqrt2/6$. With 1,200 independent identically prepared trials, flag incompatibility at **841 or more** positives. The exact binomial false-flag probability is below 0.623% and the ideal miss probability is below 0.308%. [Exact rational sums](trial.py) · [Results](trial.txt). For the second bound the code lowers the ideal probability to 0.7357. The calculation compares those two specified cases. Other disturbances can also change the score. Neither an observation in nature nor a test of the entire programme is claimed.

For example a single freely evolving qubit with $h=Y/2$ and $q=Z$ reaches $(X+Z)/\sqrt2$ at $7\pi/4$ in the Heisenberg convention. The one-letter witness needs no general rank test. Restore exact orthogonality. Writing $B=(X+Z)/\sqrt2$ and $A=U_t F_q$ gives $`\|B-A\|_\rho^2=2(1-s)`$. Split $B^2-A^2=(B-A)B+A(B-A)$. Since $B$ commutes with $\rho$ and has operator norm at most $\sqrt2$,

```math
\|\{X,Z\}\|_\rho\le2(1+\sqrt2)\sqrt{2(1-s)}.
```

## 8. Quantitative transfer on the full rank test

Let $O(t)=e^{tL}$ on the word space, $Q_t=O(t)\otimes O(t)$, $P_R$ the orthogonal projector onto $R_n$ in the ordered-pair basis, and let $\mathcal M$ send $p\otimes q$ to $F_p F_q$. Form the positive matrix

$$
\Gamma=\mathbb E_t Q_t P_R Q_t^\dagger .
$$

For any positive interval with a full-support delay law its range is $N_n(h)$. A vector in the kernel is orthogonal to every transported relation by positivity and continuity. Differentiating at zero for a window starting there, or using analyticity, gives every iterate and conversely. A **finite** selection of times can also span the same range, since the dimension is finite. Check the rank for the chosen times. The conclusion below concerns the algebra, not identification of the full evolution from a time grid.

Take the score $S$ of [Window](Window.md) using that same distribution. Write $B_p=JO(t)e_p$, $A_p=U_t F_p$ and $E_p=B_p-A_p$. Every transported true product $A_p A_q$ respects the raw relations. Therefore the squared Hilbert–Schmidt norm of $\mathcal M Q_tP_R$, with output norm weighted by $\rho$, is at most

```math
\sum_{p,q}\|B_p B_q-A_p A_q\|_\rho^2
\le 2\sum_{p,q}(\|E_p B_q\|_\rho^2+\|A_p E_q\|_\rho^2)
=4m\sum_p\|E_p\|_\rho^2 .
```

The last identity uses $[B_q,\rho]=0$, $\sum_q B_q^2=mI$ by orthogonality of $O$, and unitarity of $A_p$. Averaging gives $`\|\mathcal M\Gamma^{1/2}\|_{\mathrm{HS}}^2\le8m^2(1-S)`$. For any target relation $z$ in the range,

```math
\|\mathcal M z\|_\rho^2\le 8m^2(1-S)\langle z,\Gamma^+ z\rangle,
```

where the plus denotes the Moore–Penrose inverse. This includes each local anticommutator when the rank criterion holds. A small eigenvalue can make the estimate weak. This gives a way to compare proposed wait schedules without assuming the hidden dimension. The estimate does not control a rare sector uniformly or turn an approximate algebra into a nearby exact device.

## 9. What has been proved?

Under the stated preparation and wait hypotheses, motion can certify an operational algebra even when the hidden update is unknown. The rank criterion is sufficient. Its generic proof allows both arbitrary fields and arbitrary bond matrices. The calculation uses exact record probabilities and can be ill-conditioned close to the exceptional set. We have not bounded robustness to errors in the instrument assumptions. Nor does the argument derive a particular Hamiltonian, explain the source of calibration or produce a spatial metric.
