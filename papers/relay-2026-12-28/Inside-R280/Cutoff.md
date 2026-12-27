# A sharp test of passive fermionic mixtures at an energy ceiling

**Daniel John Murray · The Bounded Observer · R280 · Research draft**

[Overview](README.md) · [Interactive test](index.html) · [Counting protocol](Protocol.md) · [Checks](Checks.md) · [Extension to pair creation](Pairing.md)

## Question and answer

A fixed free-fermion state constrains occupation correlations. Mixing different trajectories can defeat a test based on the sign of a covariance. Can a measured state exclude **every** such mixture, even if the hidden trajectory changes from trial to trial?

For the following limited observations there is an exact answer. Two pairs of modes $A_0,A_1$ and $B_0,B_1$ are available, with each pair internally degenerate. Fix specified spectator occupations and exactly two particles on these four modes. Use the order $A_0,A_1,B_0,B_1$. Record

* $a$, the probability of both particles on A,
* $b$, the probability of both on B,
* $R$, the four-by-four positive matrix on one particle per pair, in order $A_i B_j$.

Use one common normalization. The trace $r$ of $R$ is the probability of that middle event. One can condition all three quantities on a common successful spectator and particle count. In that case $a+b+r=1$. Otherwise require $a+b+r\le1$ and allow the rest of the probability to be placed in any available untested sector. Coherences between these three different occupations and additional cross-sector constraints are outside this test.

The rival may choose **any convex mixture of number-conserving Slater determinants**, with arbitrary one-particle bases, probabilities, unused modes and particle numbers. It may include passive rotations and ordinary individual occupation measurements with classical feedback. Coarse coherent projections that leave several alternatives undistinguished as a preparation resource, pairing dynamics and interacting inputs are outside that premise. We are testing the state at the detector. A violation alone cannot identify which earlier operation produced it.

Let $R=XX^\dagger$ with $X$ of full column rank. Put $Y=\sigma_y\otimes\sigma_y$ and order the singular values $s_1\ge\cdots\ge s_4$ of $X^T Y X$, padding by zeros. Set

$$
 K(R)=\tfrac12\max(0,s_1-s_2-s_3-s_4).
$$

For the zero block take $K(0)=0$.

**Compatibility theorem.** Exactly the reported data $(a,R,b)$ can be reproduced by the rival if and only if

$$
 K(R)\le\sqrt{ab}.
$$

The left side is half the homogeneous two-qubit concurrence. A quicker necessary condition uses the smallest eigenvalue after transposing the A indices,

$$
 N(R)=\max(0,-\lambda_{\min}(R^{\Gamma_A}))\le \sqrt{ab}.
$$

Violation of the second test already excludes the whole rival class. It is weaker in general. A rank-two example in [the constructive check](complete.txt) has unit middle trace, $N=0.10355339$ and $K=0.25$. An allowance of $0.15$ passes the eigenvalue test but fails the complete one. Scale all three sectors by a common factor to obtain probabilities.

### Relation to established results

