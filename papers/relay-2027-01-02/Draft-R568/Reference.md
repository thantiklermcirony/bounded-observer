# When a reference hides the order of two measurements

**Bounded Observer R568 · 2 January 2027 · Mathematical note for independent review**  
[Plain language](../Where-we-stand-R568.md) · [Previous theorem](../Draft-R567/Records.md) · [Numerical checks](matched.py) · [Output](matched.txt) · [Selected Lean steps](Matched.lean)

## Question

R567 linked vanishing joint noise, Gaussian ordered moments and locality in a reconstructed field. Its measurement theorem assumes access to a system in the product trace state, with no accessible side information about that input. Can the condition on noise be inferred from all observations of the original system alone?

**No.** Even the complete collection of ordered moments of the system does not determine the joint measurement cost for a reader with access to another register. A matched reference can reduce that cost to zero. Two carefully chosen input preparations restore the test for vanishing order effects. A uniformly unknown reference frame restores the original cost exactly. None of these changes alters any expectation on the observed system alone.

## 1. Inputs, records and a matched reference

Use any finite-dimensional system $S$ of dimension $d$, two Hermitian observables $A,B$, and $\tau=\mathrm{tr}/d$. Add a reference $R$ of the same dimension. Write $\widetilde Z=Z\otimes I$, put

$$
 \Omega=\frac1{\sqrt d}\sum_i |i\rangle\otimes|i\rangle,\qquad
 \rho_\lambda=(1-\lambda)|\Omega\rangle\langle\Omega|+\lambda I/d^2,
 \qquad 0\le\lambda\le1 .
$$

The coefficient matrix of $\Omega$ is $I/\sqrt d$. The transpose below refers to this shared basis. The reduced state of each register is $I/d$ throughout. In particular the squared order effect on the original system is always $\tau([A,B]^\dagger[A,B])$.

As in [Records §1](../Draft-R567/Records.md), the apparatus consists of an isometry $V$ and two strongly commuting output pointers $P,Q$. Its first squared noise is

$$
 \mathrm{tr}\big[\rho_\lambda(PV-V\widetilde A)^\dagger(PV-V\widetilde A)\big],
$$

and likewise for $B$. Let $e_\lambda$ be the infimum of the larger of the two RMS errors. Let $e_{\rm tr}$ be the corresponding optimum with only $S$ in its trace state. All measurements here are calibrated to the specified matrices. Knowing the correlations and holding the reference are different resources.

**A counterexample with all spectral projections.** At $\lambda=0$ use $V=I$, $P=A\otimes I$, $Q=I\otimes B^T$. These commute and

$$
 (I\otimes B^T)\Omega=(B\otimes I)\Omega .
$$

This holds for every matrix in place of $B$, in particular for every spectral projection of $B$. It follows that $e_0=0$ and the corresponding marginal spectral errors also vanish on this preparation. The joint probabilities for projection outcomes $E_a,F_b$ are $\tau(E_a F_b)$. There is no claim of a joint spectral measure on $S$ itself. For example, after a preceding insertion of $A$ the error vector for the second reading becomes

$$
 (Q-\widetilde B)\widetilde A\Omega=([A,B]\otimes I)\Omega.
$$

Here $A$ need not be a deterministic physical operation. For a unitary insertion use $e^{isA}$ instead and differentiate at zero. The norm squared of the derivative is the original order statistic. The commuting record reproduces both marginal answers on a state, while the original order effect survives unchanged.

