[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R129/Meter/Proof.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Why the four-bit law survives reflections

[Apparatus and theorem](README.md) · [Constants](../../../../papers/signal-2026-12-25/Inside-R129/Meter/bounds.py) · [Lean](../../../../papers/signal-2026-12-25/Inside-R129/Meter/Meter.lean)

Use two directional amplitudes as in the [transfer bounds of Visser](https://arxiv.org/abs/quant-ph/9901030). The boundary at the far end can change the statistics. The comparison keeps whole eigenspaces.

## 1. Propagation

Fix retained energy $-q$. In each slot's fixed real eigenbasis write $m=g+q/(2P)$ and $k=2P\sqrt{2m}$. Thus $m>0.99$ and $k>2P$. With prime denoting distance $r=9W-a$ set $`k_*=2P\sqrt2`$ and

```math
 F_\pm=\tfrac12\big(\sqrt{k/k_*}\phi\ \pm i\phi'/\sqrt{k k_*}\big).
```

Differentiate using $\phi''+k^2\phi=0$. The diagonal generators are $\mp ik$ and the off-diagonal coefficient is $b=k'/(2k)$. At every join $k$ is scalar. Conjugate away the two diagonal propagators, which are unitary. The two off-diagonal blocks now carry phases $\exp(\pm2i\int k)$, up to constant unitary factors. On all nine gates together $`\int\|b\|\le90/(4\cdot0.99P)`$ since $b=m'/(4m)$ and each bump has variation at most $10/P$. Ordered integration of a generator with norm integral $h<1$ costs at most $h/(1-h)$ in propagator error.

On the common ramp, variation alone does not suffice. Differentiating the specified rational ramp gives $|m'|\le7/W,\ |m''|\le40/W^2$. Thus $|b|\le2/W$, $|b'|\le24/W^2$ and $|k'/k|\le4/W$. On each prefix integration of the oscillatory blocks by parts using the phase derivative $\pm 2ik$ gives primitive norm below
$$
 \frac{4/W+7W(24+8)/W^2}{4P}<60/(PW).
$$
The norm integral on the ramp is below 0.4 by monotonicity and $\log(m_{\max}/m_{\min})/4$. For the interaction propagator $T'=AT$ with $T(0)=I$, write $R=\int A$. Then $T-I=RT-\int RAT$ and $`\|T\|\le1/(1-0.4)`$. The ramp defect is below $150/(PW)$. Combine the factors $1+\text{defect}$ across slots and ramp. The pair transfer differs in norm from uncoupled propagation by less than $200/P$ on every prefix.

On an ordinary gate subtract the background scalar phase. The integrated first derivative gives $K/\sqrt{g_0+q/(2P)}$. The change to $K/\sqrt{g_0}$ costs less than $2000/P$. The second derivative of $2\sqrt{2m}$ has magnitude below one, so the Taylor remainder costs at most $25/P$. Summing the nine errors, the transfer defect and the return mismatch gives an error at most
$$
 d=\xi+10^6/P
$$
in the pair transfer at completed gates and throughout the ramp, measured in operator norm. The ideal transfer at the final wall is the tag up to a scalar phase. During an unfinished gate the first transfer bound alone controls the norm.

## 2. Which directions are occupied?

Start a nonzero eigenfunction at the launch wall with amplitudes $(v,-v)$, choosing its normalization so $`\|v\|=1`$. Both ideal directions act on the **same** vector. They have conjugate propagators by reality of the generators. At the other wall the sum of the actual amplitudes is zero, so the norm of the ideal sum is at most $2d$. Put $p=|\langle e,v\rangle|^2$ and denote the common dynamical phase by $t$. Orthogonality gives
$$
 p\sin^2(t-\tau)+(1-p)\sin^2 t\le d^2 .
$$
If $|\sin t|\ge1/8$ the direction is within $`8\sqrt2\,d`$ of $e$ up to phase. Otherwise $|\sin(t-\tau)|\ge1/8$ by the tag condition and $\sqrt p\le8d$. The alternative depends only on energy for a fixed device. On the launch interval a normalized bad mode $\phi_i$ is a scalar function times $v_i$. Complete $e$ to a real orthonormal basis and use one copy $x_j$ of the same launch profile in each direction. Thus
$$
 |\langle\phi_i,x_e\rangle|^2\le(8d)^2\sum_{j=1}^{16}|\langle\phi_i,x_j\rangle|^2 .
$$
Sum on an orthonormal basis of bad modes, apply Bessel's inequality separately to each column and divide by retained mass. The bad weight is at most $16(8d)^2/0.99<1100d^2$.

## 3. No clock selection

Use half the integrated squared norm as mass. On each of X, Y and the ramp the two uncoupled ideal directions give the same probabilities for every diagonal event. In X and Y they are products because the gates act on separate bits. On the ramp they are blank after the ideal inverse. Allow any diagonal effect between zero and identity, including an event following imperfect local reporting. To control interference, compare the actual pair first with the uncoupled ideal solution for the **actual** $v$. The initial pair has norm $\sqrt2$, so its error is at most $\sqrt2 d$. Reconstructing $\phi=m^{-1/4}(F_++F_-)$ shows that the half-mass density changes by at most $(4d+2d^2)/\sqrt{0.99}<5d$.

The ideal cross term has constant internal coefficient of magnitude at most one times $m^{-1/2}\exp(2i\int k)$. Its integral on each region has magnitude at most $1/P$ by parts, since $m^{-1/2}/(2k)$ is monotone and bounded by $1/(4\sqrt2\cdot0.99P)$. For the diagonal terms now replace $v$ by $e$ up to phase. This costs at most $`16\sqrt2\,d/\sqrt{0.99}`$ in density by the unit-vector probability bound. Replacing $m^{-1/2}$ by $g_0^{-1/2}$ costs at most $600/P$. Together these density bounds are below $32d$.

Outside these three regions there are only twelve units. The exact half-mass density is at most $2(1+200/P)^2/\sqrt{0.99}<2.1$ by the prefix transfer bound. The ideal integrand for those units uses blank output and weight $g_0^{-1/2}\le1$. This leaves an error at most $9W(32d)+40$ in either the total mass or any event numerator relative to the proposed mixture multiplied by $N$. Since $N\ge4.5W$, the true mass is at least $4W$. Division therefore costs at most $144d+20/W$. The total bad weight contributes at most $1100d^2$. This proves the stated uniform event bound by averaging over the retained energies.

## 4. Material checks

On a homogeneous line with fixed internal coordinates, dots denoting derivatives in $\log a$, set
$$
 \rho=2Pm/a^4,\qquad p=2P(m-\dot m)/(3a^4),\qquad
 dp/d\rho=(4m-5\dot m+\ddot m)/(3(4m-\dot m)).
$$
For the falling ramp $\dot m\le0$. The three quantities $2m+\dot m$, $4m-5\dot m+\ddot m$, $8m+2\dot m-\ddot m$ are positive. Indeed $\dot t=8/7-t$ and the [arithmetic replay](../../../../papers/signal-2026-12-25/Inside-R129/Meter/bounds.py) checks all three polynomials on the full unit interval using Bernstein coefficients at degree 120. For a polynomial with coefficients $a_j$ the coefficient of index $k$ at degree $n$ is $\sum_j a_j\binom{k}{j}/\binom{n}{j}$ by binomial expansion. These bound the value since the basis is nonnegative and sums to one. Lower the constant background to 0.99 and check the endpoint loads 0 and 3, with all intermediate loads following by affinity.

For gates, first and second ordinary derivatives are at most $12\cdot5/P$ and $120\cdot5/P$ by differentiating the bump. Multiplying by the requisite factors of $a\le9W$ verifies the three inequalities and $m>|\dot m|$ in the gates. They yield falling density, $`0<p<\rho`$ and $`0<dp/d\rho<1`$ on the prescribed lines. These derivative checks leave microscopic implementation and spatial perturbations open.
