# One constant contact distinguishes any finite list of different record laws

**Daniel John Murray · R397 · Measurement theorem and triangle example**

[Network assumptions](Network.md) · [Joint laws](Changes.md) · [Weak measurement bound](Meter.md) · [Exact positivity check and simulations](loop.py) · [Log](loop.txt)

The two triangles in [Changes](Changes.md) can be distinguished by many joint reads. There is another possibility. Give one observer a permanently installed contact with the sum of the three signs, giving the last one twice the weight. This breaks a degeneracy. A register with 29 levels then suffices for an arbitrarily reliable decision between the two cycle signs in one sufficiently long run. The number of levels here is an upper bound.

The following generalization explains why this worked. Assume the exact network model on one occupied irreducible block. Fix a finite list of candidate signed matrices on the same labels, no two related by vertex sign changes. Then one can choose **one linear combination of the questions, one finite register, one constant coupling and one final register measurement** that distinguish all listed candidates to arbitrary prescribed error, uniformly in the source state. The duration can grow and the interaction strength can decrease with the requested error. No unknown source propagator is installed in the observer. The register design does depend on the list.

This result selects between different laws for complete joint change records. It does not discriminate two orientations with identical such records or certify the finite list itself. If several blocks are occupied, one reading concerns the component sampled on that run.

## 1. The frequencies of a weighted question

Write $V=\sum_i w_i Q_i$, $D_w=\mathrm{diag}(w_i)$ and $M=(I+A)/2$. By [Quadratic](Quadratic.md) the time average of $V$ is represented on a reducing space by
$$
 \bar V=\sum_i w_i\Gamma(u_i)\otimes\eta_i,
 \qquad (\langle u_i,u_j\rangle)=M .
$$
Choose a singular value decomposition of the real matrix with columns $w_i u_i$. It writes the average as a sum over singular values of products of orthogonal Clifford directions on each of the two factors. Distinct products commute, since each factor contributes a minus sign. Each product squares to identity. Thus the spectrum lies in the following finite set, allowing zero singular values.

```math
 \mathcal X_A(w)=\left\{\sum_{i=1}^m e_i\sqrt{\lambda_i(D_w M D_w)}
                   \ \middle|\ e_i\in\{-1,1\}\right\}. \tag{1}
```

Only an inclusion is needed. It remains valid on every reducing space regardless of orientation.


## 2. One choice of weights works simultaneously

For any two different listed candidates some principal minors of $M$ differ. Indeed all of them together determine the diagonal, edge magnitudes and products on chordless cycles, as in [Changes](Changes.md). Choose an inclusion-minimal distinguishing set $S$ and one final index $j$ in it. At least one determinant on $S$ is positive since both matrices are positive semidefinite. Hence every proper principal submatrix on $S$ is positive definite in both candidates and all corresponding proper determinants agree.

For the moment give weight zero to every index outside $S$. Choose the weights on $`S\setminus\{j\}`$ successively, taking each new weight sufficiently small and positive. The corresponding positive singular values have distinct signed sums. To see this, start with one nonzero singular value. Each addition preserves all previously separated sums by continuity, and splits each old sum into two by the new positive singular value tending to zero. Both candidates have identical singular values at each such step by expansion of the characteristic polynomial in principal minors. Ignore zero coordinates when comparing sums at these intermediate steps.

Now give $j$ weight $t$. The previous positive singular values are simple and vary by $O(t^2)$ since the squared characteristic roots are simple and the polynomial coefficients depend on $t^2$. The last singular value, by the determinant, is

```math
 |t|\sqrt{\frac{\det M_S}{\det M_{S\setminus\{j\}}}}+o(|t|).
```

It vanishes identically when the numerator is zero. The two limiting slopes in absolute value are different. So contributions approaching the same previous sum separate for all sufficiently small positive $t$, while contributions approaching different sums remain apart. This proves disjointness for this pair.

Take the product of the squared differences of **all** signed sums across this pair with multiplicity. It is polynomial in the weights. As a polynomial in the two lists of singular values it is invariant separately under permutation and sign reversal of each entry, hence symmetric in the squares within each list. The elementary symmetric functions of the squares are polynomial by the principal minor expansion. The preceding construction shows that this polynomial is nonzero somewhere. A finite product over all pairs is still a nonzero polynomial, so common separating weights exist, including positive choices. There is no guarantee of a useful minimum separation without further estimates.

