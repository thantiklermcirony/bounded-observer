# When does a static correction become available?

**Daniel John Murray · The Bounded Observer · R318 · Mathematical argument for review**

[Guide](README.md) · [Examples](Soft.md) · [Finite amplitude](Amplitude.md) · [Photon test](Photon.md) · [Algebra](Deadline.lean) · [Calculation](deadline.py) · [Output](deadline.txt)

**If a local material removes the static error of the clock model and keeps its vacuum cost below the two-derivative order, its correction disappears on every fixed deadline.** The deadline refers to linear response of the material, with the same drive and readout as in the static test. This is a result for specified affine couplings. The material can have interactions, disorder, a preferred direction and arbitrarily small excitation gaps.

The missing response must move to progressively lower excitation energies. We give a finite-size bound and [a local spin model](Soft.md) that makes the move.

## 1. Experiment and assumptions

Use the free Maxwell lattice of R316 at flat spatial lengths. The unit lattice has $V=L^3$ vertices, periodic, $L>2$. Set $k=2\pi/L,\ g=\sin^2(k/2)$ and take the lapse $N_x=1+P f_x$, $f_x=\sqrt 2\cos(kx_1)$. Write $F_A(x)$ for three electric link momenta and three magnetic face curls labelled by origin vertex. These fields have zero spatial mean on the physical oscillator space. Impose external constant fluxes $b_A$ by replacing $F_A$ with $F_A+b_A$. This compares flux sectors. An ordinary photon in the original box cannot be assumed to implement it.

Consider the following class near $P=0$.

$$
 H(P,b)=\frac12\sum_{x,A}(1+P\bar f_A(x))(F_A(x)+b_A)^2
     +K+P K_1
     +P\sqrt g\sum_{x,A}(F_A(x)+b_A)X_A(x).
$$

* The Maxwell variables are restricted to the row space of the curl. The bar averages over the vertices of each cell. There are two oscillators per nonzero momentum. At zero source the field and matter are uncoupled.
* $K$ acts on a tensor product of finite site spaces with a unique ground vector $|0\rangle$ at energy zero. The interactions have uniformly bounded range and uniformly bounded total norm touching each site. Neither a gap uniform in size nor translation symmetry is assumed. The matter-only term $K_1$ is independent of $b$. A uniform rate change merely rescales the Hamiltonian, with zero quadratic subtraction.
* Each $X_A(x)$ is a Hermitian matter operator of uniformly bounded norm supported within fixed distance of $x$, centred in $|0\rangle$. It may include bounded local profiles such as $(f_{x+e_1}-f_x)/(2\sqrt g)$ and further differences. These conditions include a fixed number of local terms per cell. The displayed formula specifies the response to this source family.
* No independent second-order term in $P$ is included. A term involving $P^2 F_A^2$ can change the answer, as in the R317 spin example.

Take derivatives in the finite box before increasing $L$. At fixed $L,b$ the unperturbed product ground state is isolated. The first variation composed with the unperturbed resolvent on a contour around the ground state is bounded by the oscillator ladder formulas and finite matter dimension. The convergent resolvent expansion at small $P$ gives second-order perturbation theory. Its radius need not be uniform.

## 2. Two readings

Let $E$ be the $P^2$ coefficient in the ground energy per vertex at $b=0$. Let $\delta$ be the sum of the six $P^2$ coefficients of static flux stiffness minus the continuum sum $-4$. Stiffness is the second derivative in $b_A$ of the ground energy per vertex at $b=0$.

At offset $s_A$ from the origin of a cell write

$$
 Y_A(p)=V^{-1/2}\sum_x e^{-ip\cdot(x+s_A)}X_A(x).
$$

The offsets are half of one unit vector for a link and half the sum of the two edge directions for a face. For excited matter energy eigenstates $|r\rangle$ with energies $u_r>0$ form a nonnegative measure

```math
 d\mu(u)=2\sum_{A,r}\frac{|\langle r|Y_A(0)|0\rangle|^2}{u_r}
                   \,\delta_{u_r}(du),\qquad C=\int d\mu(u).
```

