# Recovering qubit sites from one commuting contact

**R367 · Conditional algebraic reconstruction · Exact data · Written proof**

Suppose the available boundary reconstruction supplies a faithful concrete or abstract unital complex operator algebra, a Hermitian contact $A$, and the hidden derivation $\delta(B)=i[H,B]$ on the reconstructed algebra. Assume every candidate physical implementation is a finite tensor product of qubits, with $H$ a sum of terms supported on at most two sites. The boundary contact is a sum of one-site terms plus a scalar. All statements below hold in every realization satisfying those assumptions, including representations with extra hidden multiplicity. The algebraic reconstruction itself is an input here.

A single commuting contact can specify the entire exposed set of qubit algebras. Three tests suffice for the four-or-more-site construction.

1. The spectrum of the contact admits the count and axis test below.
2. The two-site transverse terms generate all pair transitions between the selected sites, as checked below.
3. A term flips one selected site with a nonzero coefficient depending on the diagonal sign at another selected site.

There is no requirement of a known hidden dimension, distinct hidden energies, product hidden state, nonzero bare field, or a noncommuting second boundary contact. Section 5 covers a three-site version. Section 6 gives counterexamples to stronger universal claims.

## 1. The one-site Lie criterion survives scrutiny

For sums of one-site Hermitian matrices with the Hermitian Lie bracket $i[B,D]$, the traceless part embeds in the direct sum of the local qubit Lie algebras. A simple three-dimensional ideal projects to each site by either zero or an isomorphism. Every nonzero element therefore has a nonzero one-site summand at each site on which the ideal acts. Simple ideals have no scalar component because they equal their derived algebra.

For $Q=\sum_j Q_j$ with traceless one-site summands,

```math
Q^2=\Big(\sum_j\|Q_j\|_{\rm op}^2\Big) I+
2\sum_{j<k} Q_jQ_k .
```

The pair terms occupy disjoint Pauli support spaces, so a nonzero $Q$ has scalar square exactly when it occupies a single site. Hence a simple qubit ideal containing such an element is precisely a physical site. This argument requires a certified one-site-sum ambient space. Including arbitrary commutators with $H$ in that space without a new justification would allow encoded sites.

## 2. Infer individual axes using the spectrum alone

Subtract the midpoint of the extremal eigenvalues of $A$. In any physical realization the result has the form $A=\sum_{i=1}^m c_i Z_i$, where $c_i>0$ and $Z_i$ are traceless single-qubit Hermitian unitaries. Sites with no contact are omitted. The midpoint removes the scalar because the joint spectrum of the independent site signs is symmetric. Use the **set** of spectral points, without state-dependent multiplicities, and define

```math
M=\max\mathrm{spec}\, A,\qquad
D=\{(M-\lambda)/2:\lambda\in\mathrm{spec}\, A\}.
```

This is the set of all subset sums of the positive weights. Call a positive element of $D$ an atom if it is not the sum of any two positive elements of $D$, allowing the summands to coincide. Every atom must be a physical weight, since a representation using two or more weights can be split.

If the sum of the **distinct** atoms is $M$, each occurs once and there are no other positive weights. If in addition all their subset sums are distinct, each spectral point specifies its negative signs uniquely. For each weight $c_j$, sum the spectral projectors with sign $+$ and subtract those with sign $-$ to obtain the actual $Z_j$. Faithfulness guarantees that all spectral points are present. This is a sufficient finite test. A collision or failed sum test by itself proves no impossibility.

For instance $8,10,11,12$ pass both tests. In contrast $1,2$ and $1,1,1$ give the same set of spectral points. Counting the points alone can misidentify the register.

## 3. Extract transitions without knowing the matrix of the hidden generator

For a subset $T$ of the identified sites put $Z_T=\prod_{j\in T} Z_j$. For a **nonempty** flip set $S$, recover

```math
B_S=2^{-m}\sum_T (-1)^{|S\cap T|} Z_T H Z_T
=-i\,2^{-m}\sum_T (-1)^{|S\cap T|}Z_T\delta(Z_T).
```

The unknown constant copy of $H$ cancels. Each term retained by this Fourier projection anticommutes with exactly the listed axes and commutes with all the other identified axes. The two-site assumption has two consequences.

* $`B_{\{j,k\}}`$ is purely transverse at $j,k$ and is identity everywhere else.
* $`B_{\{j\}}=R_j+\sum_{k\ne j} Q_{jk}Z_k`$, where $Q_{jk}$ is a traceless transverse one-site matrix at $j$. Here $R_j$ acts on $j$ and possibly unmarked sites, with identity at every other marked site.

Write $P_j^\pm=(I\pm Z_j)/2$. Sandwiching $`B_{\{j,k\}}`$ between $P_j^sP_k^t$ and $P_j^{-s}P_k^{-t}$ gives a scalar multiple of the ladder product $\sigma_j^s\sigma_k^t$ for $`s,t\in\{+,-\}`$. The notation refers to any physical choice of phases for the ladder operators. A nonzero observed product can be normalized using its adjoint times itself, which is a positive scalar times its known source projector. The residual phase is irrelevant.

We need all four ladder products, up to scalar, for each pair used below. A connected graph of pairs with both the exchange and joint-flip channels suffices. Indeed, opposite ladder signs at a shared site give

```math
\{\sigma_j^s\sigma_k^t,\sigma_k^{-t}\sigma_\ell^u\}
=\sigma_j^s\sigma_\ell^u
```

by the anticommutator. This constructs products between endpoints of any simple path. More generally one can just close the list of available channels under this operation and check the result. For any such pair $k,\ell$ sum four normalized transitions with disjoint sources and targets to obtain a unitary $V_{k\ell}$ that reverses $Z_k,Z_\ell$ and acts only there.

