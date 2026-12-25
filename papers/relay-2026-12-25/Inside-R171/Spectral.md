# What one equilibrium mixer can tell us about energy at rest

**R171 · Conditional quantum bridge** · [Guide](README.md) · [Replay](spectral.py) · [Results](spectral.txt)

Send a very weak perturbation into one of two identical systems. Check how much of it reaches each copy. In the model below, a balanced transfer saturating an equilibrium correlation bound has a strong consequence. The energy of a finite displacement and the minimum thermal cost of its measured load are both quadratic. **These two quadratics can differ even in the very same apparatus.** One additional comparison distinguishes them. When they coincide, the measured variables form a closed linear dynamical sector.

This gives a route to rest energies without positing linear response at every finite load. The two-copy experiment needs an account for additive charges. Section 3a gives a four-copy alternative that preserves their sum. The requirements on the mixer are severe. Exact saturation is impossible for a nonzero bounded observable. The finite version in §6 bounds an error and includes a cutoff example.

## 1. What is measured

Use units with $\hbar=k_B=1$. Each complete copy has Hamiltonian $H$, faithful Gibbs state $\gamma=e^{-\beta H}/Z$ at $\beta>0$, and centered Hermitian load observables $Q_i$ with $`V_i=\mathrm{Tr}\,\gamma Q_i^2>0`$. Include the internal measuring device and its energy wherever it contributes. Put $Q(z)=\sum_i z_i Q_i$. We assume finite equilibrium variances and entropy. Write $\Gamma=\gamma\otimes\gamma$.

Use **one and the same unitary** $U$ preserving $\Gamma$. This is equivalent to commuting with the sum Hamiltonian, a stronger condition than preserving its mean. A separately included independent thermal device at the same temperature can be tensored into $\Gamma$ if all tests include it. For each spanning input direction measure

```math
 A_i=U Q_i^A U^\dagger,\qquad Y_i=(Q_i^A+Q_i^B)/\sqrt2,\qquad
 g_i=\frac{\mathrm{Re}\,\mathrm{Tr}\,\Gamma A_iY_i}{V_i}.
```

Superscripts denote copies. This is a symmetrized covariance between the input and the combined output in equilibrium. For bounded observables its numerator is also the first derivative of the output mean of $Y_i$ for input $e^{sQ_i^A/2}\Gamma e^{sQ_i^A/2}$ renormalized to unit trace. An unbounded observable can use bounded spectral truncations in this derivative and then take the variance limit. Ordinary sequential projective measurements can change this covariance. A single pulse height or the mean of the two outputs alone does not supply the statistic.

The test is $g_i=1$ for every basis input. Independence, centering and stationarity give the same squared norm $V_i$ for $A_i$ and $Y_i$. Therefore

```math
 \mathrm{Tr}\,\Gamma(A_i-Y_i)^2=2V_i(1-g_i).
```

At saturation, faithfulness gives $A_i=Y_i$. In particular the transformation law for every joint source follows by linearity. The mixer can act arbitrarily on other inputs consistent with these equations.

For infinite systems use separable Hilbert spaces with trace-class Gibbs states. Assume common cores of finite sums of energy eigenvectors for the observables, real linear combinations, relevant sums with $H$ and their two-copy versions, including the conjugated operators. The zero norm then implies equality on the core and of the self-adjoint closures. Require the differentiations, finite word expansions to second order, pulse energies, entropies and Gibbs tilts below to exist on their stated domains. The tilt domain contains zero and is closed under shrinking along rays. No infinite-volume trace is used.

## 2. Two consequences before any field equation

Let $D(z)=e^{iQ(z)}$. The measured equality implies

$$
 U D^A(z) U^\dagger = D^A(z/\sqrt2)D^B(z/\sqrt2).
$$

**Work.** Let $`W(z)=\mathrm{Tr}\,H(D(z)\gamma D(z)^\dagger-\gamma)`$. Conservation and independent copies give $W(z)=2W(z/\sqrt2)$. Its linear term vanishes by this identity and its constant term is zero. Iterating and expanding at zero gives

$$
 W(z)=\tfrac12 D^2 W(0)[z,z].
$$

Here $D^2 W$ denotes the Hessian. The quadratic coefficient can be calibrated from small pulse work, or from $`-\mathrm{Tr}\,\gamma[Q(z),[Q(z),H]]`$ for the second derivative when the commutators exist. No finite pulse energy was used to impose the scaling relation.