## 3. The finite register

For each distinct positive absolute separation $h$ between different candidates' sets (1), prepare a two-level register in a balanced superposition with generator eigenvalues $\pm\pi/(2h)$. Take the joint generator $D$ to be their sum on separate factors. The overlap between the two register states corresponding to values $x,y$ is then
$$
 \prod_h\cos\left(\frac{\pi(x-y)}{2h}\right).
$$
If the labels differ one factor is zero. Thus their entire register subspaces are orthogonal for the ideal averaged coupling, including for a source in a superposition of energies. Measure the corresponding subspaces, assigning any unused space arbitrarily. With $L=\sum_i|w_i|$, $`b=\|D\|`$, use the constant joint Hamiltonian
$$
 \mathcal H=H\otimes I+V\otimes D/T .
$$
Choose $T$ to be a whole number of periods $\pi/\sqrt2$. In the integration by parts in [Meter](Meter.md), the primitive vanishes at both ends, its norm is at most $L/2$, and the instantaneous and average norms are at most $L$ and $L/\sqrt2$. Thus the wrong-subspace probability for a first inspection at $T+\Delta$ is bounded by

```math
 \min\left\{1,\left[\frac{(L/2)(L+L/\sqrt2)b^2+Lb|\Delta|}{T}\right]^2\right\}.
```

The square follows by projecting the difference of purifications into a space with zero ideal amplitude. The construction can be expensive in time and memory. A finite register, calibrated contact, state preparation and readout remain resources.

## 4. A smaller register for the triangle

Let all three off-diagonal entries of $A$ be $+1/2$ in the first candidate and $-1/2$ in the second. With equal weights the two averaged spectra overlap at zero. Use $(1,1,2)$ instead. In the positive case the antisymmetric direction in the first two coordinates gives singular value $1/2$. The other two have sum $\sqrt{19}/2$ and absolute difference $\sqrt3/2$ by trace and determinant of the remaining squared matrix. In the negative case the singular values are $0,\sqrt3/2,3/2$. Therefore the two sets are

```math
 \mathcal X_+=\{ \pm(\sqrt{19}\pm1)/2,\ \pm(\sqrt3\pm1)/2\},
 \qquad \mathcal X_-=\{\pm(3\pm\sqrt3)/2\}.
```

There are fourteen distinct absolute cross differences $h$, all positive. Form the polynomial
$$
 F(z)=\prod_h\left(z^2-2\cos(7h/2)z+1\right)=\sum_{k=0}^{28}c_k z^k .
$$
Every coefficient exceeds $3/4$. The [exact rational check](loop.py) lists differences as integer triples in the independent basis $1,\sqrt3,\sqrt{19}$ divided by two. It truncates the square roots at 30 decimal places, bounds the degree-120 cosine Taylor remainder at arguments of magnitude below 18 and rounds each middle coefficient to 24 decimal places. The error per factor in the sum of absolute coefficients is below $10^{-22}$. By telescoping, the product error is below $14\cdot10^{-22}\cdot5^{13}$. The lower bound after subtracting that allowance is about 0.752435.

Take $D$ diagonal with eigenvalues $7j/2$ for $-14\le j\le14$, and initial amplitudes $\sqrt{c_{j+14}/F(1)}$. The phase overlap at a cross difference is a unit phase times $F(e^{7ih/2})/F(1)=0$. The span of the four negative-case phase vectors and its orthogonal complement suffice as the two readout outcomes.

With $b=49,L=4$, and one million periods the analytic error cap is below 0.000218. The [finite matrix calculation](loop.txt) finds a largest error near $2.79\cdot10^{-8}$ over both orientations of the positive case and the negative block. This latter estimate uses floating point. At only ten periods the negative case can be misclassified with probability above 0.92 using the same design. A short run is a poor substitute for the long contact in this example.

For comparison, [the repeated joint read](Changes.md) uses a different operation and produces equal-prior error about 0.001019 in just 96 ideal intervals. One long contact trades repeated interventions for duration. The assumptions provide neither the register itself nor a reason why a natural system should meet the input tests.
