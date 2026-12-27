# One bit can recover a clock that averages to zero

**R268 · Free position records · Daniel John Murray · Paper proof**

[Guide](README.md) · [Walk and notation](Fixed.md) · [Calculation](recover.py) · [Results](recover.txt)

The wave reaches a screen with two alternating colours. Record whether the arrival colour agrees with a prediction painted on the screen. As the clock speeds up, every fixed set of contiguous velocity bins loses the parity signal. The right painting still gives an agreement probability tending to **$1/2+1/\pi$**, about 81.8 percent. One bit survives per trial. The number of changes in the painting has to grow.

## 1 · The experiment

Use the [free walk](Fixed.md) launched from one site with a uniform mixture of its two directions. Measure displacement $X_L$ once at tick $L$, without winding. Use the convention $d\ge0$ and keep $`0<c<1`$ fixed. The R267 one and two tick probabilities determine $p,c,d$ in this model. Assume

$$
s=\sqrt{1-c^2},\qquad a=c\sqrt{1-p},\qquad
d=s\sqrt p\cos\chi,\qquad p\to0,\qquad h=2Ld/s\to\infty .
$$

Thus $h=o(L)$. For displacement $x$ write $u=x/L$ and $Y=(-1)^{L+x}$. Before the launch compute

$$
M=\tfrac12[\arcsin(a+d)-\arcsin(a-d)],\qquad
m=\sin M=\frac{2d}{\sqrt{(1+d)^2-a^2}+\sqrt{(1-d)^2-a^2}} .
$$

We have $m\sim d/s$. Use the following phase for $|u|\le c$ and extend it by the endpoint values outside. It is real for all sufficiently large $L$.

$$
r(u)=\sqrt{1-u^2},\qquad
\Phi_m(u)=2L\left[\arcsin\frac{m}{r(u)}
-u\arctan\frac{um}{\sqrt{r(u)^2-m^2}}\right].
$$

**Recovery theorem.** With either convention for a zero of cosine,

```math
\mathbb E Y\to0,\qquad
\mathbb E[Y\cos\Phi_m(u)]\to\frac12,\qquad
\mathbb E[Y\,\mathrm{sgn}\cos\Phi_m(u)]\to\frac2\pi .
```

The last observable is one binary position question. The value $2/\pi$ is optimal in absolute correlation for masks $W_L(u)$ bounded by one with total variation $o(L)$ on each closed interval inside $(-c,0)$ or $(0,c)$. This class can follow the clock oscillations but excludes simply putting a second copy of the alternating site colours into the mask.

Any mask constant on $o(h)$ contiguous bins gives zero limiting correlation, even with boundaries adapted to the model. Among sign masks achieving the optimum, the least possible leading number of sign changes, before multiplication by $Y$, is

$$
\left[\frac{2(1-s)}{\pi}+o(1)\right]h .
$$

## 2 · The two interfering actions

Let $U_+$ be the actual symbol and $U_-(k)=-U_+(k+\pi)$ its companion with the stay reversed. The positive-real-part eigenvalue of $U_\epsilon$ has phase $w_\epsilon(k)=\arcsin(a\sin k+\epsilon d)$. Work on compact velocity intervals strictly inside $(-c,c)$. For large $L$ there is one stationary point $k_\epsilon$ in $(0,\pi)$ solving $w_\epsilon'=u$, and one in $(-\pi,0)$. This follows by perturbing the two simple roots at $p=0$. Define $S_\epsilon=w_\epsilon(k_\epsilon)-u k_\epsilon$. Reflection $w_\epsilon(-k)=-w_{-\epsilon}(k)$ gives action $-S_{-\epsilon}$ on the other branch. Both branches have the same action difference.

For clarity, write the positive-sine momenta as $\kappa\pm\xi$ and their phases as $\alpha\pm\beta$. Taking sums and differences in $\sin w=a\sin k\pm d$ and $u\cos w=a\cos k$ gives

