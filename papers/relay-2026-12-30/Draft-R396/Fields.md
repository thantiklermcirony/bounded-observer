# Two field settings can remove the hidden collective motion

**Daniel John Murray · R396 · Written proof**

[Uncalibrated clocks](Agreement.md) · [Return experiment](Return.md) · [Small-system checks](fields.py) · [Log](fields.txt)

A perfectly repeating clock could be part of an interacting world that happens to return to the same configuration at inspection. The previous test left an explicit family of such motions. Here is a way to rule them out with **one waiting time, two static field patterns and single-site observations**. It costs access to separately set local fields. The unknown Hamiltonian may contain interactions of any order and need not be bounded in advance.

The result is a certificate for additive motion. It does not reconstruct every interacting system. If the certificate fails, its failure can be the most informative outcome.

## 1. What is measured

There are $N$ qubits, $d=2^N$, and one unknown time-independent Hermitian matrix $H$. Ignore its scalar part throughout. Let $\sigma_j$ denote the three Pauli matrices at site $j$. In each of two settings $s=1,2$, install a known sum of static local fields
$$
 C_s=\sum_j b_{sj}\cdot\sigma_j,\qquad U_s=\exp[-iT(H+C_s)] .
$$
Use the same positive wait $T$. A separate trial marks a single site $j$ along one oriented Pauli axis, with known nonzero polarization. All other inputs are tracial. Measure another Pauli axis at the **same site**. As in [Agreement, section 1](Agreement.md), these means give
$$
 M_{sj}[a,c]=d^{-1}\mathrm{Tr}(\sigma_{ja}U_s\sigma_{jc}U_s^\dagger).
$$
Two settings means two generators. It takes up to $36N$ elementary preparation and measurement choices with both signs, plus repetitions to estimate probabilities. No control, measurement or reversal occurs during the wait. The axes and the field differences need calibration. The original law is assumed unchanged when fields are added.

## 2. Exact finite theorem

Suppose all $M_{sj}$ are rotations $R_{sj}\in SO(3)$. Choose qubit unitaries $u_{sj}$ inducing them on Pauli vectors. Write $V_s=\bigotimes_j u_{sj}$. Their scalar phases are immaterial. Require two observable checks.

1. For each setting the $d$ eigenvalues of $V_s$ are all distinct. This can be checked by forming the products of the two eigenvalues at each site.
2. At every site the two rotation axes $n_{1j},n_{2j}$ are nonparallel. They are unoriented lines. The first condition excludes the identity at a site.

**Conclusion.** Every possible explanation on the supplied Hilbert space has the form
$$
 \boxed{H=cI+\sum_j h_j\cdot\sigma_j,\qquad
 h_j\in(-b_{1j}+\mathbb R n_{1j})\cap(-b_{2j}+\mathbb R n_{2j}).} \tag{1}
$$
The intersection is a single point whenever the data are consistent. Different sites need not agree. A common free generator is recovered precisely when all the fitted $h_j$ agree. This is something one can actually check. To verify a proposed exact table, require the intersections and then reproduce both rotations at the observed time. With prescribed controls and a consistent table the result is unique up to a scalar.

**Proof.** Each column of $M_{sj}$ has length one. Every conjugated local Pauli has normalized Hilbert–Schmidt norm one. Its orthogonal projection onto that site's three Pauli coordinates already has full length, so there are no remaining components. Thus $U_s$ and $V_s$ induce the same conjugations on a generating set of the full matrix algebra. They differ by a scalar phase.

Each $H+C_s$ commutes with its exponential and hence with $V_s$. Simplicity of the product spectrum implies diagonality in the product basis of the local rotations. The diagonal algebra has exactly one Pauli direction per nonempty support $D$,
$$
 \prod_{j\in D} n_{sj}\cdot\sigma_j .
$$
For $|D|\ge2$ the corresponding component of $H$ must be the very same in both settings because the controls are one-site. The two lines in this support space are distinct. Their unit vectors have absolute inner product $\prod_{j\in D}|n_{1j}\cdot n_{2j}|<1$. Their intersection contains only zero. On singleton supports the two known shifts give the displayed intersection. This proves (1) without selecting any logarithm branch.

**When can this be used?** For any fixed additive $H$, independent field vectors with a joint density on an open region give the two checks with probability one. Axis alignment is a lower dimensional event. Coincident product phases impose one of finitely many nontrivial signed sums of local frequencies equalling an integer multiple of $\pi/T$. Each such equation has measure zero, as can be seen by fixing all fields but one appearing in the sum. The union over integers remains null. This statement concerns exact arithmetic. Near coincidences matter experimentally.

