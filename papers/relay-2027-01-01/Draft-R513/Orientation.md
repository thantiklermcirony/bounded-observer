# Can neighboring quantum comparisons disagree around a cycle?

**Daniel John Murray · Bounded Observer R513 · Written proof for review**

[Guide](README.md) · [Whole network](Network.md) · [Cross-checks](cycles.txt)

**Pair assumptions and proposed tests**

Every interacting pair in the R512 theorem has two equivalent choices of coordinates. Transpose one local system and that pair's sign changes. A site's convention can be shared by all its partners only if signs multiply to $+1$ on every cycle. That graph criterion already appears in [COMPOSITES, sections 4–5](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/COMPOSITES.md). The question here is how an observer could force or test that criterion **without assuming a simultaneous tensor chart for all sites**.

Two sufficient conditions are developed below. The first uses cross-comparisons of records from different edge settings. It has a sharp error threshold. The second uses one traveling qubit and one stationary reference. They address different physical opportunities. Neither is claimed logically minimal over all possible measurement models.

## 1. Three locally produced contrasts per meeting

Consider a finite graph. At each site choose one fixed logical two-level subspace and three labeled Pauli axes $X,Y,Z$. Use the same labels in all the site's edge experiments. A simultaneous proper rotation at the site does not change its orientation. Reflection of the labeling changes every incident edge sign.

For an edge $e=ij$, let $s_e=\pm1$ be its relative transpose choice from the pair theorem. In its own chosen complex quantum coordinates assume a real-linear map

```math
F_e:H_4(\mathbb C)\longrightarrow D,\qquad
t(F_e R)=\mathrm{Tr}\,R,\qquad
G(F_eR,F_eS)=a_e\mathrm{Tr}(RS),\quad a_e>0 .
```

Here $D$ is one finite Euclidean Jordan algebra with positive definite invariant $G(U,V)=t(U\circ V)$. Each $F_e$ must carry positive matrices to the square cone of $D$. This is exactly the part of the pair result needed. It follows when all controlled pair preparations on the chosen corners have the indicated probabilities in a common R510 comparison space. No relation between the edge subspaces, no generation of $D$ by them, no availability of a many-party state, and no control action on a third site is stipulated. **One common comparison space is a substantive assumption.** Arbitrarily supplying separate tables of cross-overlap numbers does not establish it.

For each edge prepare the neutral record $w_e=F_e(I_4/4)$ and form the three contrasts at each endpoint

```math
A_{ie,r}=\frac{\rho^{+}_{ie,r}-\rho^{-}_{ie,r}}2,\qquad r=X,Y,Z.
```

The two physical preparations use a local Pauli eigenstate and the other site's neutral qubit. Transposition negates the $Y$ label. Thus on a chosen endpoint $i$ the contrast is $F_e(\sigma_r\otimes I/4)$ and on $j$ it is $F_e(I\otimes\sigma_r/4)$ with an extra sign $s_e$ for $r=Y$. Either endpoint can carry the transpose choice, with the same conclusions. The differences are taken in data reduction. All four vectors at a site have squared norm $b_e=G(w_e,w_e)=a_e/4$. Put a bar on any of these vectors to divide it by $\sqrt{b_e}$.

Where edges $e,f$ meet at $i$, define the single number
$$
d_i(e,f)=\sum_{r=X,Y,Z}\big(1-G(\bar A_{ie,r},\bar A_{if,r})\big)
-2\big(1-G(\bar w_e,\bar w_f)\big).
$$
It takes four ordinary pair comparisons to obtain a signed cross-term by expanding the two differences, or one randomized comparison with both preparation signs attached. The normalization uses sign means. It does not use raw plus probabilities in place of the pairing.

**Cycle theorem.** Each $d_i$ is nonnegative. If a cycle of length $m$ has sign product $-1$, its incident pairs obey
$$
\boxed{\displaystyle\sum_{i\ {\rm on\ cycle}}d_i\ \ge\ m\big(1-\cos(\pi/m)\big).}
$$
Equality is possible for every $m\ge3$. In particular, agreement of the three normalized contrasts at every meeting forces compatible signs. The bound also suffices with imperfect agreement. Apply a strict upper bound below the threshold on every fundamental cycle of a spanning forest. Then choosing a root convention and propagating it along tree edges makes all signs positive. No missing edge is assigned a sign by this argument. The estimate is conditional on the exact individual edge hypotheses. An empirical application needs simultaneous bounds on the measured quantities and a separate check of those hypotheses.