```math
\begin{aligned}
\sin\alpha\cos\beta&=a\sin\kappa\cos\xi,&
\cos\alpha\sin\beta&=a\cos\kappa\sin\xi+d,\\
u\cos\alpha\cos\beta&=a\cos\kappa\cos\xi,&
u\sin\alpha\sin\beta&=a\sin\kappa\sin\xi.
\end{aligned}
```

Consequently $\tan\xi=u\tan\beta$, $d=r^2\cos\alpha\sin\beta$ and $a^2=(1-r^2\sin^2\beta)(1-r^2\cos^2\alpha)$. Thus $r^2\sin^2\beta$ is the small root of $z^2-(1+d^2-a^2)z+d^2=0$, since $\beta\to0$ and the other root tends to $s^2$. It equals $m^2$. Taking branches near zero gives $L(S_+-S_-)=2L(\beta-u\xi)=\Phi_m$. This identity for the stationary actions is exact. At rest the phase is $2LM$.

## 3 · A limit valid for moving masks

For every mask in the variation class of §1,

```math
\mathbb E[Y W_L(X_L/L)]=\int_{-c}^c W_L(u)\cos\Phi_m(u)\,\mu_c(du)+o(1),
\qquad \mu_c(du)=\frac{s\,du}{\pi(1-u^2)\sqrt{c^2-u^2}}.
```

Ordinary weak convergence alone would not justify a changing mask. Here is a direct argument. Let $P_\epsilon$ project onto the eigenvalue $e^{iw_\epsilon}$. The two launch columns at site $x$ form the matrix $A_+(x)+Y A_-(x)$, where

```math
A_\epsilon(x)=\int_{-\pi}^\pi e^{iL(w_\epsilon(k)-uk)}
P_\epsilon(k)\,\frac{dk}{2\pi}.
```

Indeed translating the negative-real-part band by $\pi$ gives precisely the companion positive band and the sign $Y$. Position probability is the squared Hilbert-Schmidt norm divided by two.

Restrict first to closed intervals avoiding $0,\pm c$ inside the support. Each stationary root contributes

```math
\frac{e^{iL(w_\epsilon(k)-uk)+i\pi\,\mathrm{sgn}(w_\epsilon''(k))/4}}
{\sqrt{2\pi L|w_\epsilon''(k)|}}\ P_\epsilon(k)
```

with total remainder $O(L^{-1})$ uniform there. The gap and root curvatures stay bounded away from zero and all needed derivatives are uniformly bounded. The local quadratic change of variable in [Fixed §4](Fixed.md) therefore has uniform bounds on these patches. On the nonstationary complement integrate by parts. The probability error summed over the intervals is $O(L^{-1/2})$.

At $p=0$ denote the positive root by $k_0(u)$. The derivative of each stationary action in $u$ is minus its momentum. In the squared amplitude, all unwanted oscillations have successive lattice phase increments tending, modulo $2\pi$, to one of $\pi,\ \pm2k_0,\ \pi\pm2k_0$. These stay away from zero on the chosen intervals. The increments have bounded total variation since the action derivatives are uniformly smooth. Dividing successive exponential differences by $`e^{i\,\mathrm{increment}}-1`$ and summing by parts bounds each unwanted sum by $`O((1+\mathrm{Var}\,W_L)/L)`$. This applies both to ordinary probability and to probability multiplied by $Y$.

In ordinary probability the surviving terms are the four separate squared amplitudes. After multiplication by $Y$ they are the two same-branch cross terms and their conjugates. The paired projectors converge to the same rank-one projector and the curvature signs match. Each branch then contributes $\cos\Phi_m/(2\pi L|w_0''(k_0)|)$ to the latter sum up to $o(1/L)$, where $w_0=\arcsin(c\sin k)$. The ordinary case replaces the cosine by one. The two branches together give the stated density since $|w_0''|=(1-u^2)\sqrt{c^2-u^2}/s$. Riemann replacement costs $`O((1+h+\mathrm{Var}\,W_L)/L)`$ because $\Phi_m/h\to r$ with two derivatives. Finally $\mu_c$ is a probability, the pushforward of uniform momentum under $w_0'$. The ordinary calculation with unit weight exhausts its mass as the removed neighbourhoods shrink. This bounds the discarded part for every bounded mask, including all sites outside the limiting support.

