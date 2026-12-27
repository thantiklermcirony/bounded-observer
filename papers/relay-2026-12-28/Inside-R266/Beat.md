# A clock made by splitting the moving wave

**R266 · An analytical first-contact limit and a direct finite check**

[Guide](README.md) · [Calculation](beat.py) · [Results](beat.txt)

Make an internal two-level system tick by letting its levels change the scattering angle of the wave carrying it. A weak splitting can leave a finite clock reading at first contact while preserving the **scaled** distribution of encounters in the limit. The resulting rate has a square-root law. Its speed scale is the carrier's own maximum group speed, which can differ from both the fastest link and another carrier's scale.

## 1 · Preparation and result

Use the point launch and fresh first-contact registers of R263, [Where two freely moving waves first make a record](Meet.md), sections 1–5. The two distinguishable walkers start at $-L,+L$ on the integer line. A tick applies a coin to each and then shifts the right and left components by one in their respective directions. The coin with parameter $a$ has rows $(a,\sqrt{1-a^2})$ and $(\sqrt{1-a^2},-a)$. Fix $a=\cos\mu$ and the second coin $b$ strictly between zero and one, with $0<\mu<\pi/2$. Fix any normalized joint direction vector $\xi$.

Prepare the first walker's additional qubit coherently in $(|-\rangle+|+\rangle)/\sqrt2$. Its two levels select

$$
\mu_-=\mu-\frac{h}{2L},\qquad \mu_+=\mu+\frac{h}{2L}
$$

for fixed real $h$ and sufficiently large $L$. Keep the second walker unchanged. At the first coincidence swap the pair and its qubit into stationary storage with no further relative phase. Write $A_-(t,m),A_+(t,m)$ for the amplitudes at tick $t$ and site $m$ in the separate normalized runs. The actual tag carries the two amplitudes divided by $\sqrt2$.

With $\tau=t/L$ and $X=m/L$, put one atom at each scaled tag for each of the following two measures,

$$
P_L=\tfrac12(|A_-|^2+|A_+|^2),\qquad
Q_L=\overline{A_-}A_+ .
$$

Here the right sides give the atomic weights. The two Ramsey measurements in the ordered basis $(-,+)$ give unnormalized expectations $\Re Q_L$ and $\Im Q_L$ for Pauli $X$ and $Y$ respectively. Divide by the total $P_L$ in the selected region when conditioning on a hit.

**Weak splitting theorem.** The positive measure $P_L$ has the unperturbed R263 weak limit $P$. For incoming free velocities $u>v$, this is the pushforward of the free joint velocity measure times

$$
K(u,v)=\frac{2(u-v)}{(1+u)(1-v)},\qquad
(\tau,X)=\left(\frac{2}{u-v},\frac{u+v}{u-v}\right).
$$

The real interference measure has the weak limit

```math
\boxed{\displaystyle
\Re Q_L\ \Longrightarrow\
\cos\!\left(h\tau\sqrt{1-u^2/a^2}\right)\,P,\qquad
u=\frac{X+1}{\tau}.}
```

This includes equal coins and arbitrary entangled motion independent of the qubit. It applies to the whole lifetime or to a fixed scaled deadline $T/L\to D$ since $P$ gives no mass to a time slice. To condition, require positive limiting mass, for example $D>2/(a+b)$. Individual microscopic tags need not converge in relative error. The same-parity launch is essential. Opposite parities never meet, and on this launch $m+t-L$ is even.

## 2 · Which phase actually ticks?

With Fourier convention $e^{ikx}$ the one-body eigenvalues and velocities are

$$
\lambda_\sigma(k)=\sigma R+ia\sin k,\qquad
R=\sqrt{1-a^2\sin^2 k},\qquad u=\sigma a\cos k/R,\qquad \sigma=\pm1.
$$

At **matched momentum** the signed angle response obeys

```math
d_\sigma(k)=\partial_\mu\arg\lambda_\sigma(k)
=-\sigma\sin\mu\,\sin k/R,\qquad
d_\sigma(k)^2+u^2/a^2=1 .
```

The sign depends on the mode. The full complex limit of $Q_L$ is the same R263 integral with the additional factor $e^{ih\tau d_\sigma(k)}$ **before** summing the bands and momenta. Their free weights are the expectations in $\xi$ of the tensor products of the two spectral projectors, integrated against normalized uniform momentum measures. Taking the real part removes the sign ambiguity. An imaginary-part measurement can distinguish otherwise identical speed labels.