## 2. Why the inequality holds

### The weighted orientation of one edge

Use the spectral splitting of section 7 of the R512 algebra note with $N=4$. Briefly, orthogonal quantum projectors have orthogonal positive images, hence disjoint Jordan supports. Put $M_e=F_e(I_4)$. Diagonalizing one Hermitian input and polarizing gives
$$
F_e(R)\circ F_e(S)=M_e\circ F_e(R\circ S).
$$
Splitting by distinct positive eigenvalues $\alpha$ of $M_e$ gives $F_e=\sum_\alpha \alpha\phi_\alpha$ on orthogonal corners, with each $\phi_\alpha$ an injective Jordan homomorphism taking the identity to the corner idempotent. Indeed every $F_e(R)$ diagonalizes jointly with $M_e$, and projection onto the corner divided by $\alpha$ gives that homomorphism. No output of a positive eigenvalue can have a nonzero component in an exceptional simple ideal. Such a component would inject $H_4(\mathbb C)$ into an ideal of rank three, impossible for four nonzero orthogonal idempotents.

By the finite Jordan classification we can therefore realize every active simple ideal in complex Hermitian matrices, using real symmetric or quaternionic Hermitian matrices in their usual complex representations when necessary. Use a positive weighted sum of ordinary matrix traces, denoted $\tau$, to realize $G$ on these blocks. This is possible because each ideal's invariant positive pairing is proportional to its spectral trace. Extend to the matrix space with the Hilbert–Schmidt pairing using the same weights. The new operators used in this proof may be absent from the physical record space.

Write $P_e$ for the support of $w_e$. We have
$$
A_{ie,r}=w_e U_{ie,r},\qquad U_{ie,r}^2=P_e .
$$
Indeed $w_e$ on each spectral corner is $(\alpha/4)I$, and $U_{ie,r}$ is the corresponding sum of the images of the signed local Pauli. The three $U$'s are Hermitian, commute with $w_e$, and anticommute pairwise. Signs at opposite endpoints of the same edge commute. To check the last statement, simultaneous spectral decompositions of commuting source projectors are preserved by a Jordan homomorphism since orthogonal idempotents stay orthogonal.

Define
$$
\chi_{ie}=-iU_{ie,X}U_{ie,Y}U_{ie,Z},\qquad h_{ie}=\bar w_e\chi_{ie}.
$$
The first is a Hermitian involution on the support and the second a unit vector for the weighted Hilbert–Schmidt norm. Multiplying the commuting endpoint pairs is the same as taking their Jordan product. In the source,
$$
(X\otimes X)\circ(Y\otimes s_eY)=-s_e Z\otimes Z .
$$
In the target the first two operators commute since both local pairs anticommute. Multiplying by the two $Z$ signs gives $\chi_{ie}\chi_{je}=s_eP_e$. Thus $h_{ie}=s_e h_{je}$. Neither side has to be a scalar orientation. Opposite handed multiplicities are allowed.

### Three contrast differences control one orientation difference

Suppress the common site index. On the rectangular space $`P_e\,\mathrm{Mat}\,P_f`$ in each block, use the three operators
$$
T_r(C)=U_{e,r} C U_{f,r}.
$$
They are self-adjoint involutions on this Hilbert–Schmidt space. They commute because exchanging two distinct signs contributes a minus on both sides. Their product maps $C$ to $\chi_e C\chi_f$. On their joint eigenvectors the elementary inequality
$$
I-T_XT_YT_Z\ \le\ \sum_{r=X,Y,Z}(I-T_r)
$$
is just the fact that an odd number of disagreements implies at least one disagreement.

Take $C=\sqrt{\bar w_e}\sqrt{\bar w_f}$. Cyclicity gives
$$
\langle C,C\rangle=G(\bar w_e,\bar w_f),\quad
\langle C,T_r C\rangle=G(\bar A_{e,r},\bar A_{f,r}),\quad
\langle C,T_XT_YT_Z C\rangle=\tau(h_e h_f).
$$
Substitution yields $1-\tau(h_eh_f)\le d_i(e,f)$. This proves nonnegativity and explains the coefficient $-2$ on the neutral mismatch. The operators of different edges do not have to commute.

### Closing the cycle

