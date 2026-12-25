# Can one changed hold be invisible twice and decisive the third time?

**R163 · The complete region for three equal-duration comparisons**

[Exact replay](triple.py) · [Saved calculations](triple.txt)

Take three equal time slots. On one copy use the same setting in every slot. On the other copy change just one slot. Move the change from first to second to last. Can the two copies agree perfectly on the first two experiments and end up orthogonal on the third?

**A three-level quantum system can do this. The proposed law cannot, regardless of the number of hidden levels.** The result needs neither a frozen reference nor an energy measurement. We give the entire allowed region for these three readings and a finite test of the exclusion.

## 1. What the observer records

Start two independent copies in the same reproducible pure state $\psi$. At two distinct settings let $U,V$ denote the one-slot unitaries. Use exact switching at equal slot lengths, with the same two operations each time. In chronological order the paths are

| Reading | First copy | Second copy |
|---|---|---|
| $p_0$ | U U U | V U U |
| $p_1$ | U U U | U V U |
| $p_2$ | U U U | U U V |

Record the mean of the swap observable, which equals the squared overlap of the final pure states. In one trial the swap result is $+1$ or $-1$. The probability of the antisymmetric outcome is $(1-p_k)/2$. Since the common trailing slots cancel,

$$
x_k=U^k\psi,\qquad p_k=|\langle Ux_k,Vx_k\rangle|^2 .
$$

The candidate generator on the reachable sector, in units with $\hbar=1$, is

```math
H(p)=\ell(p)I+C(p+z)+M+N,\qquad
\{C(a),C(b)\}=2G(a,b)I,\qquad G>0,
```

```math
\{M,C(a)\}=0,\qquad [N,M]=[N,C(a)]=0 .
```

Here $C,\ell$ are real linear in the labels, the generators are finite-dimensional Hermitian, $z$ is a common shift within the device and $G$ is a positive definite symmetric form. The autonomous term $N$ need not be scalar. The seed need not be generic.

**Theorem.** Write $\theta_k=\arccos\sqrt{p_k}\in[0,\pi/2]$. Necessarily

$$
\boxed{|\theta_2-\theta_0|\le 2\theta_1}.
$$

Conversely every triple in this region is realized by some candidate of label dimension $d\ge2$, with the geometry and shift free for this device. This does not assert compatibility with a table already fixed by other experiments. Equivalently, since $2\theta_1\le\pi$,

$$
2p_1-1\le\sqrt{p_0p_2}+\sqrt{(1-p_0)(1-p_2)} .
$$

Every pair chosen from these three readings permits every pair of values in the unit square. If the middle reading is missing, set it to zero. If an endpoint is missing, copy the other endpoint. Thus only the joint comparison can refute this family with this particular menu.

## 2. Proof of the restriction

Global phases from $\ell$ drop out. Since $N$ commutes with the entire remainder, the common elapsed time cancels its evolution too. Use $U,V$ henceforth for the resulting reduced operations. The operator $M^2$ commutes with the reduced generators, so each of its eigenspaces is invariant. On such a block the two generators $Q_i=M+C(p_i^{\rm label}+z)$ have scalar squares and scalar anticommutator. Here the two labels are the settings for U and V.

**A useful fact.** Every product of the reduced operations and their inverses has scalar Hermitian part on each block. Indeed the square of any real linear combination of the two generators is a nonnegative scalar. Quotienting out zero combinations and choosing an orthonormal basis for this form gives at most two anticommuting Hermitian involutions $E,F$. The exponentials lie in the real algebra spanned by $I,-iE,-iF,EF$. Products stay there and all terms except $I$ are skew-Hermitian. In the one- or zero-generator cases use the smaller span. This argument is independent of block multiplicities.

Put $D=U^\dagger V$ and $D'=U^\dagger D U$. The real expectations of $D,D'$ on all $x_k$ have the same value $\lambda$. Also the real expectation of $D^\dagger D'$ is a constant $c$ on these vectors. This follows from the fact just proved and the fixed block weights. If $|\lambda|=1$ every reading is one and the theorem holds.