One setting alone always permits branch ambiguity. Given a valid $H+C_1$, add $2\pi/T$ times a spectral subprojection commuting with it. For $d>1$ there is a nontrivial such projection. All outcomes at that time stay unchanged. Two suitably chosen settings have different bases for their invisible changes.

## 3. What if the response is close to a rotation?

Use $`\|A\|_2^2=d^{-1}\mathrm{Tr}(A^\dagger A)`$ and the operator norm $`\|\cdot\|_{\rm op}`$. Choose trial rotations $R_{sj}$ from the data and build product unitaries $V_s$. For each setting let

```math
 \delta_s^2=\frac14\sum_j(6-2\langle M_{sj},R_{sj}\rangle_F),
 \qquad {\cal L}_s X=X-V_s X V_s^\dagger.
```

The number $4\delta_s^2$ is exactly the sum of the squared tracial distances between actual and trial images of all the local Pauli axes. Fit a traceless $\widehat H$ minimizing

```math
 \sum_s\|{\cal L}_s(\widehat H+C_s)\|_2^2.
```

Let $\gamma>0$ be the smallest singular value of the stacked map $`({\cal L}_1,{\cal L}_2)`$ on traceless matrices, or any proved positive lower bound. In the nonparallel simple case the fit is additive because the equations split by support and the controls have no higher components. Thus only three real unknowns per site need to be fitted. Put
$$
 E=\left[\sum_s\mathrm{osc}(\widehat H+C_s)^2\delta_s^2\right]^{1/2},
 \qquad \delta=(\delta_1^2+\delta_2^2)^{1/2}.
$$
If $`\gamma>2\sqrt d\,\delta`$, then

```math
 \boxed{\|H-\widehat H\|_2\le\frac{E}{\gamma-2\sqrt d\,\delta}.} \tag{2}
```

Take $H$ traceless. With experimental uncertainties use simultaneous upper bounds on the $\delta_s$, valid for the chosen rotations. A nonpositive denominator gives no certificate.

**Proof.** Expand $W=V_s^\dagger U_s$ in the orthonormal Pauli word basis with coefficients $w_P$. Each nonidentity letter anticommutes with two axes. Thus

```math
 4\delta_s^2=\sum_{j,a}\|[W,\sigma_{ja}]\|_2^2
 =8\sum_P |\mathrm{supp}\,P|\,|w_P|^2 .
```

After adjusting the global phase,
$`\|U_s-V_s\|_2^2=2(1-|w_I|)\le2(1-|w_I|^2)\le\delta_s^2`$.
The true generator commutes with $U_s$. Subtracting the center of its spectrum in the commutator with $V_s-U_s$ gives

```math
 \|{\cal L}_s(H+C_s)\|_2\le \mathrm{osc}(H+C_s)\delta_s .
```

Least squares orthogonality bounds $`\gamma\|H-\widehat H\|_2`$ by the stacked norm of these residuals at the true $H$. Using $`\mathrm{osc}(H+C_s)\le\mathrm{osc}(\widehat H+C_s)+2\sqrt d\|H-\widehat H\|_2`$ and rearranging gives (2).

**A tighter estimate used in the checks.** In the additive fit above the same argument gives

```math
 \|H-\widehat H\|_2\le
 \frac{2\sqrt{\sum_s\delta_s^2\|\widehat H+C_s\|_2^2}}{\gamma-\sqrt d\,\delta}
 \qquad(\gamma>\sqrt d\,\delta).
```

Indeed the squared diameter of the spectrum of $W$ is at most twice the sum of squared deviations from its mean, hence at most $2d(1-|w_I|^2)\le d\delta_s^2$. In an eigenbasis this bounds the norm of the difference between the two conjugations on the error $H-\widehat H$ by $`\sqrt d\,\delta_s\|H-\widehat H\|_2`$. On the additive part $\widehat H+C_s$, Cauchy–Schwarz on the local Pauli coefficients and their measured squared errors gives $`2\delta_s\|\widehat H+C_s\|_2`$. Apply the stacked triangle inequality to the same residual and absorb the error term.