Include every eigenvector of a degenerate eigenspace. The exact static relation is

$$
 \boxed{\delta=g(2-C).}
$$

Indeed the two normal fluxes of the bare field have arithmetic effective multipliers, the four tangential fluxes harmonic ones. The normal flux is constant after transverse averaging, and the minimizing tangential flux is inversely proportional to the multiplier. Completing the oscillator square shows that the classical minimum gives the flux-dependent part of the bare energy. A weight $1+P v$ of mean one has harmonic coefficient $-\overline{v^2}$. The two transverse electric profiles have variance one, the two transverse magnetic profiles $1-g$, leaving $2g$ excess.

The matter contribution quadratic in $b$ comes from two insertions of $\sqrt{Vg}\sum_A b_A Y_A(0)$. The field-only linear flux variation creates a photon without a matter excitation, so it cannot interfere with this transition. The term proportional to the spatial average of $\bar f_A b_A^2$ vanishes. A matter-only variation can affect the term linear in $b$ but not this Hessian.

## 3. What the vacuum costs

At $b=0$ there are three mutually orthogonal transition types. The Maxwell variation creates photon pairs, the matter variation can excite matter alone and the mixed variation creates one photon with one excited matter state. No second-order direct term is present. Every denominator in the ground energy shift has the same sign. Consequently $\beta=-E/g\ge0$ bounds the last transition cost in units of $g$.

At nonzero photon momentum $p$, let $d_i=2\sin(p_i/2)$, $\omega=|d|$ and $n=d/\omega$. Use two real transverse unit polarizations $e_\lambda$. Define

$$
 v_\lambda(p)=(e_\lambda,-n\times e_\lambda),\qquad
 W(p)=\sum_\lambda v_\lambda(p)v_\lambda(p)^\top .
$$

Reversing the sign convention of the electric amplitude just conjugates this matrix by a fixed reflection. The electric momentum and magnetic curl create a photon with respective vector factors $`i\sqrt{\omega/(2V)}\, e_\lambda`$ and $`-i\sqrt{\omega/(2V)}\, n\times e_\lambda`$ times their cell-centre phase. The curl identity follows by differencing opposite link amplitudes. For a nonnegative energy filter $h$ write

```math
 [S_h(p)]_{AB}=\langle 0|Y_A(p)^\dagger h(K)Y_B(p)|0\rangle.
```

This is a positive semidefinite Hermitian matrix. The one-photon transition calculation gives

```math
 \beta\ \ge\ \frac{1}{2V}\sum_{p\ne0}\omega\,
      \mathrm{tr}\left(W(p)S_{1/(\omega+u)}(p)\right).
```

There is no conservation-of-matter-momentum step. The phase sums over the actual source coefficients are inside $Y$. This matters for a marked vertex or a material without translation symmetry.

For any shell of small reciprocal vectors invariant under signed coordinate permutations, $W$ averages **exactly** to $2I_6/3$. Both diagonal blocks are $I-nn^\top$, and the off-diagonal blocks change sign under $p\mapsto-p$. Also $`\mathrm{tr}\,W=4`$. The matter matrices need not respect any of these symmetries.

## 4. Why positive-energy weight cannot hide at one momentum

For $0<\eta\le1$ put

```math
 h_\eta(u)=
 \begin{cases}
 u^7/(u^2+\eta^2)^4,& u>0,\\
 0,&u\le0.
 \end{cases}
```

This filter obeys $h_\eta(u)\ge1/(16u)$ for $u\ge\eta$ and $h_\eta(u)\le\min(1/u,1/\eta)$ for positive energies. For $\omega\le\eta$ it follows that $1/(\omega+u)\ge h_\eta(u)/2$.

**Locality lemma.** There is a constant $B$ independent of $L,\eta$ such that, on allowed momenta,

```math
 \|S_{h_\eta}(0)-2S_{h_\eta}(p)+S_{h_\eta}(2p)\|
 \le B\eta^{-6}|p|^2.
```

