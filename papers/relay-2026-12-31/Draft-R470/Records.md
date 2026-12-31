# Counting the directions from the return

**Daniel John Murray · The Bounded Observer · R470 · 31 December 2026 · Mathematical study for review**

[Short account](../Where-we-stand-R470.md) · [Finite errors](Errors.md) · [An independent route by optimization](Selection.md) · [Realizing the cones](Cones.md)

## Start without three directions or a spin basis

Consider a finite-dimensional complex input of dimension $d$ and a finite list of $n$ independently controllable exchanges. Let the outcome called return use the same launch and readout subspace. More precisely, there is a fixed isometry $V$ from the input into a finite set of rails. The one operation between launch and readout is a diagonal layer. Each rail is parked with a minus sign or carries one of the phases $e^{\pm i k_j}$. At readout, apply $V^\dagger$ to obtain the amplitude in the return subspace. This gives
$$
 A(k)=-M+\sum_{j=1}^n(P_j e^{ik_j}+Q_j e^{-ik_j}),\quad
 M,P_j,Q_j\succeq0,\qquad M+\sum_j(P_j+Q_j)=I .
$$
These conditions exactly describe the class since a stack of positive square roots is an isometry. The matrices need not commute. The labels have no assigned lengths or angles. We do assume the common phase convention, independent controls, complex linear evolution, this wiring and the ability to read the return. Multiple layers or different input and output mixers change the problem.

Set $W_j=P_j+Q_j$, $B_j=P_j-Q_j$, $C=A(0)=2\sum W_j-I$, $F=A^\dagger A$. Thus
$$
 A=C-\sum_j(1-\cos k_j) W_j+i\sum_j\sin k_j B_j .
$$
For each input state $\rho$, $\mathrm{tr}(\rho F)$ is its probability of return. A scalar $F$ means this probability is independent of the input, with no assertion about the state after return.

## A finite list of comparisons

Take $`0<c<1`$. Use only zero, half turns and signed quarter turns. In the following equations $e_i$ marks a control, with all other controls unchanged.

1. At zero and at every individual half turn the return matrix is $c^2 I$.
2. At each control the **average** of the two return matrices at $\pm\pi e_i/2$ is $c^2 I$.
3. For each pair the signed contrast vanishes,
$$
 L_{ij}=\tfrac14\sum_{\sigma,\tau=\pm1}\sigma\tau F\big(\tfrac\pi2(\sigma e_i+\tau e_j)\big)=0.
$$

**Theorem.** There is an integer $m\ge2$ such that
$$
 \boxed{\quad c^2=\frac1{(2m-1)^2} .\quad}
$$
Every populated sector carries exactly $m$ active directions. Different sectors may use different subsets of the $n$ labels. On its active set $S$ the amplitude necessarily has the form

```math
 A_S(k)=c\left[(1-\sum_{j\in S}(1-\cos k_j))I+
 i\sum_{j\in S}\sin k_j\,\Gamma_j\right],\qquad
 \Gamma_i\Gamma_j+\Gamma_j\Gamma_i=2\delta_{ij} I .
```

The $\Gamma_j$ are Hermitian. These relations are called the Clifford relations. Conversely every direct sum of these forms with the same $m$ passes the finite comparisons. The claim includes unknown finite input dimension. It does not require winding, a Pauli basis or an optimization premise.

The all-setting consequence on that sector is

```math
 F_S(k)=c^2\left[1+2\sum_{i<j,\ i,j\in S}(1-\cos k_i)(1-\cos k_j)\right] I .
```

The notation in this sum means both indices belong to $S$. In particular the axis probability is flat at every angle and zero phase is a global minimum. Two active quarter turns give three times the baseline, independent of their signs. A fourth reading at an arbitrary angle can therefore test a prediction outside the original menu.

## Proof

**The baseline.** We have $C^2=c^2I$. The half-turn identities give $(C-2W_j)^2=C^2$, or $2W_j^2=CW_j+W_j C$. If $Cv=-cv$, the expectation gives $`\|W_jv\|^2=-c\langle v,W_jv\rangle`$. Positivity forces $W_jv=0$ for every $j$. But then $Cv=-v$, impossible for $c<1$ and nonzero $v$. Thus $C=cI$.

**Which directions act?** We now have $W_j^2=cW_j$, so $W_j=c\Pi_j$ on a projection. As $0\le P_j,Q_j\le W_j$, both are supported on $\Pi_j$. Averaging the two quarter turns removes the imaginary commutator, leaving $(C-W_j)^2+B_j^2=c^2I$. Hence $B_j^2=c^2\Pi_j$.

**The mixed sign.** In $F$ the only term odd in both signs is the mixed product of the sine terms. Therefore $L_{ij}=B_iB_j+B_jB_i$. The vanishing contrast forces each $B_i$ to commute with $B_j^2$. The projections now commute with one another and all the $B_j$. Split into simultaneous zero-one eigenspaces of the projections. This is a decomposition into invariant subspaces of the returned amplitudes. On any such nonempty subspace, $B_j/c$ is an involution for active $j$ and zero otherwise. Completeness gives
$$
 2c\sum\Pi_j=(1+c)I .