**Computable gap.** Let $g$ be the smaller of the two minimum chordal separations of distinct product eigenvalues, counting multiplicities so a degeneracy gives zero. Put $c=\max_j|n_{1j}\cdot n_{2j}|$. Then $\gamma\ge g\sqrt{1-c}$. In each setting the squared residual dominates $g^2$ times the squared distance to its diagonal algebra, by expansion in matrix units. On each nonempty Pauli support, the sum of the two squared distances to the corresponding lines is at least $1-c$ times the squared norm. The largest eigenvalue of the sum of their line projections is $1+$ their absolute inner product. Sum over orthogonal supports. This also explains why nearly parallel rotations give poor inference.

The exponential weakness in (2) is real as a limitation of the estimate. At least two of $2^N$ phases on a circle are separated by at most $2\pi/2^N$. An exact statement about distinct eigenvalues cannot be sold as an efficient large-system experiment.

## 4. A stronger version with a bounded interaction order

If it is independently known that $H$ has Pauli weight at most $k$, inspect only products on supports of size at most $k$. On a smaller support use the restricted product of unitaries. Compute the smallest eigenvalue separation $g_k$ over all such products. The argument for $\gamma_k=g_k\sqrt{1-c}$ works support by support. There is no requirement on the other product phases.

Let

```math
 d_{sjc}^2=2-2\sum_a R_{sj}[a,c]M_{sj}[a,c],\qquad
 e_{sP}=\sum_{j\in\mathrm{supp}\,P} d_{sjP_j}.
```

These are measured errors on single Pauli axes and their sums on a word. For a matrix $Y$ of allowed weight write $N_s(Y)=\sum_{P\ne I}|y_P| e_{sP}$ using its Pauli coefficients. Telescoping the product of conjugated letters gives

```math
 \|U_s Y U_s^\dagger-V_s Y V_s^\dagger\|_2\le N_s(Y),
```

since the other factors are unitaries. Set $D_k^2=\sum_s\sum_{1\le|P|\le k} e_{sP}^2$. In the restricted least squares problem the same residual proof, now using $N_s$ and Cauchy–Schwarz, gives

```math
 \|H-\widehat H\|_2\le
 \frac{\sqrt{\sum_s N_s(\widehat H+C_s)^2}}{\gamma_k-D_k}
 \quad\text{if }\gamma_k>D_k .
```

The number of tested products is polynomial at fixed $k$. An actual numerical gap must still be checked. Discarding small observed correlations would not justify imposing the weight bound.

## 5. Why the choice of fields matters

Suppose both added fields are diagonal in the same product basis. With any diagonal additive $H$, a hidden term $(2\pi/T)Z_1Z_2$ leaves both final unitaries exactly unchanged. Product spectra can be simple in each setting and yet miss the interaction. Nonparallel axes prevent this common invisible term. Conversely, nonparallel axes alone are insufficient. With spatially uniform fields the generator $(2\pi/T)W_{12}$ with $W_{12}$ the swap commutes with each uniform field, and its exponential is identity. Nonparallel rotations can have repeated product phases. Both failures are testable features of the proposed experiment.

A sharp example needs only two spins. Put $T=1$, $C_1=\pi(Z_1/2+Z_2/4)$, $C_2=3\pi(X_1+X_2)/2$. Even with perpendicular axes and a simple first spectrum, both full endpoints for $H=4\pi Z_1 Z_2$ equal the ones for $H=0$. The first setting commutes with $H$. In the $X_1 X_2=+1$ sector the second setting has generator magnitudes $3\pi$ without the interaction and $5\pi$ with it, giving $-I$ either way. In the negative sector they are zero and $4\pi$, giving $I$. Perturbations of the second field illustrate the conditioning problem in the [log](fields.txt).

The field protocol changes the resources in [Agreement](Agreement.md). It uses known one-site additions instead of assuming missing pairs or an a priori upper energy bound. If the fields are themselves unknown, the measured rotations can certify absence of higher interactions under the same algebraic checks, provided the additions really are one-site. The separate free fields then cannot be recovered without a calibration convention.

Related primary work includes [controlled two-level identification](https://arxiv.org/abs/quant-ph/0311187) and [learning local Hamiltonians](https://arxiv.org/abs/1807.04564). The argument here tests whether additive motion is forced by single-site endpoint data under two calibrated static field patterns. It prescribes a finite tensor structure, repeatability and the ability to install those fields. It does not derive that experimental access from observation alone.

The [checks](fields.txt) are synthetic. The proof is on paper. No historical priority, physical detection or universal selection of a microscopic law is claimed.
