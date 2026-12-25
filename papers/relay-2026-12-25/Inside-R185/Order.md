# Does a second-order quantum constraint give the same records?

**Daniel John Murray · Bounded Observer · R185 · Ordering and boundary conditions**

[Guide](README.md) · [Main](Main.md) · [Two crossings](Return.md) · [Rational replay](order.py) · [Transcript](order.txt)

The two-qubit correlation in [Two crossings](Return.md) survives two explicit ways of reading a second-order constraint. The predicted win probability stays above **0.98**. In a different regime of the same gravitational model the probability of finding a marker at its last position differs by more than **0.18** between prescriptions. Both results concern ideal observations at specified scales.

This comparison separates three decisions. Which constraint is quantized? Which solutions describe preparation? Which physical observable reads the internal record at a given scale? A positive inner product by itself cannot answer all three.

## 1. What makes the square-root phases exact?

Work on a compact interval $`0<a_0\le a\le a_1`$ with a finite matter system and a common eigenbasis of all $M(a)$. In a channel of positive energy $m(a)$ set
$$
 \omega(a)=2\sqrt{a m(a)/\alpha}/\hbar .
$$
Assume twice continuous differentiability. Multiplying the classical constraint of [Main](Main.md) by $-4a/\alpha$ gives $p_a^2-\hbar^2\omega^2=0$. Reduction on the expanding branch gives phase $`\exp(-i\int\omega\,da)`$. Alternatively, a family of real Wheeler–DeWitt equations for the rescaled constraint is
$$
 a^{-p}(a^p\psi')'+\omega^2\psi=0,\qquad
 u=a^{p/2}\psi,\qquad
 u''+(\omega^2+c/a^2)u=0,\qquad c=p(2-p)/4 .                    \tag{1}
$$
Primes here denote scale derivatives. Flat ordering in $a$ gives $p=0$. Flat ordering in $\log a$ after rescaling the classical equation to that coordinate gives $p=1$. Multiplication by a function of $a$ before quantization is a choice.

The conserved current is
$$
 J=\tfrac i2(\bar u u'-\bar u' u)=\tfrac i2 a^p(\bar\psi\psi'-\bar\psi'\psi).
$$
It is positive for a constant-frequency wave $e^{-i\omega a}$. A bare reduced phase leaves a residual $-i\omega' u$ in the flat equation. To compare at unit current allow a real correction $Q(a)$ in place of $c/a^2$. Any solution with $J=1$ is nonzero and, up to a constant phase, has the form $`u=r^{-1/2}\exp(-i\int r\,da)`$ with $r=|u|^{-2}$. Substitution gives
$$
 \omega^2+Q=r^2+\frac{r''}{2r}-\frac34\left(\frac{r'}r\right)^2.
$$
Thus the unique real correction giving the **specified channel phase at every scale** is

```math
 Q_*=\frac{\omega''}{2\omega}-\frac34(\omega'/\omega)^2 .         \tag{2}
```

With this correction, choose the branch $u'=(-i\omega-\omega'/(2\omega))u$ at launch. Multiplying the slice values by $\sqrt\omega$ then recovers the reduced evolution exactly. This is an explicit equivalence with a matched branch and observables. Matching each phase is stronger than matching the physical predictions, since a common phase drops out. The extra term in the momentum-squared constraint has order $\hbar^2$ at fixed classical energies.

For the matter law from R184, Scale §3, $M=H_0/a+K/a^3$, let $E,\kappa$ be the joint eigenvalues of $H_0,K$. Write
$$
 \omega^2=k^2+\gamma/a^2,\quad k^2=4E/(\alpha\hbar^2),\quad
 \gamma=4\kappa/(\alpha\hbar^2),\quad z=\gamma/(k^2a^2+\gamma).
$$
Then $`a^2Q_*=z(6-5z)/4`$. A pure constant frequency has $`Q_*=0`$. A pure inverse-scale frequency has $`a^2Q_*=1/4`$. When $k^2,\gamma>0$ this function varies with $a$, so no constant $p$ gives the exact channel phase on an open interval by this construction.

## 2. Two ways to define the record

Use the instantaneous boundary coordinates for the rescaled field

```math
 A=\tfrac12(\sqrt\omega\,u+i u'/\sqrt\omega),\qquad
 B=\tfrac12(\sqrt\omega\,u-i u'/\sqrt\omega).
```

Here $J=|A|^2-|B|^2$. For real coefficients complex conjugation exchanges $A,B$ with their conjugates. Hence

```math
 \binom{A_1}{B_1}=
 \begin{pmatrix}m_T&\bar n_T\\n_T&\bar m_T\end{pmatrix}
 \binom{A_0}{B_0},\qquad |m_T|^2-|n_T|^2=1 .                      \tag{3}
```

Indices 0 and 1 mean the two ends of the interval. The boundary coordinates in (3) have no derivative correction of the kind used after (2).

**Transmission.** Take incoming data $(A_0,B_1)$ and read outgoing data $(B_0,A_1)$. Current conservation gives equal sums of squared moduli on the two sides of this map. Invertibility in (3) makes the map unitary in that positive flux norm. Put $A_0=1,B_1=0$ for a unit incoming expanding wave with no wave incident from the far end. Then
$$
 B_0=\rho=-n_T/\bar m_T,\qquad A_1=t=1/\bar m_T,\qquad
 |\rho|^2+|t|^2=1 .
$$
For unit matter input $v$ the transmitted amplitudes are $t_j v_j$ in channels $j$. The sum of squared moduli is the probability of transmission. Normalize these amplitudes to read the matter conditional on expansion through the far end. This prescription treats the two ends as ports and permits return flux.

**Positive-current Cauchy data.** Instead take $A_0=1,B_0=0$ in each channel to define solutions $u_j$. Their span has a positive inner product from the polarization of the total current, equal to $\sum_j \bar v_j w_j$ on preparation amplitudes. One possible isometry onto matter at a slice is the polar part of evaluation,

```math
 U_a v=\big(u_j(a)v_j/|u_j(a)|\big)_j .
```

Pull an internal effect $O$ back to $U_a^\dagger O U_a$ on solutions. The experiment is unconditioned in this prescription. Multiplication by a scale-dependent channel unitary could impose different phase readings. That would change the identification of the observable.

The two rules are conditional definitions of quantum experiments on a finite interval. Neither assumes a unique choice of physical solutions on $`0<a<\infty`$. A reflecting endpoint enforcing zero net flux would require separate analysis. For background on inner products and observables see [Mostafazadeh](https://arxiv.org/abs/gr-qc/0306003). For dependence on the chosen internal clock in quantum cosmology see [Gielen and Menéndez-Pidal](https://arxiv.org/abs/2109.02660).

## 3. A finite error estimate

Define

```math
 x(a)=\int_{a_0}^a\omega(s)\,ds,\qquad u=\omega^{-1/2}\chi(x),\qquad
 b=\omega'/(2\omega^2),\qquad f=(c/a^2-Q_*)/\omega^2 .
```

Equation (1) becomes $\chi_{xx}+(1+f)\chi=0$. Put $`D=\int_0^{x_1}|f|\,dx`$ and $`M_*=(1+|b_0|)\exp D`$. To calculate the first column of (3) take $\chi(0)=1,\ \chi_x(0)=-i+b_0$. The exact integral equation is

```math
 \chi(x)=e^{-ix}+b_0\sin x-\int_0^x \sin(x-y) f(y)\chi(y)\,dy .
```

Iteration bounds $`|\chi|\le M_*`$ by the exponential series, and $`|\chi-e^{-ix}|\le |b_0|+DM_*`$. At the exit,
$$
 A_1,B_1=\tfrac12\big[\chi\ \pm i(\chi_x-b_1\chi)\big].
$$
The sine and cosine kernels combined as $\sin s\pm i\cos s$ have modulus one. Therefore

```math
 |m_T-e^{-ix_1}|,\ |n_T|\ \le\
 \epsilon=\tfrac12\big[|b_0|+(D+|b_1|)M_*\big].                    \tag{4}
```

Since $|m_T|\ge1$, both $|\rho|$ and $|t-e^{-ix_1}|$ are at most $\epsilon$. Use uniform channel bounds with $\epsilon<1$. For unit input the transmitted norm is at least $\sqrt{1-\epsilon^2}$. Normalization costs at most $\epsilon^2$ more in vector norm. Thus the conditional output lies within $\epsilon+\epsilon^2$ of the reduced output. For the polar Cauchy rule the normalized phase differs by at most $`2(|b_0|+DM_*)`$, using the reverse triangle inequality. All these vector estimates bound absolute differences in event probabilities, since pure-state trace distance is bounded by vector distance.

## 4. Two crossings survive the change of equation

Take [Two crossings, §3](Return.md) on $[1,2]$ with $\omega_l=\lambda\sqrt{q_l}$, $\lambda=165325$, $l=0,1,2$ logical ones. Write $q_l=A+B/a+C/a^2$ where
$$
 A=16561/2088+l,\qquad B=248833/14964-3l,\qquad C=1531441/363636+2l .
$$
The three coefficients are positive. The launch and exit frequencies each agree across all logical alternatives. The common values of $q_l(1),q_l(2)$ exceed 28 and 17 respectively, and $q_l$ decreases. Thus both boundaries can use a single local choice of frequency independent of the logical state.

For $q=q_l$,
$$
 4qq''-5(q')^2=\frac{8AB}{a^3}+\frac{24AC+3B^2}{a^4}
                +\frac{12BC}{a^5}+\frac{4C^2}{a^6}>0.
$$
Consequently $`Q_*/\omega=(4qq''-5(q')^2)/(16\lambda q^{5/2})`$ is positive. Bounding it from above by $q''/(4\lambda q^{3/2})$ gives
$$
 |b|=\frac{|q'|}{4\lambda q^{3/2}},\qquad
 D\le\frac{q'(2)-q'(1)}{4\lambda\cdot17\cdot4}+\frac{|c|}{8\lambda}.
$$
The last term uses $\int_1^2 a^{-2} da=1/2$. The uniform bounds for $|b_0|$, $|b_1|$ and the first term in $D$ are $2.93,1.16,4.97$ respectively in units of $10^{-7}$. Applying (4) with $\exp D\le(1-D)^{-1}$ gives

| Ordering | Amplitude error $\epsilon$ below | Reflection probability below | Polar output norm error below |
|---|---:|---:|---:|
| Flat in $a$ | $5\cdot10^{-7}$ | $2.5\cdot10^{-13}$ | $1.6\cdot10^{-6}$ |
| Any $\lvert c\rvert\le1/4$, including flat in $\log a$ | $6\cdot10^{-7}$ | $3.6\cdot10^{-13}$ | $2\cdot10^{-6}$ |

Take the equal product input of [Two crossings](Return.md). Use its notation $\Phi_l=x_l(2)$, $L=\Phi_1-\Phi_0$ and $\Delta=2\Phi_1-\Phi_0-\Phi_2$. The [independent rational calculation](order.py) gives $-6\cdot10^{-6}<\Delta-\pi<0$ and $`0<L+448\pi<0.282`$. Set $d_l=e^{-i\Phi_l}$. The state
$$
 \tfrac12(d_0,d_1,d_1,-d_1^2/d_0)
$$
is maximally entangled since its two coefficient rows are orthogonal and equally long. Only the final entry differs from the reduced output, by less than $3\cdot10^{-6}$. Squaring the total vector error bounds infidelity to this state. For $|c|\le1/4$ the conditional transmitted infidelity is below $1.4\cdot10^{-11}$, and the polar infidelity below $2.5\cdot10^{-11}$.

The same conclusion is visible without fitting measurement phases. For the trusted random $X\otimes Z$ or $Z\otimes X$ agreement test in [Two crossings, §4](Return.md) the reduced probability is
$$
 p_{\rm win}=\tfrac12+\tfrac14[\cos L-\cos(L-\Delta)].
$$
Each cosine after sign and period adjustment has an argument of absolute value below $0.282006$. Using $\cos s\ge1-s^2/2$ and allowing $2\cdot10^{-6}$ of probability error gives **$p_{\rm win}>0.98$** for both rules. The corresponding separable ceiling is $3/4$ under the stated measurement assumptions. The proof concerns free propagation between the two crossings with ideal internal measurements. [Ports](Ports.md) extends the transfer argument to the four specified noncommuting control pulses. An arbitrary spread of launch and readout scales remains outside both bounds.

**Arithmetic certificate.** Expand $\sqrt q=5(1+y)^{1/2}$ with $y=q/25-1$ and $|y|<1/3$. Each of the first 36 terms is a polynomial in $1/a$ with rational coefficients. Its integral is rational plus a rational multiple of $\log 2$. The absolute binomial coefficients are at most one by their recurrence. The error per phase is at most $5\lambda(1/3)^{36}/(1-1/3)$. Bound $\log2=2\mathrm{atanh}(1/3)$ by the positive series with geometric remainder, and $\pi=16\arctan(1/5)-4\arctan(1/239)$ by alternating intervals. The [replay](order.py) tests inequalities using fractions. Its displayed decimal values are rounded.

## 5. A counterexample outside the small-error regime

The following internal observation separates (1) with $p=0$ from reduction. Use the three-position R184 marker on a fixed $H_0=E$ energy shell, in units $\alpha=4,\ \hbar=1$. Set $E=10^{-20}$ and $g=1/32$. In the basis undoing the controlled gates the marker operator is

```math
 K=g\begin{pmatrix}2&-\sqrt2&0\\-\sqrt2&2&-\sqrt2\\0&-\sqrt2&2\end{pmatrix}.
```

This change of basis leaves each position projector invariant. The marker begins at position zero. Its three channels have $\gamma=0,1/16,1/8$, launch weights $1/4,1/2,1/4$ and signed endpoint products $1/4,-1/2,1/4$ from the eigenvectors. Denote channel multipliers by $z_0,z_1,z_2$ in that order. The unnormalized endpoint amplitude is $(z_0-2z_1+z_2)/4$ and the squared norm is $(|z_0|^2+2|z_1|^2+|z_2|^2)/4$. Reading the endpoint uses the same internal projector in each matter representation.

Use $1\le a\le a_f=e^{5\pi}$ and $k=10^{-10}$, so $ka_f<10^{-3}$.

**Reduction.** Since $0\le\sqrt{k^2+\gamma/a^2}-\sqrt\gamma/a\le k$, channel phases differ in angle by less than $10^{-3}$ from $0,\theta_1=5\pi/4,\theta_2=5\sqrt2\pi/4$ respectively. The ideal endpoint probability is
$$
 \frac{6-4\cos\theta_1+2\cos\theta_2-4\cos(\theta_2-\theta_1)}{16}
 >\frac{6+2\sqrt2}{16}.
$$
Indeed $\theta_2$ is in the fourth quadrant and $\theta_2-\theta_1$ in the second. Allowing $10^{-3}$ of probability error still gives **more than 0.55**.

**Second-order propagation.** In the two positive channels write $s=\log a$, $`u=\sqrt a\,F(s)`$, $w(s)=\sqrt{\gamma+k^2 e^{2s}}$. Then

```math
 F''=C(s)F,\qquad C(s)=1/4-\gamma-k^2 e^{2s},\qquad
 1/9<C(s)\le3/16,\qquad 0\le s\le S=5\pi .
```

Derivatives now refer to $s$. In this region the coefficient in the logarithmic equation gives exponential growth and decay. In the limit $k=0$ the transition between exponential and oscillatory solutions occurs exactly at $\gamma=1/4$ for flat ordering in $a$. This threshold depends on the ordering.

For the first column of (3) the initial data are $F(0)=w(0)^{-1/2}$ and $F'(0)=(-1/2-iw(0))F(0)$. Let $G_1,G_2$ be the real solutions with unit initial value and zero derivative, or zero value and unit derivative, respectively. The integral equation $`G_2(s)=s+\int_0^s(s-y)C(y)G_2(y)\,dy`$ gives $G_2(S)\ge3\sinh(S/3)$ by iteration.

**Transmission.** The imaginary part alone gives

```math
 2|m_T|\ge |m_T+n_T|=\sqrt{w(S)}|F(S)|
 \ge\sqrt{w(S)w(0)}\,G_2(S)\ge\tfrac34\sinh(5\pi/3).
```

Both positive channels have $|t|<0.03$. The zero channel has constant frequency $k$ and transmits with unit modulus. Total transmission is at least $1/4$. Conditional on transmission the zero-channel weight exceeds $1/(1+3\cdot0.03^2)>0.997$ compared with $1/4$ under reduction. The conditional endpoint probability is at most $(1+3\cdot0.03)^2/4$, hence **below 0.30**.

**Polar Cauchy data.** The ratio $R=G_1(S)/G_2(S)$ is the minimum of

```math
 \int_0^S [h'(s)^2+C(s)h(s)^2]\,ds,\qquad h(0)=1,\quad h(S)=0 .
```

Indeed $h=G_1-R G_2$ has these boundaries and solves the Euler equation. Integration by parts gives value $-h'(0)=R$ and the excess for any variation is a nonnegative quadratic integral. For constant $C=v^2$ the minimum is $v\coth(vS)$. Comparing with the two constant bounds gives

```math
 1/3<R\le(\sqrt3/4)\coth(\sqrt3 S/4)<0.44 .
```

The polar phase in either positive channel is therefore
$$
 z=\frac{-b-i}{\sqrt{1+b^2}},\qquad b=\frac{1/2-R}{w(0)}\in(0,2/3).
$$
Thus $-0.56<\Re z<0$ and $-1\le\Im z<-0.83$. With $|z_0-1|<0.001$, the real and imaginary parts of $z_0-2z_1+z_2$ have absolute values below $2.12$ and $1.171$. The endpoint probability is **below 0.37** even without conditioning on successful transmission.

The marker position is an assumed internal effect at the chosen scale. Its implementation can require a reference or an interaction because it need not commute with $K$. The comparison gives distinguishable predictions for that specified effect. A change of matter basis accompanied by a compensating change of effects cannot create a physically different reading. The dependence on preparation, clock and readout in these examples leaves their selection as an additional physical question.