**Commutation.** Set $`B_{ij}=i\,\mathrm{Tr}\,\gamma[Q_i,Q_j]`$, a real skew matrix. The expectation $f(t)$ of the unitary word $D(tz)D(tw)D(-tz)D(-tw)$ satisfies $f(t)=f(t/\sqrt2)^2$ by the same splitting. Multiplying the four second-order expansions gives $f(t)=1+i t^2 z^TBw+o(t^2)$. Iteration gives $f(1)=e^{iz^TBw}$. A unitary with expectation of modulus one in a faithful state equals that phase times identity, as seen by expanding its squared distance to the phase. We have derived the Weyl relation

$$
 D(z)D(w)=e^{i z^TBw}D(w)D(z),\qquad
 D(z)^\dagger Q D(z)=Q+Bz.
$$

Saturation allows $B=0$. To actuate every load by these pulses we now require the **measured** $B$ to be invertible. For $x=Bz$ write the pulse state as $\tau_x$. Its energy increment is $W_P(x)=x^T M_P x/2$ with $M_P$ determined by the small pulse calibration. The metric here comes from work on the apparatus.

The covariance splitting method has relatives in the [quantum Darmois–Skitovich theorem](https://arxiv.org/abs/1902.05298) and [bosonic convolution](https://link.springer.com/article/10.1007/s00220-021-03988-1). Here we begin with a measured saturation under a stationary unitary and keep the distinction between pulse work and thermal cost. No priority claim is intended.

## 3. Is the displaced state the cheapest state?

Use a dimensionless equilibrium source $\lambda$. Write

```math
 \psi(\lambda)=\log\mathrm{Tr}\,e^{\log\gamma+Q(\lambda)},\qquad
 \rho_\lambda=e^{\log\gamma+Q(\lambda)-\psi(\lambda)}.
```

No commutativity of $Q_i$ with $H$ is needed. Transform the **whole exponent** in the joint system using §1. The two output terms act on different copies. Hence

$$
 \psi(\lambda)=2\psi(\lambda/\sqrt2),\quad
 U(\rho_\lambda\otimes\gamma)U^\dagger
   =\rho_{\lambda/\sqrt2}\otimes\rho_{\lambda/\sqrt2}.
$$

As in §2, $\psi(\lambda)=\lambda^T\chi\lambda/2$, where $\chi$ is the static susceptibility at zero. Differentiating the trace exponential and cycling under the trace gives $`x=\mathrm{Tr}\,\rho_\lambda Q=\chi\lambda`$. Require $\chi>0$. In general $\chi$ differs from the ordinary covariance.

**Why the entropy term vanishes.** This is needed to turn a free energy statement into an energy statement. Repeat the split for $N=2^n$ copies. The spectrum with multiplicity of $\rho_\lambda\otimes\gamma^{\otimes(N-1)}$ equals that of $\rho_{\lambda/\sqrt N}^{\otimes N}$. If a separate fixed thermal device was included, the displayed single-step spectral identity still follows by cancellation. Divide traces of each positive integer power by the nonzero trace of that power of the device. The power sums determine the nonzero eigenvalues with multiplicity by successively extracting the largest and its count.

Let $m_\lambda$ count the largest eigenvalue of $\rho_\lambda$. It is a positive finite integer by trace class. Then $m_\lambda/m_0=(m_{\lambda/\sqrt N}/m_0)^N$ for all $N$. Every prime exponent in the rational number on the left is divisible by all $2^n$, so $m_\lambda=m_0$ for every source.

List the logarithmic gaps $\log(p_{\max}/p)$ of positive eigenvalues with multiplicities. These multisets are locally finite and add under tensor products. If the gap lists of $\rho_\lambda$ and $\gamma$ differ, take the first differing gap $d>0$. For each $N$, the first differing gap of $\rho_{\lambda/\sqrt N}$ relative to $\gamma$ must also be $d$. Indeed, in an $N$-fold product the first changed count is multiplied by $N m_0^{N-1}$, since smaller gaps have unchanged counts. On the input side it is multiplied only by $m_0^{N-1}$. The discrepancy at $d$ would therefore be an integer divisible by every $2^n$. This is impossible. Normalization now fixes the identical spectra including the largest eigenvalue. In particular $S(\rho_\lambda)=S(\gamma)$.

**Minimum work.** For any state $\omega$ with these same means and finite energies and entropies, direct subtraction of logarithms gives

```math
 \beta\,\mathrm{Tr}\,H(\omega-\gamma)=
 \tfrac12 x^T\chi^{-1}x+D_{\rm rel}(\omega\Vert\rho_\lambda)
       +S(\omega)-S(\gamma).
```

Here $`D_{\rm rel}(a\Vert b)=\mathrm{Tr}\,a(\log a-\log b)`$ is nonnegative with equality only for identical states. This follows by expanding in the two eigenbases and applying $u\log(u/v)\ge u-v$ to the eigenvalues weighted by squared overlaps. Thus at fixed entropy the minimum energy increment is

$$
 W_T(x)=\tfrac12 x^T M_T x,\qquad M_T=(\beta\chi)^{-1}.
$$

The tilted state realizes it and is unitarily reachable in principle by the spectrum identity. The allowed control hardware or additional conserved charges may prevent that unitary from being implemented.

## 3a. Preserve additive charges with four copies

The two positive output coefficients sum to $\sqrt2$. A device required to conserve the sum of the loads cannot realize that rule without a separate charge account. **Four copies remove this particular conflict.** Use the orthogonal reflection

$$
 R=\tfrac12 {\bf 1}{\bf 1}^T-I_4,\qquad
 a=(-1/2,1/2,1/2,1/2)^T .
$$

Here $a$ is its first column. Every column sums to one and has squared norm one. Use $\Gamma=\gamma^{\otimes4}$ and $Y_i=\sum_b a_b Q_i^{(b)}$ in the same gain test. Test the other three input copies with the other columns to certify conservation of the entire load sum as an operator. An orthogonal copy transformation also preserves every summed quadratic momentum form of the resulting mean loads. For independent canonical oscillators with the same frequencies in each copy, an orthogonal change of the four position coordinates with the same change on conjugate momenta implements this unitary and preserves energy.

Saturation for the first input alone suffices for §§2–4, with the following replacements. A pulse of size $z$ gives one pulse of size $-z/2$ and three of size $z/2$. The work obeys $W(z)=W(-z/2)+3W(z/2)$, with zero derivative at zero by stationarity. After $n$ iterations the $4^n$ Taylor remainders at scale $2^{-n}$ sum to $o(1)$. The same holds for the log partition shift, centered at zero, and for the local logarithm of the commutator expectation, whose linear term is zero. Their quadratic terms remain unchanged.

For the spectrum proof use both source signs. The signed pair of prime exponents of the ratios of top multiplicities at $\lambda,-\lambda$ equals

```math
 \begin{pmatrix}3&1\\1&3\end{pmatrix}
```

times the corresponding pair at half the source strength. The sum and difference are respectively divisible by $4^n$ and $2^n$ for every $n$. Both vanish. If either gap list differs from the equilibrium list, take the first discrepancy across the two signs. Its pair of count differences obeys the same matrix equation, since the common factor $m_0^3$ cancels. A discrepancy at a smaller gap on the half-strength side cannot disappear because the matrix is invertible. Divisibility again excludes any discrepancy. All conclusions about energy and entropy follow. This argument uses four ports to keep a common magnitude and an integer count recursion. It does not assert that four is the minimum.

## 4. One more comparison closes a dynamical sector

Pulse states have entropy $S(\gamma)$, so

$$
 \tfrac12 x^T(M_P-M_T)x=\beta^{-1}D_{\rm rel}(\tau_x\Vert\rho_{\chi^{-1}x})\ge0.
$$

The difference is positive semidefinite because the test holds near zero. Therefore **one pooled comparison** suffices. If the sum of energy excesses over any spanning list of small pulse loads vanishes, $M_P=M_T=M$. Each term is nonnegative and a zero of a semidefinite form lies in its kernel. Rest configurations suffice if they span the coordinates, as do the individual scalar and gauge axes in the canonical field model.

There is also a determinant check. Suppose the restrictions of the two calibrated matrices to each active subspace separately obey $PKP=K$ there with the same nonsingular momentum form $K$. Both restrictions have determinant one by positivity. For positive matrices $P\ge T>0$, the eigenvalues of $T^{-1/2}PT^{-1/2}$ are at least one and their product is $\det P/\det T$. Thus the two restrictions agree. If the active spaces span the load space, positivity of the full difference gives equality everywhere. This check needs two independent flux calibrations.

At equality, $\tau_x=\rho_{\chi^{-1}x}$ for each sufficiently small $x$. Taking operator logarithms yields, with $x=Bz$,

```math
 D(z) H D(z)^\dagger
   =H-x^T M Q+\tfrac12 x^T M x\,I.
```

When the generator derivatives exist, differentiation at zero gives the **closed** equations

$$
 i[H,Q]=B^T M Q .
$$

Thus the observed variables obey linear Hamiltonian dynamics. The symmetrized quadratic $H_Q=\sum_{ij} M_{ij}(Q_iQ_j+Q_jQ_i)/4$ transforms by exactly the same formula. On suitable common domains the residual $H-H_Q$ is invariant under all the displacements. Unobserved degrees of freedom can still have their own dynamics. The experiment does not fix the frequencies in $M$, the number of modes, or any local spatial field equation.

**A failure with a perfect mixer.** Two independent canonical oscillators have energies $\omega_j(q_j^2+p_j^2)/2$ in each copy. Measure only $(q_1+q_2,p_1+p_2)/\sqrt2$. A balanced unitary mixing corresponding oscillators across the two copies preserves energy and saturates the test. For a unit displacement in the first measured coordinate the pulse shifts each oscillator by $1/\sqrt2$. The thermal source instead distributes shifts inversely to the frequencies, by completing the square. The pulse stiffness is the arithmetic mean and the minimum stiffness the harmonic mean. At frequencies 1 and 4 the energies are $5/4$ and $4/5$, leaving an exact gap of $9/20$. The measured coordinate couples in time to the unobserved difference mode. A perfect split alone misses this.

## 5. What is needed to use the rest theorem

For a candidate classical law $F$ suppose the **physical identification** is that, on homogeneous configurations with zero total momentum, the energy above the common vacuum is the measured excess energy of these loads in this very Hamiltonian. Hold other charges and coefficients fixed. Specify whether states are pulse preparations or entropy-constrained thermal minima. If §4 passes these conventions coincide. Simultaneous means of noncommuting observables refer to preparations measured on repeat copies. A sharp joint eigenstate is unnecessary.

For the linear identification $x=y$ with the classical loads, the quantum calibration proposes $E(y)=y^T M y/2$. A nonlinear calibration $x=Y(y)$ gives $E(y)=Y(y)^T M Y(y)/2$ only if the map is independently justified. Fitting an arbitrary change of variables to the candidate energy would make this test circular. The additive vacuum and matching of charges, energy, momentum and work units are indispensable.

Suppose in addition $j(DF)=j(DE)=j(y)$ for the calibrated quadratic momentum map on a compact reference sublevel. A two-sided error bound on the rest set extends to the whole sublevel when $DF\ne-DE$ off rest. To see this, maximize $\pm(F-E)-a E$ with $a>0$ small. At a violating maximum off rest, the derivative must be a nonnegative multiple of $DE$ because all directions decreasing $E$ are allowed. This forces $DF$ proportional to $DE$ with multiplier different from one. Flux forces that multiplier to be $\pm1$, and orientation excludes the negative sign. This is the R170 comparison argument.

These hypotheses are additional physics. In particular conservation of **total** energy of copies does not establish the spatial flux equation of a local field. A mixer acting only on a detached detector can reveal the detector's calibration while saying nothing about the field Hamiltonian. A true internal realization has to include any residual work register and all momentum taken up by the device.

## 6. The finite machine and its error budget

For a bounded nonzero $Q$, the operator norm of $U Q^A U^\dagger$ equals $`\|Q\|`$, whereas $`\|(Q^A+Q^B)/\sqrt2\|=\sqrt2\|Q\|`$ by taking two copies near the same spectral extreme. Thus exact saturation is impossible in a finite Hilbert space. Even the initial test can fail by a tiny margin with large effects on high loads.

Here is a quantitative **pulse-work** substitute for finite systems. Fix one measured generator $Q$, put $A=U Q^A U^\dagger$, $Y=(Q^A+Q^B)/\sqrt2$, $`V=\mathrm{Tr}\,\Gamma A^2`$ and $d^2=2V(1-g)$. For a linear combination of basis generators one can bound $d$ by the sum of their individual defects weighted by absolute coefficients. Let $L$ be the spectral diameter of the full joint Hamiltonian. For $|s|\le |t|$ suppose

$$
 e^{isY}\Gamma e^{-isY}\le C\Gamma .
$$

The reciprocal minimum eigenvalue of $\Gamma$ always suffices in finite dimension and can give a very poor bound. Write $W(t)$ for single-copy pulse work with $e^{itQ}$. In the weighted norm $`\|D\|_\Gamma^2=\mathrm{Tr}\,\Gamma D^\dagger D`$, integrating the derivative of $e^{i(t-s)A}e^{isY}$ gives

```math
 \|e^{itA}-e^{itY}\|_\Gamma\le |t|\sqrt C\,d.
```

Each unitary differs from identity by at most $|t|\sqrt V$ in that norm. In the joint energy basis the energy increase by a unitary $V_0$ equals $`\sum_{ab}p_b(E_a-E_b)|(V_0-I)_{ab}|^2`$, where $p_b$ are equilibrium probabilities. Cauchy–Schwarz on the difference of the two squared amplitudes then gives

```math
 |W(t)-2W(t/\sqrt2)|\le 2L t^2\sqrt{CV}\,d .
```

For a certified local bound $|W'''|\le K_3$ up to the smallest pulse, telescoping $m$ splits yields

```math
 \left|W(t)-\tfrac12 W''(0)t^2\right|
 \le 2mL t^2\sqrt{CV}\,d+\frac{K_3|t|^3}{6\,2^{m/2}} .
```

Here $W'(0)=0$ by stationarity. This estimate is in pulse units. A finite experiment must separately check the actual mean shifts, the source response, and the cost of any unmeasured entropy or leakage. Near saturation alone does not prove the spectrum identity.

### A separate thermal bound

A weak gain defect can also control the log partition shift using **one-copy** state data. For a fixed source direction $v$ set $Q=Q(v)$ and reuse $d$ above. Write $`r(s)^2=\mathrm{Tr}\,[(\rho_{sv}-\gamma)\gamma^{-1}(\rho_{sv}-\gamma)]`$. Define

$$
 P(s)=|s|d\max\left(r(s),r(s/\sqrt2)\sqrt{2+r(s/\sqrt2)^2}\right).
$$

Then $|\psi(sv)-2\psi(sv/\sqrt2)|\le P(s)$. To see this, compare the normalized exponential states of $\log\Gamma+sA$ and $\log\Gamma+sY$. Their log partition shifts are the two terms in the difference. Positivity of relative entropy in both orders sandwiches the difference between the expectations of $s(A-Y)$ in those two states. Its expectation at $\Gamma$ is zero. For either state $\eta$, the absolute expectation is at most

```math
 |s|d\sqrt{\mathrm{Tr}\,[(\eta-\Gamma)\Gamma^{-1}(\eta-\Gamma)]}
```

by Hilbert–Schmidt Cauchy–Schwarz. The first state is the conjugated product of a tilted copy with a reference copy, giving radius $r(s)$. The second is the product of two tilted copies. One plus the squared radius multiplies on products, yielding the second expression in $P$.

Put $D(s)=|\psi(sv)-s^2v^T\chi v/2|$ and $s_k=s/2^{k/2}$. Thus

$$
 D(s)\le 2^m D(s_m)+\sum_{k=0}^{m-1}2^k P(s_k).
$$

A small-source estimate or a third derivative bound supplies the first term. At the actual vector of tilted means $`(x_s)_i=\mathrm{Tr}\,\rho_{sv}Q_i`$ the error in using this quadratic for **energy** obeys

```math
 \left|\beta\,\mathrm{Tr}\,H(\rho_{sv}-\gamma)-\tfrac12 x_s^T\chi^{-1}x_s\right|
 \le D(s)+|S(\rho_{sv})-S(\gamma)|
 +\tfrac12(x_s-s\chi v)^T\chi^{-1}(x_s-s\chi v).
```

This follows by substituting the log density and completing the square. For a predictive use, entropy changes and the mean map need independent data. Low-probability levels make the radius difficult to bound. The estimate therefore quantifies what information has to be retained. It does not supply that information.

### Reproduction

[The calculation](spectral.py) uses Python's standard library. It checks the hidden-mode example and four-port algebra by fractions, then uses two oscillator copies truncated at levels $0,\ldots,N$ with $H=a^\dagger a$, $q=(a+a^\dagger)/\sqrt2$, $p=i(a^\dagger-a)/\sqrt2$ and $\beta=\log 4$. In total occupation blocks up to $N$ the mixer takes creation operators to their normalized sum and difference for transitions inside that range. It is identity on higher blocks. The code verifies orthogonality and energy conservation by block structure, computes the gain defect by transitions and independently by covariance, and compares a pulse $e^{-i h p}$ with a tilt $\lambda=\beta h$ at $h=0.9$.

The [transcript](spectral.txt) uses $d$ as its input label for the pulse size $h$. The gain defect decreases from about 0.089 to $1.4\times10^{-8}$ as the cutoff rises from 2 to 16. The mean and work losses are absolute differences from the untruncated predictions $h$ and $h^2/2$. The relative entropy column compares the pulse and tilt at a common command, which at finite cutoff can give different loads. It does not certify equality at fixed means.

The last table uses the source radii at eight successive splits and the exact model value of the smallest-source defect as input, all evaluated numerically. At cutoff 16 the bound is about 0.0021 for an actual log partition discrepancy near $4\times 10^{-8}$. The finite bound is conservative. The calculations are constructed examples. The general arguments here are analytic and have no Lean or laboratory validation in this study.
