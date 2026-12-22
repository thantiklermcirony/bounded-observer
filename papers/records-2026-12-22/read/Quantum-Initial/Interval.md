[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Initial/Interval.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can one quantum field support different expansion histories for a whole interval?

[Guide](README.md) · [Field constructions and counterexample](Fields.md) · [Reproduction](Checks.md)

**Research draft for independent mathematical review.** Specify the expansion history first. Then choose a field state that supplies the required mean stress. The cost of this construction is access to arbitrarily short wavelengths, a possibly very short interval, small gravitational coupling in the chosen units and a state tailored to the history.

## 1. Statement and meaning

Use the hypotheses of [Fields §8](Fields.md). On a three-torus of coordinate periods $2\pi$, prescribe any finite family of smooth metrics
$$
 g=-dt^2+h_{ij}(t)dx^i dx^j,\qquad
 h(0)=I,\quad \dot h(0)=2I,\quad\ddot h(0)=I .
$$
Assume $h$ positive definite on a collar of zero. Fix one free real massless minimally coupled scalar, $\Lambda=0$, and a conserved covariant prescription for the renormalized stress independent of the coupling $\kappa$. Fix any finite set of Fourier modes, with common initial pure centered Gaussian covariances compatible with translation and inversion symmetry and the mode product construction of Fields §8. Complete sine–cosine pairs when making that choice. Use the same prescription and canonical normalization throughout.

**Proposed local realization theorem.** For every sufficiently small common $\kappa>0$ there is a $T>0$ and, for each metric, a pure centered homogeneous inversion-invariant Gaussian Hadamard state preserving the specified initial modes such that
$$
 \boxed{G_{\mu\nu}=\kappa\langle T_{\mu\nu}\rangle
      \quad\text{on }(-T,T)\times\mathbb T^3.}
$$
$T$ may depend on every input, including $\kappa$. The state is selected separately on each background. The protected measurements are at the initial time. No claim is made that their later values coincide.

This would let us choose all six independent variations of $h^{(3)}(0)$ with the whole equation holding locally. It concerns the mean equation. [The finite discrimination test](Limit.md) imposes another condition on attempts to interpret the result as a quantum measurement law.

The usual forward question starts from the complete initial state and asks what follows. Relevant comparisons include [Pinamonti and Siemssen on cosmological existence](https://arxiv.org/abs/1309.6303), [Juárez-Aubry and collaborators on the initial value problem](https://arxiv.org/abs/2205.11671) and [Juárez-Aubry on a special class of semiclassical solutions](https://arxiv.org/abs/2412.08402). The argument here addresses the freedom remaining when only finitely many initial modes have been fixed. It gives no nonuniqueness for the complete forward data and asserts no priority.

## 2. Reduce the target to six scalar functions

Write $\mathcal R$ for trace reversal. Take the pure homogeneous Hadamard reference of Fields §8 with the protected modes. Differences of trace-reversed stress for this field are the smooth differences of $`\langle\partial_\mu\phi\,\partial_\nu\phi\rangle`$. Use the six directions

```math
 n\in\{(1,\pm1,0),(1,0,\pm1),(0,1,\pm1)\}.
```

Their dyads are a basis of symmetric matrices, with sum $4I$. Real sine and cosine partners at $Ln$ with identical initial covariances evolve identically and contribute only along $nn^T$ to spatial trace-reversed stress. Inversion makes every mixed component zero. Write $r=2/(2\pi)^3$ for the normalization factor.

For each direction remove from the reference calculation **one** unprotected control pair at a fixed integer $L_0$ beyond the protected list. This subtraction is just bookkeeping. Denote by $X_n(t)$ the coefficient along $nn^T$ of the spatial block of $\mathrm{Ric}-\kappa\mathcal R\langle T\rangle_{\rm ref,remaining}$ and by $Z$ one sixth of the corresponding 00 residual at zero. The prescription and reference are fixed while taking $\kappa$ small. Since $\mathrm{Ric}(0)=\tfrac32\mathrm{diag}(1,1,1,1)$,
$$
 X_n(0)\longrightarrow3/8,\qquad Z\longrightarrow1/4 .
$$
We must supply $X_n(t)$ and $Z$ for each direction using the control and changes to higher pairs. There is no coupling between the resulting six scalar problems once the geometry is prescribed.

For an oscillator $q$ in one pair let $a,c,b$ be its symmetrized covariances of $q,\dot q$ at zero. Set
$$
 A=\kappa r L^2a,\quad C=\kappa r L c,\quad B=\kappa r b .
$$
The spatial coefficient at zero is $A$, the normal coefficient $B$. For the control choose any $A,B$ close to $X_n(0),Z$, respectively, and $C=+\sqrt{AB-(\kappa rL_0)^2/4}$. At sufficiently small fixed $\kappa$ this is a smooth choice with positive radicand. These two parameters will restore exact initial values after every change to the tail.

## 3. What the high frequencies control

Fix a direction, suppress $n$, and put $\omega(t)=\sqrt{n^Th(t)^{-1}n}$, $\Theta=\partial_t\log\sqrt{\det h}$. Use the optical coordinate $`s=\int_0^t\omega(u)\,du`$. The mode equation $\ddot q+\Theta\dot q+L^2\omega^2 q=0$ becomes

```math
 q''+p q'+L^2 q=0,\qquad
 p=\dot\omega/\omega^2+\Theta/\omega,\qquad
 q=\rho y,\quad \rho=\exp\left(-\tfrac12\int_0^s p(v)\,dv\right),
```

$$
 y''+(L^2+V)y=0,\qquad V=-p'/2-p^2/4 .
$$
Primes mean $s$ derivatives. Let $F_L(s)$ be the two-component row taking initial $(y,y'/L)$ to $y(s)$. For any such initial covariance put

```math
 M_L=\kappa r L^2\mathrm{Cov}(y,y'/L)\big|_0.
```

The scaled spatial contribution divided by $\rho^2$ is $F_L M_L F_L^T$. At zero $y=q$ and $\dot q=\sqrt2(y'-p(0)y/2)$, so the scaled normal contribution is $2d_L M_L d_L^T$ with $d_L=(-p(0)/(2L),1)$.

The homogeneous reference from Fields §§6,8 has

```math
 M_L=m_L I+D(e_L),\quad m_L=\kappa r L/(2\sqrt2)+O(1),
 \quad e_L=O(1),\qquad D(a,b)=\begin{pmatrix}a&b\\b&-a\end{pmatrix}.
```

Indeed the principal $qq,vv$ symbols are $1/(2|k|), |k|/2$, with respective errors $O(L^{-2}),O(1)$, and the symmetrized $qv$ entry is $O(L^{-1})$. Here $|k|=\sqrt2 L$. The bounded shift from $q'$ to $y'$ does not affect the leading scalar matrix. The smooth reference adjustment preserves these estimates.

For $L\ge L_1>L_0$ allow a two-vector $z_L$ of real changes. Set
$$
 \delta M_L=D(z_L)+\lambda_L I,\qquad
 \lambda_L=\sqrt{\det M_L+|e_L+z_L|^2}-m_L .
$$
The new matrix is positive and has the same determinant. Since the change of canonical coordinates is fixed and invertible this preserves purity in the original variables. For fixed $\kappa$, on bounded sets of $z_L$,
$$
 |\lambda_L|\le C(|z_L|+|z_L|^2)/L,\qquad
 |\lambda_L(z)-\lambda_L(\tilde z)|\le C|z-\tilde z|/L .
$$
These estimates follow by rationalizing the difference and differentiating the square root. The constants can depend on the radius of the set. No uniformity as $\kappa\downarrow0$ is needed.

## 4. The leading map is a Fourier series and the remainder gains a derivative

Choose a closed patch $I=[-s_0,s_0]$ inside the optical collar with $`0<s_0<\pi/4`$. For real inputs $v$ in the Sobolev space $H^m$ of the circle of period $\pi$, $m\ge1$ integral, make a bounded linear modification $v\mapsto Pv$ equal to $v$ on $I$ and with Fourier modes $`0\le L<L_1`$ all zero. To construct it take the finite real trigonometric basis $\varphi$ of these forbidden frequencies, including the constant. Choose a smooth nonnegative bump $b$ supported outside $I$ and positive on a smaller open arc. Subtract

```math
 b\,\varphi^T\left(\int b\,\varphi\varphi^T\right)^{-1}\int\varphi v .
```

The Gram matrix is strictly positive since a trigonometric polynomial vanishing on the arc is zero. The same map works for every $m$. It may be poorly conditioned. Only finiteness for fixed $L_1$ matters. Let $z_L=(a_L,b_L)$ be the real coefficients of $Pv$ in the basis $\cos(2Ls),\sin(2Ls)$. Then

```math
 \sum_{L\ge L_1}L^{2m}|z_L|^2\le C_m\|v\|_{H^m}^2 .
```

In particular the coefficients are absolutely summable even for $m=1$.

**Claim.** On $I$ the normalized change in the sum of high spatial coefficients has the form
$$
 \sum_{L\ge L_1} F_L\delta M_L F_L^T=v+R(v),
 \qquad R:H^m\to H^{m+1}(I)
$$
with $R$ Lipschitz on bounded sets. The normal change at zero is a scalar Lipschitz function on bounded sets of $H^1$. At intermediate finite regularity we use these expressions only as functions of sequences. We will check the Hadamard property after obtaining smoothness.

**Proof.** Put $e=(\cos Ls,\sin Ls)$, $e^\perp=(-\sin Ls,\cos Ls)$, and $`J(s)=\tfrac12\int_0^s V(u)\,du`$. The row equation gives

```math
 F_L=e-L^{-1}\int_0^s\sin(L(s-u))V(u)F_L(u)\,du
     =e+L^{-1}J e^\perp+U_L,\qquad
 \|\partial_s^k U_L\|_\infty\le C_k L^{k-2} .
```

For the estimate, the integral equation gives a uniform bound on $F_L$ and $F_L-e=O(L^{-1})$. Replacing $F_L$ in the integral by $e$ thus makes an error $O(L^{-2})$, with derivative $O(L^{-1})$. The trigonometric products give the displayed $J$ term and integrals with phase $L(s-2u)$. Integration by parts once in $u$ bounds the latter contributions by $O(L^{-2})$ and their first derivatives by $O(L^{-1})$, including endpoint terms. For higher derivatives substitute the approximation into the ODE. Its residual is $L^{-1}(J''+VJ)e^\perp$ since $2J'=V$. Differentiating the remainder equation inductively yields the stated bounds.

Now $e D(z_L)e^T=a_L\cos(2Ls)+b_L\sin(2Ls)$. The sum equals $v$ on $I$. The next term is $2J/L$ times $e^\perp D(z_L)e^T$, with the same frequencies and rotated coefficients. Its sum belongs to $H^{m+1}(I)$ by Fourier orthogonality on the circle followed by restriction and multiplication by $J$. For the scalar shift, $ee^T=1$ and $e^\perp e^T=0$, so the leading correction is just $\sum\lambda_L$, constant in $s$. The remaining terms differentiated $k\le m+1$ times are bounded termwise by
$$
 C_m L^{k-2}(|z_L|+|\lambda_L|).
$$
They are absolutely and uniformly summable since $\sum L^{m-1}|z_L|\le(\sum L^{-2})^{1/2}(\sum L^{2m}|z_L|^2)^{1/2}$. The same estimates on differences prove the Lipschitz assertion. The normal change $2\sum d_L\delta M_L d_L^T$ converges and is Lipschitz by absolute summability. This proves the claim.

## 5. A short interval gives a contraction

Work on the closed ball of sufficiently small positive radius $\epsilon$ in the real $H^1$ subspace $v(0)=0$. Denote by $P_0(v)$ and $N_0(v)$ the initial high spatial and normal changes from §4. Both vanish at $v=0$. Choose the control in §2 with
$$
 A=X_n(0)-P_0(v),\qquad B=Z-N_0(v).
$$
Small $\epsilon$ keeps these choices within the strict positivity region. Let $K(v,s)$ be the resulting control spatial coefficient divided by $\rho^2$. It is smooth in $s$ and depends Lipschitz continuously on $v$ in every fixed $C^k$ norm on $I$, since the mode number is fixed. Write
$$
 F(v,s)=K(v,s)+R(v)(s)-X_n(t(s))/\rho(s)^2 .
$$
The normalized residual is $v(s)+F(v,s)$. The initial adjustment gives $F(v,0)=0$ for every $v$ in the ball. By §4 and one-dimensional Sobolev embedding, $F$ is bounded and Lipschitz from that ball to $C^1(I)$.

Let $\chi$ be smooth, supported in $(-1,1)$, equal to one on $[-1/2,1/2]$. For $`0<\delta<s_0`$ extend the following map by zero around the rest of the circle,
$$
 \mathcal T v=-\chi(s/\delta) F(v,s).
$$
If $f(0)=0$, then on the support $`|f|\le\delta\|f'\|_\infty`$. Both terms of the product derivative are bounded by a constant times $`\|f'\|_\infty`$. The support length is at most $2\delta$. Consequently

```math
 \|\chi(\cdot/\delta) f\|_{H^1}\le C\sqrt\delta\,\|f'\|_\infty .
```

Apply this both to $F(v)$ and to $F(v)-F(w)$. For small enough $\delta$ the map takes the closed ball to itself and has Lipschitz constant below $1/2$. Its fixed point satisfies the required equation on $|s|\le\delta/2$.

At this fixed $\delta$, membership of the fixed point in $H^m$ implies membership in $H^{m+1}$ by §4 and the smooth cutoff. Induction gives smoothness. The coefficients of $Pv$ are rapidly decreasing. So are the shifts $\lambda_L$. Undoing the initial matrix scaling and coordinate change costs at most polynomial powers of $L$. The resulting covariance change on the three-torus is smooth, including the finitely many control replacements. The positive pure mode matrices define a pure product Gaussian state by the one-particle argument in Fields §10. Smooth Cauchy differences propagate smoothly, preserving the Hadamard condition. The fitted series are now genuine changes in the renormalized stress.

## 6. Close the remaining component

Intersect the six time intervals, then the finitely many metric intervals. Their intersection contains an open collar of zero. Let $E=\kappa\mathcal R\langle T\rangle-\mathrm{Ric}$. Its spatial block vanishes on this collar, its mixed block vanishes by symmetry, and $E_{00}(0)=0$. Thus $\mathcal R E$ has energy density and isotropic pressure both equal to $E_{00}/2$. Conservation of $\mathcal R E$ gives
$$
 \dot E_{00}+2\Theta E_{00}=0.
$$
The unique solution with zero initial value vanishes throughout the collar. This proves the proposed statement under the specified assumptions.

## 7. What the result permits and costs

Consider $h_\pm(t)=(1+2t+t^2/2)I\pm t^3 D$ for any fixed symmetric $D$. Both are positive on a sufficiently small collar. They have the same initial spatial metric, expansion and acceleration, and can agree on every mode in a preselected finite list. Yet their third derivatives differ by $12D$. A stronger example replaces $t^3$ by zero for $t\le0$ and by $\exp(-1/t^2)$ for $t>0$. Even identical past metrics and equality of every metric derivative at zero leave freedom if the full field states can differ. None of this gives two continuations of a single fully specified quantum state.

The construction also works with any smooth prescribed extra **spatial residual** that vanishes initially, by changing the target in §5 and retaining the initial budgets. A flat oscillatory function gives another way to see why the initial derivative test of [Fields §11](Fields.md) is insufficient. For a nonzero prescribed residual one must recompute the normal component by conservation. It generally will not stay zero.

The proof depends on exact control of infinitely many modes and access to the full prescribed metric on a short collar. It provides no preparation protocol, no lower bound on a useful duration, no bound on stress fluctuations, no construction from finite observer axioms and no evidence of realization in nature. The smoothing and fixed-point steps are written mathematics. The [finite checks](../../collection/Quantum-Initial/interval.py) test supporting identities only. A useful challenge for replication is to impose a specified short-wavelength restriction and determine the duration and accuracy still attainable.

## 8. A numerical check using exact mode functions

For an isotropic check set $h=a^2I$ with optical time $ds/dt=\sqrt2/a$ and
$$
 a(s)=\cosh(s/2)+\sqrt2\sinh(s/2).
$$
It gives $\dot a(0)=1$, $\ddot a(0)=-1/2$ and hence the metric data in §1. Here $\rho=1/a$ and $V=-a''/a=-1/4$. Thus $\nu_L=\sqrt{L^2-1/4}$ and $F_L=(\cos(\nu_Ls),L\sin(\nu_Ls)/\nu_L)$. Use $\kappa r=0.01$, control $L_0=1$, and reference high matrices with diagonal $(\kappa r L^2/(2\sqrt2\nu_L),\kappa r\nu_L/(2\sqrt2))$. The initial spatial and normal targets are $3/8,1/4$. Test the **normalized** spatial target given by the original control response plus $0.1s+0.25s^2$. This is a chosen target for one direction. It does not include a numerical computation of the renormalized reference tensor for this metric.

[The check](../../collection/Quantum-Initial/interval.py) uses 24 fixed-point iterations on $2N+1$ uniform samples per period through mode $L=N$. It cancels the constant and both first harmonics away from the central patch, enforces the control constraints and checks the determinant of every replaced covariance. The [log](../../collection/Quantum-Initial/interval.txt) evaluates the remaining error on a separate 1,202-point grid inside the central interval.

| Cutoff $N$ | Largest sampled error, $\delta=0.12$ | Largest sampled error, $\delta=0.06$ |
|---:|---:|---:|
| 128 | $`8.09\,10^{-5}`$ | $`3.24\,10^{-4}`$ |
| 256 | $`8.37\,10^{-7}`$ | $`3.75\,10^{-5}`$ |
| 512 | $`3.82\,10^{-8}`$ | $`4.12\,10^{-7}`$ |
| 1,024 | $`7.22\,10^{-10}`$ | $`1.94\,10^{-8}`$ |

The narrower cutoff is harder to resolve with limited modes. These are floating-point samples. The mathematical existence argument does not rely on grid convergence.

## 9. What a bounded observer could distinguish

Use the two diagonal metrics in §7 with $D_{11}=\beta>0$ the only nonzero entry. Put a freely falling emitter at the origin and a comoving mirror at coordinate distance $d<\pi$ on the first axis. Both worldlines have proper time $t$. In geometric optics, neglecting apparatus, pulse energy and mirror delay, a round trip starting at time zero satisfies
$$
 s=2d=\int_0^{T_\pm}\frac{dt}{\sqrt{1+2t+t^2/2\ \pm\beta b(t)}} .
$$
Here $b(t)=t^3$ or the smooth function flat at zero in §7. Reflection simply reverses the conserved spatial covector component. For any sufficiently short positive path inside the common collar, the plus integrand is strictly smaller after departure. The inverse functions therefore satisfy **$T_+>T_-$**. This is a sign prediction from a single measuring procedure under different states. It requires no future-dependent recalibration.

For $b(t)=t^3$ the integrand difference $f_- - f_+$ is $\beta t^3+O(t^4)$. Integrating and inverting at $T=s+O(s^2)$ gives
$$
 T_+(s)-T_-(s)=\beta s^4/4+O(s^5).
$$
The returned-to-emitted frequency ratio is the integrand at the corresponding return, hence its minus value exceeds its plus value by $\beta s^3+O(s^4)$. These orders are also seen in [the finite model](Model.md), which assumes different sources. For the smooth flat perturbation all derivatives of the return-time difference at zero vanish, although the strict inequality holds at each short positive path. Indeed the two integrands agree to every order at zero and their primitives have common nonzero derivative there.

Under §1, both alternatives have local semiclassical sources that can preserve the same preassigned finite list of initial Fourier modes. This does not guarantee a detectable time gap for an apparatus of given precision. The proof permits the collar to shrink as more modes are protected. The light pulses are ideal probes. Constructing and funding an internal detector, bounding its disturbance and comparing the full input-state overlap remain distinct problems.

## 10. How close can the two complete quantum inputs be?

There is a direct bridge to [the quantum information limit](Limit.md) in the smooth flat example of §9. Given **any** $\eta>0$, the two states on the common initial canonical algebra can be chosen with trace distance below $\eta$, while their ideal predicted return times still differ for a common positive mirror distance. The distance of the mirror may have to decrease with $\eta$.

**Common reference.** The two specified metrics agree for $t\le0$. Choose the homogeneous pure reference of §1 on one metric and propagate its data from a common negative-time slice on the other. Propagation of the Hadamard condition for a smooth globally hyperbolic Klein–Gordon evolution gives a reference on both with identical initial covariances. See [Khavkine and Moretti on Hadamard propagation](https://arxiv.org/abs/1412.5945). All renormalized reference stresses agree at zero by continuity from the shared past. Use the same protected modes, $L_0,L_1$ and sufficiently small fixed coupling. The control at $v=0$ has the same data on both sides. Together with the unchanged higher modes it defines a single baseline state on the common initial algebra.

**Overlap.** Take the ball radius $\epsilon$ in §5 arbitrarily small, with the other constants fixed, reducing the common time interval as needed. The finite set of control covariances differs from the baseline by $O(\epsilon)$. For a high oscillator let
$$
 P_L=M_L^{-1/2}(M_L+\delta M_L)M_L^{-1/2}.
$$
It is positive with determinant one, and $`\|P_L-I\|\le C|z_L|/L`$ because both eigenvalues of $M_L$ grow linearly. For centered pure one-mode Gaussians the squared overlap with the baseline is

```math
 f_L=2/\sqrt{\det(I+P_L)}
     =2/\sqrt{2+\mathrm{tr}\,P_L}.
```

This is the covariance overlap formula of [Model §4](Model.md) after cancellation of the common coordinate transformation. Since $\det P_L=1$, $`\mathrm{tr}\,P_L-2=-\det(P_L-I)`$, so $1-f_L\le C|z_L|^2/L^2$. For each control the analogous deficit is $O(\epsilon^2)$ by the same determinant identity.

The deficits sum to $O(\epsilon^2)$ over the six rays and both partners, by §4. Choose phases with positive overlap with each baseline mode. Products replacing only finitely many factors converge in the incomplete tensor product based at the baseline, since the product of the remaining overlaps tends to one. They realize the desired Gaussian states there, as is checked on finite mode smearings and extended by smooth approximation. In particular their squared overlaps with the baseline are at least $1-O(\epsilon^2)$ by the product inequality. Their mutual trace distance is $O(\epsilon)$ by the pure-state formula and triangle inequality. Restricting to the canonical observables cannot increase it. Taking $\epsilon$ sufficiently small proves the claim.

**Operational consequence.** If no extra sign information is already present in the initial gravity or apparatus data, a single quantum channel cannot turn these inputs into perfectly distinct echo records. Equal priors give success at most $(1+\eta)/2$. An exact sharp return time would give success one for any nonzero separation. Even if only the two predicted mean times are required and the readout is noisy, [Limit §3](Limit.md) gives for at least one standard deviation
$$
 \max(\sigma_+,\sigma_-)\ \ge\
 \frac{|T_+-T_-|\sqrt{1-\eta^2}}{2\eta},\qquad 0<\eta<1.
$$
For a positive separation the ratio of noise to separation can thus be forced arbitrarily high. **No absolute lower bound on clock noise follows** because the gap itself can vanish rapidly. Gravity carrying an independent label, a different state-preparation rule, or a history-dependent device would change the information problem. An ideal metric time need not be an exact apparatus outcome.