Use consistent lifted momenta for the cell phases. This estimate does not require a gap. Here are the details.

Write $`h_\eta(u)=\int \widehat h_\eta(t)e^{-iut}\,dt`$. By scaling $\widehat h_\eta(t)=\widehat h_1(\eta t)$. The function $h_1$ and its first six weak derivatives are square integrable. At zero the one-sided seventh power is sufficient and at infinity the function is $O(1/u)$. Plancherel and Cauchy–Schwarz, using the integrable square of $(1+|t|)^5/(1+|t|^6)$, give

$$
 \int|\widehat h_\eta(t)|(1+|t|)^5dt\le B_0\eta^{-6}.
$$

The Fourier representation is pointwise by continuity and the integrable transform. For any two of the local operators $A,D$ in the sum, the matrix element $\langle0|A h_\eta(K)D|0\rangle$ equals

```math
 \int\widehat h_\eta(t)\langle0|[A(t),D]|0\rangle\,dt .
```

Indeed the first order of the product gives positive excitation frequencies in this convention. The reversed order is removed exactly since $h_\eta$ vanishes on the nonpositive axis.

Use the [Lieb–Robinson bound of Nachtergaele, Sims and Young, Theorem 3.1](https://arxiv.org/pdf/1810.02428#page=20) for the **matter** system. Finite-range uniformly bounded interactions on these tori give

```math
 \|[A_x(t),D_y]\|\le B_1\min(1,e^{v|t|-m\,{\rm dist}(x,y)}),\qquad m>0.
```

The constants can be chosen uniformly since the distance shells have size at most a constant times $(1+r)^2$. For example use an exponential times $(1+r)^{-5}$ as the decay function in that theorem. Its convolution bound follows from the triangle inequality, splitting the sum according to which displacement is at least half the total. Fixed support radii are absorbed into the prefactor. Inside a radius proportional to $1+|t|$ use the constant bound, and outside a sufficiently large such radius sum the exponential tail. This yields

```math
 \sup_x\sum_y(1+{\rm dist}(x,y))^2\|[A_x(t),D_y]\|
 \le B_2(1+|t|)^5 .
```

The discrete second difference in momentum inserts $(1-e^{ip\cdot r})^2$ in the matrix entries with $r=x-y+s_A-s_B$. Use the shortest periodic lift for $x-y$, which leaves the reciprocal phases unchanged. The modulus is at most $|p|^2|r|^2$. Summing the last estimate in $x$ cancels $1/V$. The weighted Fourier integral and fixed matrix size prove the lemma.

## 5. Finite-size bound and the deadline

For $r=jk$ with a positive integer $j$ and $4r\le\eta$ use the shell of momenta $p=k n$ with $`j\le\|n\|_\infty\le2j`$. There is no wrapping. Its size is $(4j+1)^3-(2j-1)^3\ge56j^3$. On it $2r/\pi\le\omega\le |p|\le4r$.

Write $S=S_{h_\eta}$. Positivity of $S(2p)$ and the lemma imply

$$
 S(p)\succeq \tfrac12 S(0)-8 B\eta^{-6}r^2 I_6.
$$

Consequently the shell mean of $\mathrm{tr}(W(p)S(p))$ is at least $\mathrm{tr}(S(0))/3-32 B\eta^{-6}r^2$. Restrict the vacuum sum to this shell. The lower bound on the frequency and the number of modes gives

$$
 \beta\ge\frac{7 r^4}{2\pi^4}
 \left[\mathrm{tr}(S(0))/3-32 B\eta^{-6}r^2\right].
$$

For a negative bracket the inequality follows directly from $\beta\ge0$. Applying the lower estimate on the filter at $u\ge\eta$ gives the finite result

$$
 \boxed{\mu([\eta,\infty))\le32\left[
 \frac{6\pi^4}{7}\frac{\beta}{r^4}
       +96 B\frac{r^2}{\eta^6}\right].}
$$

The unknown constant depends on local interaction and support bounds, not on the gap or the number of sites. This is a family of bounds, not an instrument calibration. It simultaneously controls all high frequencies.

Suppose the pure-lapse vacuum condition holds, $E=o(k^2)$. Then $\beta\to0$. For each fixed $\eta$ choose $j=\max(1,\lceil \eta\beta^{1/6}/k\rceil)$. Eventually $4r\le\eta$. The estimate becomes

```math
 \mu([\eta,\infty))=O\!\left(\beta^{1/3}\eta^{-4}+k^2\eta^{-6}\right).
```

This also holds for varying $\eta$ whenever $\beta^{1/6}+k/\eta$ is small enough. If the matter has a uniform gap, $C$ itself tends to zero and hence $\delta/g\to2$. To recover the continuum static trace one needs $\delta=o(k^2)$ and so $C\to2$. In that case all the required response concentrates arbitrarily close to zero energy.

Apply a weak step $-\epsilon Y_A(0)$ to the matter ground state and read the derivative of that operator's expectation at time $T$. Sum over the six separate tests. Integrating the commutator to first order in the drive gives

```math
 C_{\rm step}(T)=\int(1-\cos(uT))\,d\mu(u)
 \le \tfrac12(\eta T)^2 C+2\mu([\eta,\infty)).
```

If $C$ stays bounded, every fixed deadline gives vanishing response, uniformly from zero to that deadline. Suppose $C\to2$ and the step response is at least a fixed positive number $c$. Use $\eta=d/(1+T)$ with a sufficiently small fixed $d$ so the first term is at most $c/2$. Then

$$
 1+T\ \ge\ c'\min(\beta^{-1/12},k^{-1/3})
$$

for sufficiently large $L$, with $\beta^{-1/12}=+\infty$ at zero. Indeed at least one of $\beta^{1/3}(1+T)^4$ and $k^2(1+T)^6$ must exceed a positive constant. If the shell condition fails, $1+T$ is already of order $1/k$ or larger. This is a lower bound. It does not give the optimum waiting time.

For other waveforms the unweighted spectral mass $\sum_{A,r}|\langle r|Y_A(0)|0\rangle|^2$ tends to zero if $C$ is bounded. Below $\eta$ it is at most $\eta C/2$. Between $\eta$ and fixed upper energy $D$ it is bounded by $D\mu([\eta,\infty))/2$. Above $D$ it is at most a constant divided by $D$. The last estimate follows from the uniform first moment $\langle[Y_A(0),[K,Y_A(0)]]\rangle/2$, equal to the energy-weighted sum by the eigenbasis. Only order $V$ overlapping triples of local terms enter and the normalization divides by $V$. Let $L$ grow first, then $\eta$ decrease and $D$ grow. Cauchy–Schwarz now bounds each time-dependent ground commutator of the six probes by twice the unweighted mass. Integrating against an envelope of bounded time integral of its absolute value gives vanishing response. This includes cross-readings.

## 6. What this excludes

The conclusion concerns the actual contribution of those matter probes to the static correction. It does not prevent someone who knows the equations from calculating a static coefficient immediately. Nor does it bound arbitrary strong driving, a different measurement, a prepared excited material, or a law including direct second-order source terms. The product ground state at flat lapse, the local coupling, the absence of cancelling contributions and the arithmetic starting field are substantive assumptions. A clock inside the system still needs a physical reason to have those properties.

The proof uses no perturbative treatment of interactions inside $K$. The [explicit examples](Soft.md) have a fixed pin, which is why the locality proof allowed broken translation symmetry. Matching all six static coefficients need not suffice for a propagating wave or a finite-amplitude response. The [photon calculation](Photon.md) and [amplitude test](Amplitude.md) examine these limits separately.

The [Lean checks](Deadline.lean) cover scalar consequences and finite inequalities. The spectral, locality and limit arguments above are on paper. The [numerical replay](deadline.txt) checks the shell calculation in synthetic examples. No physical experiment has been performed.