Number the edges consecutively around the cycle. At the start of each edge take its $h$ vector multiplied by the product of earlier edge signs. This gives unit vectors $u_0,\ldots,u_m$ with $u_m=-u_0$ for a negative cycle, and $1-\langle u_{j+1},u_j\rangle\le d_{j+1}$ by the exact edge relation. Extend by $u_{j+m}=-u_j$ to a periodic sequence of length $2m$ with mean zero. The discrete Fourier modes of the cyclic squared difference have eigenvalues $4\sin^2(\pi k/(2m))$. The zero mode is absent. Consequently

```math
4\sum_{j=0}^{m-1}(1-\langle u_{j+1},u_j\rangle)
=\sum_{j=0}^{2m-1}\|u_{j+1}-u_j\|^2
\ge 2m\cdot4\sin^2(\pi/(2m)).
```

This proves the stated bound.

## 3. Equality and a countermodel in ordinary complex matrices

Take $m$ site qubits and one extra qubit in a single full complex matrix algebra of matrix size $`D_*=2^{m+1}`$, with ordinary trace. Number the edges $0,\ldots,m-1$ around the ring. Give all of them sign $+1$ except the last, with sign $-1$. On the extra qubit use
$$
H_k=\cos(k\pi/m) Z+\sin(k\pi/m) X,\qquad P_k^\pm=(I\pm H_k)/2 .
$$
For the displayed edge's two qubits and the untouched other sites define

```math
F_k(R)=\frac4{D_*}
\left(R\otimes I_{\rm rest}\otimes P_k^+
+R^{\mathsf T}\otimes I_{\rm rest}\otimes P_k^-\right).
```

The transpose inside this formula is on the whole two-qubit matrix. To prepare a labeled product on edge $k$, first transpose its second input if $s_k=-1$. Each map takes positive matrices to positive matrices, preserves the input trace, and scales the trace pairing by $`4/D_*`$. Each pair supports the full connected complex dynamics. For a unitary $U$ on the two qubits, use $U$ on the plus block and its entrywise conjugate on the minus block. This acts on the edge image by $R\mapsto URU^\dagger$. R510 local sign scales can be chosen $`c_A=c_B=\sqrt{D_*/4}`$ to match these factorized pairings.

All edge neutrals are $`I/D_*`$. A site's $X,Z$ contrasts are independent of the selected edge. Its $Y$ contrast is $`Y_i\otimes H_k/D_*`$ on the first endpoint and $`s_kY_j\otimes H_k/D_*`$ on the second, with identities on the untouched site factors. At each meeting the normalized $Y$ cross-pairing is $\cos(\pi/m)$, including the last-to-first meeting because of the minus sign. Thus every $d_i=1-\cos(\pi/m)$, attaining equality.

All pair experiments can succeed in a simple ambient complex algebra with the same neutrals and the same two axes everywhere, while the ring has negative sign product. The third axis depends on which interaction is being used. A single site acted on independently of its partner has not been identified. In long rings the discrepancy at each meeting can be arbitrarily small. A common neutral check or agreement on two axes alone cannot suffice in this model.

As a numerical check, direct complex matrices for $m=3,4,5,6$ give total costs $1.5$, $1.1715728753$, $0.9549150281$ and $0.8038475773$, respectively. These are synthetic equality cases. A further 64 random pairs of weighted Pauli triples in six complex dimensions, with unequal neutral records, satisfied the single-meeting inequality to tolerance $10^{-12}$.

With no cross-comparison assumption even a direct sum of ordinary two-party charts works. Use one sector for each edge, fix its sign independently, and prohibit coherent transfer between sectors. The shared one-site marginal tables agree in their own labels. A switch of context can erase its input and freshly prepare the next sector. This is compatible with the open rings of the earlier project notes.

## 4. Alternative test using a single traveling qubit

The following route needs no ambient comparison algebra for all edges. It requires operations that can actually be composed. The pair theorem supplies a swap on the two logical qubits in the chosen coordinates, in closure. On a labeled product with a blank receiving qubit, discarding the sender after the swap gives the identity on the traveling Bloch vector for $s=+1$ and reflection $J=\mathrm{diag}(1,-1,1)$ for $s=-1$. This follows by undoing the local transpose choices before and after the swap. Calibrated proper local rotations can be undone. **A pair's transpose convention by itself does not supply a physical transpose channel on a globally fixed system.**