Otherwise set $\eta=\sqrt{1-\lambda^2}$. In the underlying real Hilbert space with scalar product $`\mathrm{Re}\,\langle\cdot,\cdot\rangle`$, form three unit vectors for each $x=x_k$,

$$
x,\qquad v(x)=-i(D-\lambda I)x/\eta,\qquad
w(x)=-i(D'-\lambda I)x/\eta .
$$

Use the angle between real lines, $`d(a,b)=\arccos|\mathrm{Re}\,\langle a,b\rangle|`$ for unit representatives. It obeys the triangle inequality. One can choose signs to minimize the spherical angles to the middle representative independently, then use the spherical triangle inequality for the endpoints.

Set $\alpha_k=d(x_k,v(x_k))$. Since $Uw(x_k)=v(x_{k+1})$, we have $d(x_k,w(x_k))=\alpha_{k+1}$. The remaining side $\beta=d(v(x_k),w(x_k))$ is independent of $k$, because the corresponding real inner product is $(c-\lambda^2)/\eta^2$.

The observed angle satisfies

$$
p_k=\lambda^2+\eta^2\cos^2\alpha_k,\qquad
\theta_k=f(\alpha_k),\qquad f(s)=\arcsin(\eta\sin s).
$$

This increasing function preserves triangle inequalities on $[0,\pi/2]$. For $\eta=1$ it is the identity. For $0<\eta<1$ it vanishes at zero and has second derivative

$$
f''(s)=-\frac{\eta(1-\eta^2)\sin s}{(1-\eta^2\sin^2s)^{3/2}}\le0.
$$

If $a\le b+c$ and both $`b,c<a`$, concavity gives $f(b)+f(c)\ge(b+c)f(a)/a\ge f(a)$. Otherwise monotonicity suffices. This also handles sums exceeding the angular domain.

Consequently the triangles at $k=0,1$ imply

$$
|\theta_k-\theta_{k+1}|\le f(\beta)\le\theta_k+\theta_{k+1}.
$$

Eliminating their common side proves the boxed bound.

## 3. Proof that every passing triple is possible

On the unit Bloch sphere use three points $r_0,r_1,r_2$ with polar angles $\theta_0,\theta_1,\theta_2$ from the positive $Z$ axis. Fix the middle azimuth. Varying the endpoint azimuths independently gives the two intervals of possible adjacent spherical distances

$$
[|\theta_0-\theta_1|,\theta_0+\theta_1],\qquad
[|\theta_1-\theta_2|,\theta_1+\theta_2].
$$

This follows by expanding each dot product in polar coordinates. Both sums are at most $\pi$. The intervals intersect precisely under the boxed condition. Choose their common distance. Then a proper rotation takes the ordered pair $(r_0,r_1)$ to $(r_1,r_2)$. For nonparallel pairs map the oriented orthonormal frames obtained from the two pairs. In the coincident or antipodal cases any rotation taking the first vector to the second works.

Lift that rotation to a qubit matrix $U$ of determinant one. For rotation axis $n$ and angle $\omega$ take $U=\cos(\omega/2)I-i\sin(\omega/2)n\cdot\sigma$ with Pauli matrices $\sigma$. Let $V=U(-iZ)$. On the initial ray at $r_0$ the three expectations of $U^\dagger V=-iZ$ have squared moduli $\cos^2\theta_k$, as required.

For a nonconstant triple $U$ cannot commute with $Z$, so $U,V$ do not commute. Choose traceless Hermitian generators $H_0,H_1$ for these two unitaries in unit time. They are linearly independent. Use labels $0,e_1$, set $C_1=H_1-H_0$, $C_2=H_0$, $z=e_2$ and $M=N=0$. The Pauli anticommutator supplies a positive definite two-dimensional form. For a constant triple use $U=I$, $V=-iZ$, $C_1=\pi Z/2$, $C_2=X$, $z=0$ and the required initial polar angle. An affine change of labels implements any two distinct settings.

For three label dimensions add the Pauli direction perpendicular to both generators. For larger $d$ keep the original plane tensored with an identity and use the perpendicular Pauli matrix tensored with $d-2$ distinct mutually anticommuting Hermitian involutions. For example on a register of $d-2$ qubits take $Z$ on all sites preceding site $j$, $X$ on $j$ and identities after it. The two observed settings remain in the original plane.

## 4. A device that fails

Take a three-dimensional space with orthonormal vectors $e_0,e_1,e_2$. Set $\psi=e_0$ and

```math
Ue_0=e_1,\quad Ue_1=(e_0+e_2)/\sqrt2,\quad
Ue_2=(e_0-e_2)/\sqrt2,\quad V=U\,\mathrm{diag}(1,1,-1).
```

Both matrices are unitary. They admit Hermitian generators by choosing real eigenphases, so even an affine quantum family can implement this pair. On the first two rays the relative operation is invisible. On the third it maps the ray to an orthogonal one. The triple $(1,1,0)$ violates the restriction by $\pi/2$. This is a constructed counterexample to the universality of the candidate within the larger model class. It is not a measurement of nature.

## 5. A finite decision with an error budget

Let $f_k=(1-p_k)/2$ denote the ideal antisymmetric probability. The sine is increasing and concave on the same angular interval. The triangle argument above applied to sine gives

$$
\sqrt{f_2}\le\sqrt{f_0}+2\sqrt{f_1},\qquad
f_2\le3f_0+6f_1 .
$$

For the first inequality use $\theta_2\le\theta_0+2\theta_1$, applying the same concavity argument to three summands. The second is weighted Cauchy. The factor nine in $f_2\le9\max(f_0,f_1)$ cannot be reduced. The allowed angles $(s,s,3s)$ approach that ratio as $s$ decreases to zero.

Suppose every actual antisymmetric probability is within $0.005$ of its ideal value. This allowance is for the **whole** procedure at each setting, including preparation, clock, switching and readout. It is an assumption requiring calibration. Assume independent trials with fixed probabilities, fresh copies and independent choice of the early setting.

One sufficient clock budget is easy to state. If each actual slot unitary is within operator norm $e$ of its ideal value up to a phase, the error in the antisymmetric probability from the slots is at most $6e$. Telescope the three factors in each arm, bound the two output vector errors by $3e$ each, then use $||a|^2-|b|^2|\le2|a-b|$ for the two overlaps of modulus at most one. For timing error alone, a duration error at most $h$ and a generator of norm at most $L$ after removing a scalar give $e\le Lh$ by integration. Preparation and measurement errors require their own share of the budget. No bound on timing uncertainty in seconds follows without a physical rate.

* In 400 trials independently choose $k=0$ with probability $1/3$ and $k=1$ otherwise. Let $X$ count antisymmetric outcomes.
* In 100 trials use $k=2$ and count antisymmetric outcomes $Y$.
* Reject the candidate if $X\le6$ and $Y\ge37$.

Write $s,t$ for the actual early mixture and late probability. Under the candidate $t\le9s+0.05$ and $t\le0.505$. The allowance $0.05$ is ten times the per-setting budget. Let $F(n,r,p)$ be the binomial probability of at most $r$ successes and $G(n,r,p)$ that of at least $r$. On any interval $j/1000\le t\le(j+1)/1000$, monotonicity bounds the rejection probability above by

$$
F(400,6,\max(0,j-50)/9000)\ G(100,37,(j+1)/1000).
$$

The maximum of these 505 rational upper bounds, $j=0,\ldots,504$, is below **0.8%**. For the specified three-level alternative $s\le0.005$ and $t\ge0.495$. Its probability of escaping rejection is at most

$$
1-F(400,6,1/200)\ G(100,37,99/200)<0.009 .
$$

This is a one-sided exclusion procedure. Passing it cannot identify a law, and the miss guarantee applies only to the specified alternative with the given error budget. The test uses one prespecified triple. Choosing among many triples after seeing results would require a different error analysis.

Run **python -B triple.py** with Python 3.10 or later and assertions enabled. The script uses only integers and rational arithmetic for the model examples, the region checks and both risk bounds. The continuum proof is written mathematics.