## 4 · Resolution and memory

Away from zero and the endpoints, $|\Phi_m'|$ is bounded below by a positive constant times $h$ and $\Phi_m''=O(h)$. Integration by parts kills every fixed nonzero Fourier harmonic. Hence the phase modulo $2\pi$ becomes uniform, also with continuous velocity weights. Applying this to cosine, cosine squared and absolute cosine proves §1 and the optimality bound by $|W_L|\le1$. The sign mask is admissible since its variation is $O(h)$. For a mask on $N$ contiguous bins the same integral is $O((1+N)/h)$ on each retained interval. Removing the cutoffs proves the zero result for $N=o(h)$.

The phase is monotone on either side of zero, with derivative $-2L\xi$. Its drop from zero to $c$ is $h(1-s)+o(h)$, proving the upper count of sign changes. For the lower bound orient an optimal mask to have positive correlation. Its integrated loss against $|\cos\Phi_m|$ tends to zero. On any retained interval, each successive crest of alternating sign has a central portion with $|\cos\Phi_m|\ge1/2$ of width at least a constant times $1/h$. The density there is bounded below. Only $o(h)$ such portions can lack even one point of agreement. Each adjacent pair of agreeing portions forces a sign change. Deleting one portion loses at most two such pairs. Summing the phase drops and exhausting both halves proves the lower count. Any subsequence with a smaller leading count would have variation $O(h)$, so §3 would apply.

These are changes in a spatial mask. For a mask specified only on lattice sites use its step extension between them. A formula can generate the changes without storing one threshold per change. A fixed recorded bit does not pay for computing that formula, retaining site parity, timing the readout or calibrating $m$. Given parity separately, position error $o(L/h)$ suffices since the phase error then vanishes uniformly on the clipped range and the fraction near a sign boundary tends to zero. For that last statement the ordinary probability argument of §3 applies to any fixed-width periodic phase window, whose mask has variation $O(h)$. A blur over neighbouring sites can lose parity itself.

## 5 · When the simpler prediction fails

The leading filter $\cos(hr)$ works when $hp\to0$. For a bright stay $\chi=0$ this includes $1\ll h\ll L^{2/3}$. It has a sharp transition. Write $\rho=d^2/(s^2p)\in[0,1]$. Uniformly with two derivatives on $|u|\le c$,

```math
\begin{aligned}
m&=\frac d s\left[1-\frac{c^2}{2s^2}(1-\rho)p+O(p^2)\right],\\
\Phi_m-hr&=hp\,F_\rho(u)+O(hp^2),\\
F_\rho(u)&=-\frac{c^2}{2s^2}(1-\rho)r+
\frac{\rho(1-2u^2)}{6r}.
\end{aligned}
```

The first line follows from the quadratic in §2. For the second, the derivative of $\Phi_m/(2L)$ in $m$ is $\sqrt{r^2-m^2}/(1-m^2)$. Expanding and integrating gives $mr+m^3(1-2u^2)/(6r)+O(m^5)$.

By the cosine product formula the sum phase averages to zero. If $hp\to\lambda<\infty$ and $\rho\to\rho_0$, the remaining correlation tends to

```math
\lim\mathbb E[Y\cos(hr)]=\frac12\int\cos(\lambda F_{\rho_0}(u))\,\mu_c(du).
```

If $hp\to\infty$ the simpler correlation tends to zero. On every subsequence take a further one where $\rho$ converges. The phase difference divided by $hp$ tends smoothly to a nonconstant combination of $r$ and $1/r$ with only finitely many stationary points. Remove small neighbourhoods of those points and integrate by parts. This works without requiring $hp^2\to0$.