$$
Thus the number $m$ of active directions is common to every sector, $m=(1+c)/(2c)$, and $c<1$ makes $m\ge2$. Expanding the square of the resulting amplitude gives the asserted all-setting formula. Conversely take $P_j,Q_j=c(I\pm\Gamma_j)/2$ for active axes, zero otherwise, and $M=(m-1)cI$ on each sector. They are positive and sum to identity.

## Is there one geometry or several?

The unsigned pair average is exactly $c^2(I+2\Pi_i\Pi_j)$. The range of the excess over baseline consists precisely of the sectors that carry both labels. If these averages are scalar for all pairs, only one active subset is possible. Indeed distinct subsets of the same size $m\ge2$ differ on some pair. A weaker sufficient condition is that each nonempty label participate in at least one pair whose excess is positive definite. Then every such label is active everywhere. Completely unused labels cannot be counted from the experiment.

Restricting the sums and variations to the shared active set, the linear response is fixed by the records,
$$
 \lim_{h\to0}\left(\frac{A(hq)-A(-hq)}{2ihc}\right)^2
 =\left(\sum_j q_j\Gamma_j\right)^2 = \left(\sum_j q_j^2\right)I .
$$
Thus in the given units of phase the quadratic form is a sum of squares with equal coefficients. The finite operation still has periodic, nonquadratic corrections. A change of units or a different choice of independent exchanges changes the coordinate description. This is one precise sense in which a Euclidean measurement can be correct locally while a global extrapolation fails. No spatial continuum was used in deriving this response.

## The dimension check

A sector's complex dimension is divisible by $2^{\lfloor m/2\rfloor}$. Pair the generators into commuting Hermitian involutions $i\Gamma_1\Gamma_2,i\Gamma_3\Gamma_4,\ldots$. Multiplication by the first generator of a pair switches just that eigenvalue and is invertible. Thus all simultaneous sign spaces have equal dimension. This bound is attainable, for example with the usual tensor products having $Z$ before a chosen site, $X$ or $Y$ at that site and identities after it, plus the all-$`Z`$ product when needed.

* For two input states, $m$ is either two or three. There cannot be two separate active subsets, since each would need at least two dimensions. The baseline probabilities are **one ninth** and **one twenty-fifth** respectively.
* A nonzero three-winding on any three labels with other controls fixed to zero forces $m=3$. A sector missing a chosen control contributes zero. If $m>3$, a fourth generator conjugates all three to their negatives, replacing the normalized return by its inverse. Its winding is therefore zero. At $m=3$ each two-dimensional irreducible component carries a signed unit. In detail, diagonalize the first involution, use the second to identify the two opposite eigenspaces, and decompose by the central involution $-i\Gamma_1\Gamma_2\Gamma_3$. This gives copies of the Pauli triple in either orientation. The positive scalar pole of the resulting sphere map occurs only at zero, with the corresponding orientation sign.
* With several such copies the signs can cancel. The baseline and even the full scalar return law do not by themselves measure handedness.

Thus a two-state observer with baseline $1/25$ passing these finite comparisons has three active directions and the [R468 return family](../Draft-R468/Pair.md) up to orientation and spin frame. The [optimization argument](Selection.md) reaches the same family from different extra premises. The two arguments share a device class and are not independent experimental evidence.

## Measuring matrix statements with a pair of returns

These tests require information beyond the mean return on a single mixed input. For settings $k,l$, start with $I/d$, use the inverse device at $k$ and require return, then use the forward one at $l$ and require return. Keep all attempts in the denominator. The joint probability is
$$
 \frac1d\mathrm{tr}(A(l)A(k)^\dagger A(k)A(l)^\dagger)
 =\frac1d\mathrm{tr}(F(k)F(l)).
$$
This assumes an ideal coherent return projection that preserves the returned state, inverse access, and a fresh launch each time. The identity holds even if the two return matrices do not commute. Together with one-pass averages these probabilities give $`\mathrm{tr}\,H^2/d`$ for every real linear combination $H$ of returns and identity. It is zero exactly when $H=0$. The menu is finite. No finite sample proves these equalities exactly. See [finite precision](Errors.md).

**A concrete trap.** Use three active directions in dimension eight. Compare a Pauli triple tensored with the four-dimensional identity to the three commuting $Z$ operators on separate binary factors. Each is a Hermitian involution, and the normalized trace of each distinct pair product vanishes in both models. Use the displayed positive rail allocation at $c=1/5$. All one-pass means on the mixed input agree at every angle, even though the commuting device has different spin responses. At two positive quarter turns its return matrix is $(3I+2Z_1Z_2)/25$ in place of $3I/25$. The two-pass probabilities are $13/625$ and $9/625$. This is a comparison on the same eight input dimensions with the same labels. The [count test](Paired.md) can distinguish these alternatives without guessing the hidden spin basis.