For the plus band put $p_0=\pi/2-k$. Then $\lambda_+=i e^{-iE}$ with $E=\arccos(\cos\mu\cos p_0)$ and $E(0)=\mu$. Within $|p_0|<\pi/2$ the positive frequency response is

$$
E_\mu=\cos p_0\sqrt{1-u^2}=\sqrt{1-u^2/a^2},\qquad u=E_{p_0}.
$$

The small rest gap compares two nearby **copies of the same band**. At rest $E(0)=\mu$ calibrates this gap exactly. For $\mu=\epsilon M$, $p_0=\epsilon P_0$ with $M>0$, $E/\epsilon\to\sqrt{M^2+P_0^2}$ and the response tends to $M/\sqrt{M^2+P_0^2}$. This is a separate dispersion limit after fixing a mode. The first-contact estimates below are for fixed interior coin parameters. They give no uniform simultaneous continuum limit.

An earlier mass-coordinate construction with this dispersion appears in [Apadula, Bisio, D'Ariano and Perinotti, equations 2–7](https://arxiv.org/pdf/1806.03940#page=3). Their walk has different shift blocks. R222, *Motion*, section 7, discusses phases at common velocity for a different class of bands. Here the measured quantity is the relative response of two nearby walks at a monitored encounter.

## 3 · Uniform control of the first-contact transfer

Use $p$ for centre momentum, $\kappa$ for relative momentum and $q$ for the time multiplier. Thus $k_1=(p-\kappa)/2$ and $k_2=(p+\kappa)/2$. Write $Y_L(p,q,\mu)$ for the four-entry row whose product with $\xi$ is $\sum_{t,m} A(t,m)e^{ipm}q^t$ at angle $\mu$. The R263 first-descent identities give $Y_L=z^{L-1}Y_1$, $`z=(Y_1)_{RL}`$, $|z|\le|q|$ inside the disk, and in $RR,RL,LR,LL$ order

```math
Y_1=q\,(e^{ip}y_1,1,z y_3,e^{-ip}y_4)\,(C_a\otimes C_b),
\qquad Y_1=(y_1,z,y_3,y_4).
```

These hold at either perturbed parameter as well. Boundary values exist in mean square by the per-$`p`$ conservation estimate $`\int\|Y_L(p,e^{i\theta})\|^2 d\theta/(2\pi)\le4`$. The estimates in this section justify using the moving parameters in that boundary calculation.

Take squared norms in the recurrence, using unitarity,

```math
(1-|q|^2)\|Y_1\|^2=|q|^2(1-|z|^2)(1-|y_3|^2).
```

Thus $|y_3|\le1$ in the disk, including zero by continuity. The two remaining entries solve a linear equation with inverse of $I-q F B$ on the right, where

```math
F=\mathrm{diag}(e^{ip},e^{-ip}),\qquad
B=\begin{pmatrix}ab&\sqrt{(1-a^2)(1-b^2)}\\
\sqrt{(1-a^2)(1-b^2)}&ab\end{pmatrix}.
```

For unequal coins $`\|B\|<1`$. At equal coins the only unit singular direction is $(1,1)$, and $F$ preserves that line only at $p=0,\pi$ modulo $2\pi$. Thus away from arbitrarily thin strips around these two values, the inverse is uniformly bounded by compactness for $|q|\le1$ and all nearby angles. This bounds $Y_1$ and hence $Y_L$ pointwise there. The strips themselves have integrated squared norm at most four times their relative width. All boundary identities can be taken on a common full-measure set for the countably many parameters used.

On regular incoming charts, with $q=e^{i\theta}$, the R263 calculation gives

$$
Y_L=e^{iL\kappa}H,\qquad
H=\psi^\dagger/\overline{\psi_{RL}},\qquad
\theta=-\arg(\lambda_\sigma(k_1)\lambda_\nu(k_2)).
$$

Here $\psi$ is the normalized product eigenvector and $|\psi_{RL}|^2=(1+u)(1-v)/4$. A simple inward root with $\theta_\kappa=(u-v)/2>0$ persists smoothly in the coin angle by the implicit function theorem. Its inward continuation and uniqueness by the half-line resolvent give this same formula for nearby angles. The exceptional products and turning points have null images as in R263.

At a remaining regular point with no inward mode, $|z|$ stays bounded away from one along the parameter sequence. Otherwise a subsequence would give a unit-circle root at the base angle by the recurrence with $z^{-1}$ restored. A simple outward root cannot be the limit. Its continuation for $|q|$ just below one lies outside the disk because $\partial\log|z|/\partial\log|q|=1/\theta_\kappa<0$. This continues to hold locally in the parameters. Hence $z^{L-1}Y_1$ tends to zero there. Dominated convergence away from the strips and the strip estimate now allow smooth compact cutoffs to regular incoming patches with arbitrarily small limiting mean-square loss.

## 4 · Comparing two branches at the same tag

For fixed real $r,s$, the characteristic function of $Q_L$ is the normalized torus integral of

```math
\overline{Y_L(p,e^{i\theta},\mu_-)\xi}\,
Y_L(p+s/L,e^{i(\theta+r/L)},\mu_+)\xi .
```

Translations preserve the cutoff error in mean square. Cauchy–Schwarz controls its effect on this product. On each compact regular patch the leading phase difference after multiplication by $L$ tends uniformly to

$$
r\kappa_\theta+s\kappa_p+h\kappa_\mu
=r\tau+sX+h\tau d_\sigma(k_1).
$$

Indeed $\theta_\mu=-d_\sigma(k_1)$ at fixed momenta and $\theta_\kappa=1/\tau$. The amplitude product tends to $|H\xi|^2$. Changing variables from $\theta$ to $\kappa$ gives $K$ from the Jacobian divided by $|\psi_{RL}|^2$. The map $(k_1,k_2)\mapsto(p,\kappa)$ has determinant two and covers the torus twice. The simultaneous momentum shift by $\pi$ exchanges both band indices and leaves the velocities and signed derivative unchanged. No additional factor of two remains.

The same calculation with either branch paired with itself gives the scalar law, since the two angle shifts then cancel. This proves weak convergence for $P_L$ by the continuity theorem. For the complex measures $|Q_L|\le P_L$ gives tightness and bounded variation. Every subsequential limit has the transform just calculated, which proves the stated result.

## 5 · Finite checks and an obstruction

[The replay](beat.py) propagates both branches directly. Choose $\xi=(1,-i)/\sqrt2\otimes(0,1)$, $h=\pi/2$, $T=3L$. For verification of the sign put $`J=\left(\begin{smallmatrix}0&i\\-i&0\end{smallmatrix}\right)`$. The first spectral projector is $(I+(u/a)C_a-d_\sigma J)/2$. This input has $J$ expectation one and $C_a$ expectation zero. Pairing the signs at fixed $u$ therefore gives the factor $\cos(h\tau D_u)-i D_u\sin(h\tau D_u)$ with $D_u=\sqrt{1-u^2/a^2}$. The second input gives weight $1-v$ relative to the scalar velocity density. The quadrature uses the two angle variables for those densities.

| Coins | Separation parameter | Hit mass | Conditional Ramsey X | Conditional Ramsey Y |
|---|---|---|---|---|
| 0.6, 0.8 | 96 | 0.342178 | −0.009267 | −0.154191 |
| 0.6, 0.8 | limit | 0.341261 | −0.008862 | −0.153052 |
| 0.6, 0.6 | 48 | 0.232433 | 0.019259 | −0.159131 |
| 0.6, 0.6 | limit | 0.231020 | 0.020810 | −0.158001 |

At the first pair of coins, using the same limiting traffic but rate $\sqrt{1-u^2}$ would give Ramsey X about $-0.65027$. A uniform spectator rate one gives $-0.78804$. On a narrow cell about $u=0.48,v=-0.52$ the predicted probabilities for the positive X outcome are respectively **0.34549** for the split angle, **0.03671** for the unit cone and **0** for the spectator. The cell shrinks after taking the large-distance limit. At any finite setting use the finite calculation and an explicit detector model.

**The clock changes what carries it.** At a fixed nonzero angle gap the two velocities at matched $p_0$ differ for moving central modes since $E_{p_0\mu}=-\sin\mu\sin p_0/\sin^3 E$. A smooth free packet in a compact momentum interval away from $\sin p_0=0$ loses integrated unrefocused contrast at late times. Its cross term has phase $t(E_+-E_-)$ with derivative bounded away from zero after dividing by $t$, so integration by parts applies. Even a single tick can expose the change. At $L=1$ the $RR$ launch hits with probability $\cos^2\mu_\pm(1-b^2)$.

Nor does weak convergence imply equality of fully resolved records. The finite total variation of the two tag laws including a no-hit outcome is about **0.103** at $L=96$ in the first example. We have no limiting total-variation claim. The vanishing splitting, coherent preparation, shared lattice ticks, stable storage and known readout phase are resources. The result provides a clock test within this walk. It does not force all matter to measure a common proper time.