## 4. A single-site seed from four or more marked axes

Fix a site $j$, and choose three other distinct marked sites $k,\ell,p$. For any pair away from $j$ define

```math
D_{k\ell}^{(j)}
=\tfrac12(B_{\{j\}}-V_{k\ell} B_{\{j\}} V_{k\ell}^\dagger)
=Q_{jk}Z_k+Q_{j\ell}Z_\ell .
```

All contributions from unmarked sites and the bare one-site field cancel. The quantity

$$
Q_{jk}=\tfrac12
(D_{k\ell}^{(j)}+D_{kp}^{(j)}-D_{\ell p}^{(j)})Z_k
$$

is therefore a genuine one-site transverse field in **every** compatible physical implementation. A single nonzero instance, with $Z_j$, generates the complete site algebra. Nonvanishing is an intrinsic test.

To propagate, a known ladder operator at $j$ anticommuted with a pair ladder product carrying the opposite sign at $j$ leaves the single ladder at the other endpoint up to a nonzero scalar. Its adjoint and diagonal axis complete that site's matrix algebra. Once there is a seed the propagation step needs just **one** nonzero pair channel per edge, with its adjoint. Connectivity carries it to all marked sites. Thus only the triangle used for a seed needs the full two-channel constructions above.

## 5. Three marked sites and an unknown extra register

Suppose $m=3$ and all pair channels can be synthesized. For each $j$ denote the other sites by $k,\ell$. Averaging $`B_{\{j\}}`$ with its $V_{k\ell}$ conjugate gives $R_j$, and their half difference gives the visible-only odd operator $D_{k\ell}^{(j)}$. Assume some such difference is nonzero and some $R_i$ is nonzero, possibly at a different site. These two tests suffice even if $R_i$ involves unmarked sites.

To verify this claim, write $\Pi_z$ for the product of marked sign projectors for a sign string $z$. In any physical model there is a basis in which $\Pi_z=|z\rangle\langle z|\otimes I_{\rm rest}$. Projecting the nonzero odd difference between suitable strings gives one transition between opposite parities that is scalar on the rest. The pair channels projected between strings give all two-bit transitions, connecting all strings of each parity. Products and adjoints now give every marked matrix unit tensored with identity, **individually up to a phase**. Normalization uses the source projector as before. These phases need not describe a product basis.

For the selected $i$ write strings as $(\pm,z)$ separating its sign. Obtain normalized transitions $U_z=w_z|+,z\rangle\langle-,z|\otimes I$ with $|w_z|=1$. Since $R_i$ is identity on the other marked sites,

$$
P_i^+ R_i P_i^-=\sum_z |+,z\rangle\langle-,z|\otimes K
$$

for the same nonzero matrix $K$ on the unmarked register. Hence $U_z^\dagger R_i P_i^-$ has block $\bar w_z K$ on $(-,z)$ and zero elsewhere. Transport each block to a reference $(-,z_0)$ by conjugating with its available normalized matrix unit. The unknown transport phase cancels. The transported matrix is the unique scalar multiple $\lambda_z=\bar w_z/\bar w_{z_0}$ of the nonzero reference block. These scalar ratios are computable in the abstract algebra. Now $\sum_z\lambda_z U_z$ is an actual ladder at $i$ up to one common phase. Propagate from it as in Section 4.

If an independent assumption certifies that there are no unmarked sites, a nonzero $R_i$ alone already suffices here. The dimension of an abstract matrix algebra cannot by itself certify absence of unmarked multiplicity.

## 6. Why the failed tests cannot simply be skipped

**Full generated algebra can still conceal a different graph.** On two hidden qubits let the only boundary contact be $A=Z_1+\sqrt2 Z_2$ and take $H=X_1+X_2$. Conjugating by controlled-$`Z`$ gives the same $A$ and $H'=X_1 Z_2+Z_1 X_2$. One hidden interaction graph has no edge and the other has an edge, so no site permutation or product basis change relates the models. Every boundary intervention sequence agrees for a maximally mixed hidden state by hidden conjugacy. Yet the observed algebra is full: $\delta(A)$ gives the weighted $Y$ sum, and applying $[A,[A,\cdot]]$ to it multiplies its two terms by distinct values $4,8$. Separating them and commuting with $A$ gives the local Pauli algebras in the first model and their encoded conjugates in the second.

**The three-site odd-term test has a real obstruction.** For three marked sites put $P=Z_1Z_2Z_3$. Conjugation by $\exp(i\theta P)$ fixes every diagonal and double-flip term. A mixed single-flip term such as $X_1Z_2$ transforms to $\cos(2\theta)X_1Z_2-\sin(2\theta)Y_1Z_3$, still pairwise. When all $R_i$ vanish, this example permits an entangling phase change while preserving the assumptions. Adding a bare transverse field would generally introduce a forbidden three-site term under the same conjugation.

**Extra multiplicity matters.** With only bare transverse fields and double-flip terms at the marked sites, append a spectator qubit $s$. Conjugate by the product of controlled-$`Z`$ gates from every marked site to $s$. Each bare $X_j$ becomes $X_j Z_s$, each transverse pair stays fixed, and the commuting contact stays fixed. Both descriptions are pairwise and have identical boundary records in the tracial state. Thus a seemingly complete marked algebra can coexist with an unidentified spectator.

These reconstructions identify actual local matrix algebras under the stated locality and accessibility premises. They do not certify those premises, eliminate possible inaccessible factors, or give a finite-noise stability theorem.

[Matrix checks](commuting.py) · [Output](commuting.txt)