This calculation uses the standard two-qubit concurrence solution and the theory of two-fermion Slater rank. The determinant obstruction and spin-flip method have direct precedents. The point here is to formulate the appropriate **partial data** question for an emission threshold, supply an explicit completion for the unobserved amplitudes and quantify leakage in the measured controls. No priority claim is made. [Wootters, 1998](https://arxiv.org/abs/quant-ph/9709029) · [Schliemann and colleagues, 2001](https://arxiv.org/abs/quant-ph/0012094) · [Eckert and colleagues, 2002](https://arxiv.org/abs/quant-ph/0203060)

## Proof of compatibility

### Reducing the modes

Refine the measurement of every unused mode to its individual occupation. This is a mathematical decomposition of the partial trace. For a determinant an empty-mode projection projects each occupied orbital onto the orthogonal complement. An occupied-mode projection can be evaluated by choosing all but one occupied orbital orthogonal to that mode and contracting the last. Thus each nonzero refined branch is still a determinant. Discarding the refined outcomes gives a mixture. In particular a fixed total of two particles among the four modes after this refinement selects two-particle determinants. This step uses no projection onto one particle per pair until the three sectors are counted. [Fermionic linear optics revisited](https://arxiv.org/abs/quant-ph/0403031)

A pure component, including its subnormalization, has coefficients $u,M_{00},M_{01},M_{10},M_{11},v$ in the six ordered pairs. They are the minors of two orbital columns. Expanding gives the Plücker relation

$$
 uv=M_{00}M_{11}-M_{01}M_{10}=\det M.
$$

Conversely this relation suffices. For $u\ne0$ take the four rows $(1,0),(0,u),(-M_{10}/u,M_{00}),(-M_{11}/u,M_{01})$. If $v\ne0$ swap the two mode pairs and use the same construction with the transformed coefficients. When both vanish, $M$ has rank at most one and is an outer product of separate A and B orbitals. Any nonzero wedge normalizes to a determinant by orthonormalizing its orbitals. [Selected identities in Lean](Record.lean)

### The price of a middle block

For clarity define $m=\mathrm{vec}(M)$ in row order. Over all decompositions $R=\sum_j m_jm_j^\dagger$, the minimum of $\sum_j|\det M_j|$ equals $K(R)$. Here is the short spin-flip argument.

Every column ensemble is $XU$ with $UU^\dagger=I$ on the support. This follows by applying the left inverse of $X$ and using the equality of ranges. A unitary change of columns makes the complex symmetric matrix $X^TYX$ diagonal with the singular values on its diagonal by Takagi factorization. For the new columns the quantities $2|\det M_j|$ are $|\sum_i s_i U_{ij}^2|$. The triangle inequality summed over $j$ gives the lower bound $2K$. To attain it, choose phases so the sum of four vectors of lengths $s_i$ has shortest possible length. This is the excess of the largest over the rest, or zero when the sides close. Multiply the rows of a real orthogonal four-by-four Hadamard matrix with entries $\pm1/2$ by the corresponding half-angle phases and use the required rows. Every diagonal magnitude is one quarter of that shortest length. This proves the minimum, including singular cases.

For any determinant mixture the minimum is bounded by its actual cost,

$$
 K(R)\le\sum_j|u_jv_j|\le
 \sqrt{\sum_j|u_j|^2\sum_j|v_j|^2}=\sqrt{ab}.
$$

For sufficiency take a minimizing middle ensemble and write $t_j=\det M_j$. If $a,b>0$, choose $|u_j|^2=|t_j|\sqrt{a/b}$ and $v_j=t_j/u_j$ on nonzero terms. Put both end amplitudes zero on zero terms. The two totals fit by the proposed inequality. Add the unused end masses as pure AA and BB determinants. If either budget is zero all $t_j$ vanish and the same conclusion follows. Averaging over a relative A–B phase taking the four quarter turns removes off-block coherences if desired. One can include the spectator modes on every branch. This realizes the stated data exactly.

[The reconstruction](complete.py) tests 400 spin-flip minima and 2,400 completions, using random nonsingular examples within each rank. The algebraic proof covers the omitted degeneracies.

### A cheaper witness and a trap

For a pure middle term, partial transposition of its Schmidt expansion gives eigenvalues $c^2,d^2,cd,-cd$ for Schmidt amplitudes $c,d$. Here $cd=|\det M|$. Minimum eigenvalues are superadditive, giving $N(R)\le K(R)$. Equivalently, [a direct inequality](Record.lean) bounds the negative expectation on any fixed unit Schmidt vector for each component and then for the mixture.

A single normalized determinant can have $u=v=1/2$ and $M=I/2$. Conditional on just the AB result the state is a perfect Bell pair. Yet $a=b=1/4$, $r=1/2$ and $K(R)=\sqrt{ab}=1/4$. The other two counts are indispensable.

## Application to a bounded emitter

Here is an explicit finite hypothesis. Start with three fermionic doublets A, B, C with one-particle energies 1, 3, 5. Keep trials with four particles and both C modes filled. AA, AB and BB then cost 12, 14 and 16. If total emission is capped at 14, $b=0$. Every passive mixture must have a separable middle block. Its form is a mixture of outer products within A and B because each $M$ has zero determinant. This conclusion requires no stationarity of individual mixture components.

Consider a second model. Each allowed six-bit pattern at energy $e$ has a residual space of dimension

$$
 d_e=\mathrm{round}(2^{10(1-e/14)^2}),\qquad 0\le e\le14.
$$

The output dimension summed over patterns is 2,464. A fixed random isometry sends two orthogonal input vectors to a Haar orthonormal two-frame. Retain a two-dimensional external reference maximally entangled with the input, unread by the detectors. Repeat with the same isometry. Since $d_{14}=1$, the four AB rows form a matrix $W$ with two columns, including an amplitude factor $1/\sqrt2$. Thus $R=WW^\dagger$. The upper bound on rank is two.

**Almost surely this fixed device violates the passive test.** Split the rows of $W$ by the A bit as two square two-by-two blocks $P,Q$. The four-row Haar corner has a continuous density on the interior of its allowed matrix ball. One way to see absolute continuity is to project the orthonormal-frame manifold to the four chosen rows. Whenever the remaining rows have full column rank, an arbitrary small variation of the corner can be compensated in those remaining rows to preserve the Gram matrix to first order. The projection is a submersion there. Loss of full rank has probability zero by the Gaussian construction of a Haar frame. Thus $P$ is invertible almost surely.

Apply the invertible filter $P^{-1}$ on B as a mathematical change by congruence. The new two row blocks are $I,T$ with $T=P^{-1}Q$. The partially transposed matrix is

```math
 \begin{pmatrix} I&T\\T^\dagger&TT^\dagger\end{pmatrix}.
```

It is positive exactly when $TT^\dagger-T^\dagger T$ is positive, by the Schur complement. The latter matrix has zero trace, so this is equivalent to $T$ being normal. [Lean checks this equivalence](Record.lean) for arbitrary finite square $T$. Normality is a proper polynomial condition on real and imaginary parts, as a nonzero strictly upper triangular example shows. The exceptional set has measure zero. This argument is a special case of familiar low-rank partial-transpose methods. [Horodecki and colleagues](https://arxiv.org/abs/quant-ph/0002089)

Rank alone would not suffice. A rank-two separable matrix can populate all four middle letters. The probabilistic conclusion uses the assumed ensemble and the absence of extra unread records.

**Sampling cost.** The average middle-event probability is only $4/2464=1/616$. For a single fixed draw it varies. Averaging the state over fresh independent isometries gives $I_4/2464$ on the middle sector, which loses the effect. [An independent first-step sampler](edge.py) uses only a projected Haar frame. [All 10,000 simulated draws](edge.txt) had a negative partial-transpose eigenvalue. Median $N(R)/r$ was 0.145508. The exact almost-sure argument and the model frequency are separate from any laboratory evidence.

The ceiling, room dimensions, orthogonal modes, particle interpretation, common device and controllable bases are all hypotheses. A particle-hole assignment, spectral overlap, additional inaccessible records, an unstable preparation or a source with pair creation changes the comparison. The theorem specifies an experiment that can distinguish classes of preparations. It does not derive the room count, identify a real horizon, explain why a row radiates or determine its backreaction.