Suppose these labeled transfers compose on a closed route as their calibrated single-wire maps, with any necessary handoff explicitly included. At the starting site, prepare a Bell pair $\Phi^+=(|00\rangle+|11\rangle)/\sqrt2$, leave one qubit there, and send the other around the route. Require just that the measurements on the return agree with the linear extension of the route on this reference preparation and that the singlet test is valid. Full complete positivity of a channel on every possible extension is stronger than this assumption.

For a trace-preserving qubit route with affine Bloch action $r\mapsto Mr+c$, the predicted singlet probability is
$$
p_-=\frac{1-M_{xx}+M_{yy}-M_{zz}}4=\frac{1-\mathrm{tr}(JM)}4.
$$
Expand $\Phi^+$ in Pauli products with correlations $(1,-1,1)$ and the singlet projector with correlations $(-1,-1,-1)$. The translation drops out since the untouched reference is maximally mixed. An ideal negative cycle gives $M=J$ and the impossible value $-1/2$. Thus any family of such reference-compatible routes spanning the cycle space forces compatible signs. A single undecorated input qubit has no comparable power because transpose is positive on that input alone.

Here a second test uses just the six labeled inputs along positive and negative Pauli axes. Call $f$ their average probability of being read in the state predicted by transposition after the route. For the same affine map,
$$
f=\frac12+\frac{\mathrm{tr}(JM)}6,\qquad p_-=1-\frac32 f .
$$
Reference compatibility implies $f\le2/3$. A higher six-state score by itself challenges the joint assumptions about labels, composition and the reference. It does not demonstrate a physical antiunitary gate. The $2/3$ bound is the familiar optimal approximation of transpose, with prior work by [Buscemi, D'Ariano, Perinotti and Sacchi](https://arxiv.org/abs/quant-ph/0304175) and [Kalev and Bae](https://arxiv.org/abs/1303.3096).

### Noise gives two distinct criteria

Suppose each handoff acts as its signed map times a known visibility $0\le v_e\le1$. Assume the handoff rule really composes along the route. For a negative cycle put $v=\prod_e v_e$. Then $M=vJ$ and $p_-=(1-3v)/4$. Hence $v\le1/3$ is necessary and sufficient for the *closed map* to be completely positive. At equality the map is the uniform mixture of the three conjugations by $I,X,Z$. Smaller visibilities follow by mixing in complete depolarization. Positive cycles give ordinary depolarization and cause no obstruction. Thus a single noisy handoff can hide a negative sign even when the final reference is trustworthy.

By contrast, a choice of site conventions in which *each edge separately* is a completely positive qubit map exists exactly when the subgraph of edges with $v_e>1/3$ has no negative cycle. The stronger edges must all be assigned positive sign, and the weaker edges admit either assignment. This is more restrictive than testing the complete loops. For a negative triangle with $v_e=3/5$ on every edge, the negative round trip has visibility $27/125<1/3$, yet no site convention makes all three handoffs completely positive. This is a family of chart maps and admissible closed maps. It is not a common physical implementation of all three as quantum channels with freely retained external references.

## 5. What this adds to the project's existing arguments

* [COMPOSITES](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/COMPOSITES.md) already gives the sign convention, the cycle criterion and twisted open charts. [The closed kernel](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/THE_CLOSED_KERNEL.md) and its [tensor proof](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Tensor.lean) treat joint records under additional common-algebra and spanning conditions. The bound here uses common pairings and local contrast matches while allowing additional observable directions outside every pair's product span.
* [CAUSAL_ATLAS](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/CAUSAL_ATLAS.md) distinguishes channels with and without a transpose convention. A signed coordinate overlap, a physical transport and an extension compatible with a retained reference are different claims. The relay test states exactly where the last one becomes restrictive. The existence of contradictory signs in charts alone gives no transport experiment.
* R501's local sign construction in Motion.md uses $-iXYZ$ and allows opposite handed copies. Its Forward.md warns that averaged handedness can vanish. The present proof compares the full weighted orientation vectors by a bound on three observable contrasts. It does not divide by average handedness or assume a scalar handedness in hidden multiplicity spaces.
* R503's Shared.md and Products.md obtain a common imaginary unit from strong joint access conditions for real star algebras. Its Record.md and Reference.md explain how orientation information depends on available comparisons. Here the pair theorem is an input. The contribution is a quantitative sufficiency test for **compatibility across pairs**, and explicit counterexamples when only individual pair tables are available.

No physical loop has been measured. These are conditional mathematical predictions about how far the same three local labels can be trusted when a pair's partner changes.