## 6 · Calibration and trials

For the exact phase filter, $2L|\widehat m-m|\to0$ suffices. More generally if $2L(\widehat m-m)\to z$ finite, the sign correlation becomes $`(2/\pi)\int\cos(zr)\,d\mu_c`$. This follows from uniform phase averaging with the slowly varying shift $zr$ and the first cosine coefficient of the square wave. If $\widehat m/m\in[1/2,2]$ but $L|\widehat m-m|\to\infty$, the sign correlation vanishes. Approximate the square wave in mean absolute error by a trigonometric polynomial with only odd cosine harmonics, using its evenness and sign reversal after a half turn. This approximation works here by uniform phase averaging for $\Phi_{\widehat m}$. Harmonics of order three and above against the true cosine have phase derivatives of order $h$ away from zero, since $3\widehat m/m\ge3/2$. The first difference phase divided by $2L(\widehat m-m)$ tends smoothly to $r$ by the derivative formula. This proves the claim by the same cutoff argument.

Thus two promised relatively close clock settings with diverging accumulated difference can be distinguished with a bounded number of independent launches at fixed confidence, using the mask for the first. For large enough $L$ the two means lie on opposite sides of $1/\pi$ by at least $1/(2\pi)$. The sample mean from $n$ trials has variance at most $1/n$, giving either error at most $4\pi^2/n$. This counts readout trials under known settings and supplies no finite onset bound or calibration budget.

## 7 · How many settings must the apparatus distinguish?

Suppose the only information from calibration reaching the detector is the choice of one of $K_L$ sign masks. Each can use the known $c,L$ and the observed position. Require the variation condition of §1 uniformly over the catalogue. Consider the bright family $\chi=0$ with $m\in[m_0,2m_0]$, $m_0\to0$, $Lm_0\to\infty$. All these settings exist since the small quadratic root is $m^2=p$ for small bright stays.

**Catalogue bound.** To attain absolute correlation $2/\pi+o(1)$ uniformly over that interval with perfect selection, it is necessary and sufficient that

$$
\frac{K_L}{Lm_0}\longrightarrow\infty .
$$

For sufficiency space the $K_L$ matched masks evenly in $m$ and use the nearest one. The phase error vanishes. For necessity, an optimal mask oriented for positive correlation at $m$ must approach $\mathrm{sgn}\cos\Phi_m$ in mean absolute error under $\mu_c$. Indeed the loss in §4 controls disagreements where $|\cos\Phi_m|$ exceeds any fixed small threshold, and the remaining weight tends to zero as the threshold decreases. If the same mask also works at $m'$, §3 lets us replace it there by this matched mask at negligible cost, up to an overall sign. By §6 this is impossible unless $L|m'-m|\to0$. For a finite nonzero offset $z$ the absolute integral of the shift factor in the correlation formula is strictly below one because $r$ varies continuously. For diverging offsets the correlation vanishes.

Thus the largest diameter of parameters served by one catalogue entry is $o(1/L)$, by taking a violating sequence of pairs otherwise. Covering an interval of length $m_0$ proves the bound. The one-bit outcome can therefore coexist with a selector requiring at least $\log_2(Lm_0)$ bits plus a diverging margin for vanishing loss. This concerns a digital choice among predetermined masks. A continuously tuned apparatus has a precision requirement instead.

## 8 · Check on finite waves

The [replay](recover.py) computes the full position distribution by Fourier coefficients of the powered unitary, independently of the filter, and compares 72 short arrays with direct spatial propagation. For $c=0.8$, $L=262143$, $p=4/\sqrt L$, $\chi=0$, the [results](recover.txt) give raw parity $-0.00326$, best correlation from twelve fixed bins $0.00744$, leading cosine $-0.05637$, corrected cosine $0.49544$ and the single sign bit $0.63217$. These are synthetic calculations for one freely propagating walk. The proof assumes the stated coherent dynamics and ideal position test. An interacting first-contact measurement requires a separate analysis.