This distinction is related to the known theory of [state-dependent simultaneous measurement](https://arxiv.org/abs/1106.5083) and [completeness of RMS errors](https://arxiv.org/abs/1806.03780). The transpose identity and state-dependent possibility are established ideas. The comparisons below concern the record criterion used in this programme.

## 2. Two hidden preparations suffice to test for an order obstruction

Let $C=i[A,B]$, let $`H=\mathrm{sgn}\, C`$ with $+1$ on the kernel, and set $\chi=(H\otimes I)\Omega$. Both register marginals on either input are identical. Choose one of $\Omega,\chi$ without supplying its label. The same apparatus must work for **both**. The two states need not be orthogonal. The test can depend on the known matrices, and the apparatus may know the two possibilities.

Let $e_{\rm two}$ minimize the maximum RMS error over these two states and both targets. Put $\sigma_A=(\tau A^2)^{1/2}$ and likewise for $B$. Then

$$
 \tau |C| \le 2(\sigma_A+\sigma_B)e_{\rm two}+2e_{\rm two}^2,\qquad
 e_{\rm two}\le e_{\rm tr}.
$$

**Proof.** The quadratic form identity
$\langle PV\Omega,QV\chi\rangle-\langle QV\Omega,PV\chi\rangle=0$
holds by strong commutation. Substitute each ideal action plus its error. The ideal term has modulus $|\tau([A,B]H)|=\tau |C|$. The four linear terms are bounded by the displayed marginal norms times the corresponding errors. The two quadratic terms are bounded by twice the maximum squared noise. Take the infimum. Ignoring the reference proves the upper bound. The sign choice is optimal for this matrix element over relative unitaries, by diagonalizing $C$ and bounding their diagonal entries by one.

For [the additive carrier family](../Draft-R567/Records.md) with centered single-slot matrices, $\sigma_A,\sigma_B$ stay bounded on the unit tests. Write $h=\kappa^{1/4}$ and $T=C/h^2$. The moment bounds of Records §2 give

$$
 \tau |C|=h^2\tau |T|\ge h^2\frac{(\tau T^2)^{3/2}}{\sqrt{\tau T^4}}\ge c h^2
$$

by Hölder when the single-slot order statistic is bounded away from zero and the fourth commutator moment is bounded. The upper bound is $O(h)$. Thus **vanishing two-input error is equivalent to $\kappa\to0$**, even with an accessible reference. Together with [Carriers §4](../Draft-R567/Carriers.md) this restores the Gaussian and reconstructed-locality criterion within that family. The exact error rate between these bounds for the two-input test remains open. We do not equate an error of order $h^2$ with an error of order $h$.

For Pauli $A=X$, $B=Y$, the original squared order effect is four. The matched single-preparation error is zero. The two-preparation lower bound is $\sqrt2-1$, and ignoring the reference gives the upper bound $1/\sqrt2$.

## 3. Uniform ignorance of the reference frame restores the original cost

Apply each cyclic shift and each diagonal phase ramp on $R$, choosing the $d^2$ possibilities uniformly and withholding the label. Phase averaging kills the off-diagonal terms of the matched state, and shift averaging sends the remaining diagonal correlations to $I/d^2$. Because each squared noise is affine in the input state, the maximum of the two **averaged squared errors** is exactly the tracial objective of this enlarged state.

A measurement on $S\otimes R$ with $R$ maximally mixed and independent induces effects $`\mathrm{tr}_R(M_o)/d`$ on $S$. Both errors are preserved by expanding the square under the trace. Conversely any system-only apparatus can ignore $R$. Thus $e_1=e_{\rm tr}$. This also proves that the minimax cost over the full hidden list is $e_{\rm tr}$, since a worst case is at least an average and ignoring $R$ works uniformly. Access to the preparation label would defeat this test.

## 4. Partial loss of the reference

Write $`b=\max(\|A\|_{\rm op},\|B\|_{\rm op})`$. There is a dimension-independent comparison

$$
 \lambda e_{\rm tr}^2 \le e_\lambda^2
 \le\lambda\left(e_{\rm tr}^2+9 k b^2/d^2\right).
$$

For the RMS objective one can use $k\le3$. For an apparatus required also to report every marginal spectral projection exactly on the matched component one can use $k\le2d-1$. The latter statement about spectral projection errors uses the output questions “was the answer exactly this eigenvalue?” on that component. No error constraint on those extra questions is imposed on the mixed component.

**Lower bound.** Each squared noise dominates $\lambda$ times its tracial contribution. Take the larger and then the infimum. This requires no access to a flag identifying either component.

**Upper bound.** Let $J$ be the projector onto $`\mathrm{span}\{\Omega,\widetilde A\Omega,\widetilde B\Omega\}`$, or enlarge it to the span of all $\widetilde E_a\Omega,\widetilde F_b\Omega$ for the spectral version. The two spectral sums coincide, giving the stated rank bounds for $`k=\mathrm{rank}\,J`$. Put $K=I-J$. Take the exact reference measurement of §1 with effects $N_o$, and an arbitrarily near-optimal finite system-only measurement extended by identity, with effects $M_o$. Clip each real system-only answer to $[-b,b]$. This never increases the tracial error since every target eigenvalue lies in this interval.

Use the single combined measurement with separately labeled effects $J N_o J$ and $K M_o K$, retaining the associated numerical answers. They sum to identity. On $\Omega$ both noises vanish. Indeed a dilation can use rows $\sqrt{N_o}J$ and $\sqrt{M_o}K$. The ideal vectors and $\Omega$ lie in $J$, so the second branch and its ideal target vanish there, and the first reproduces the matched identities. The same argument applies to each projection in the enlarged span.

In the full trace state write $L,H_2$ for the first and second moments of either old output table and $L_0,H_0$ for its matched counterpart. The first moments have norm at most $b$, the second are positive of norm at most $b^2$. The new second moment has excess trace at most $k b^2$, since $\mathrm{tr}(K H_2 K)\le\mathrm{tr} H_2$. In the first moment cross term with the target $Z=\widetilde A$ or $\widetilde B$, each of $J L_0 J, J L, L J, J L J$ contributes at most $k b^2$ in absolute trace by rank and operator norm. These four terms, with signs, give the difference from $L$ because $K=I-J$. Expanding the square, the $Z^2$ term is unchanged, so the increase is at most $(1+2\cdot4)k b^2/d^2$. Affinity of squared noise and the zero matched error prove the claim. This uses one apparatus, with no flag telling it which component was prepared.

**Additive limit.** With $n$ carrier slots of size $q\ge2$, $d=q^n$ and $b^2=O(n)$ for uniformly bounded single-slot norms. Also $e_{\rm tr}^2\ge c\sqrt\kappa\ge c/\sqrt n$ under [Records](../Draft-R567/Records.md). Even the spectral version has relative squared correction $O(n^{3/2}/q^n)$. Hence as $d\to\infty$,

```math
 e_\lambda=\sqrt\lambda\,e_{\rm tr}(1+o(1))
```

uniformly for positive $\lambda$ along these families, with $e_0=0$ separately. The R567 matrix norm and moment bounds suffice in probability. For example in the equal-weight orthogonal-unit limit the leading error is $`\sqrt\lambda\,(\pi n)^{-1/4}`$. This is the optimum with unrestricted calibrated measurements. It is not a query-cost estimate for the compensated apparatus.

## 5. Limits on interpretation

Here $\lambda$ is the fraction of uncorrelated state in a specific mixture. It is neither a universal measure of entanglement nor a law of decay. In particular these equations do not establish that the observer can obtain or preserve a matched reference from the five-door dynamics. The reference is an extra physical input. The two-input challenge requires deliberately preparing suitable correlations, and the uniform-frame argument requires keeping the preparation label out of the apparatus.

The [direct checks](matched.txt) use Pauli matrices and six complex Hermitian pairs. The code checks the transpose convention, pure-state and insertion identities, spectral effects, mixture bounds for a feasible comparator, the two hidden inputs and the full average. It computes no optimum by numerical minimization. The [Lean file](Matched.lean) proves the matrix identities on unnormalized coefficient matrices and selected scalar implications. The statistical and operator estimates above are written mathematics.
