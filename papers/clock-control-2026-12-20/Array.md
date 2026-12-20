# Three wave patterns cancel a moving origin

[Stable family](Strip.md) · [Compact pulse](Pulse.md) · [Local prediction](Relay.md) · [Single pattern](Meter.md) · [Exact checks](Array.py)

A detector can slide along a wave and change the phase it reports. Three simultaneous spatial patterns let us cancel that motion. In the stable three-clock model the resulting number equals one exactly when the extra shift vanishes. The test needs both temporal modes of each pattern to survive. It uses the signal left after a drive, so it avoids having to detect the end of an extremely weak tail.

## 1. Which patterns to read

On a periodic array with both first and second periods divisible by four, register the curvature component $F=K_{12,13}$ at its own sites. Take three complex Fourier coefficients using the same spatial origin per frame. The phases per full step are
$$
 k_0=(\pi/2,0,0),\qquad k_+=(\pi/2,\pi/2,0),\qquad k_-=(\pi/2,-\pi/2,0).
$$
Each uses only signed sums for its real and imaginary parts. The three patterns are distinct even on a four by four cross section. None is its own negative modulo a period.

Write $s=\sum k_i$, $\rho=\sum b_i\sin^2(k_i/2)$ and $\delta=\gamma/(-t)$ as in [the classification](Strip.md). Each free mode has two distinct temporal multipliers $z_1,z_2$ of unit modulus. The coefficients of the forward and backward ticks are $A=1+4\delta\rho e^{is}$ and its conjugate. Strict stability excludes $A=0$ since the equation would lose both extreme terms. Hence
$$
 U(k)=z_1z_2=\overline A/A,\qquad U(k_+)=U(k_-)=1,\qquad
 U(k_0)=\frac{1-2i b_1\delta}{1+2i b_1\delta}.
$$
The two side patterns have $s=\pi$ and $s=0$. Their temporal products equal one even for unequal spatial weights.

## 2. Three frames with two channels

Wait until both the drive and the detector transient have cleared. Record two channels at each pattern, such as the current and previous local readings held together **before** the frame is translated. Fixed finite linear filters may differ by channel and pattern. Assume a uniform tick cadence and no mixing of spatial modes. For frames $n=0,1,2$ the two complex numbers form a column
$$
 Y_n(k)=g_n e^{i k\cdot u_n}(a z_1^n+b z_2^n).
$$
Here $a,b$ are fixed two-component columns for this pattern. The nonzero complex gain $g_n$ and origin shift $u_n$ are common to all patterns and both channels. Either may vary arbitrarily between frames. Integer translations act this way exactly. For fractional shifts the stated Fourier phase action must be calibrated separately.

Form $D_n(k)=\det(Y_n,Y_{n+1})$ for $n=0,1$. Without the frame factors the determinant is $\det(a,b)(z_2-z_1)U(k)^n$. If any determinant vanishes, give no verdict. Otherwise
$$
 R(k)=\frac{D_1(k)}{D_0(k)}=\frac{g_2}{g_0}e^{i k\cdot(u_2-u_0)}U(k).
$$
**[P]** Since $2k_0=k_++k_-$, the observed combination satisfies
$$
 \mathcal J=\frac{R(k_0)^2}{R(k_+)R(k_-)}
 =\left(\frac{1-2i b_1\delta}{1+2i b_1\delta}\right)^2 .
$$
The numerator and denominator of the squared fraction differ after squaring by $-8i b_1\delta$. Thus $\mathcal J=1$ exactly when $\delta=0$, as $b_1>0$. This null test needs no value for $b_1$. Inferring a nonzero shift requires calibration and care with the square root ambiguity. At $b_1=1/4$ and $\delta=-1/24$ the complex distance $|\mathcal J-1|$ is $192/2305$.

**Four scalar frames instead.** For a single channel $y_n$ take $Y_n=(y_n,y_{n+1})$ as a column. Now $D_n=y_n y_{n+2}-y_{n+1}^2$. If $u_n=u_0+n v$ and $g_n=g_0 r^n$ with nonzero $r$, the second entry contributes only a fixed extra multiplier on each temporal branch after removing the common frame factor. The same formula follows. Arbitrary frame jitter is outside this scalar protocol.

## 3. One source for all three patterns

The signed impulse $J^{ij}=H_{i0,j0}(f)$ of [the first-reading test](Pulse.md) with a unit mixed entry $f_{23}$ suffices in the calibrated example. Choose the phase origin at the pulse. For each pattern $d_3=0$ and $d_1\ne0$. Put $E_{ij}=K_{0i,0j}$. The complementary loops give
$$
 F'=K_{21,23}=-(d_2/d_1)F,\quad J^{23}=d_1^2 f_{23},\quad J^{13}=-(d_2/d_1)J^{23}.
$$
Insert $J^{23}=-p_1 E_{23}-P_0 F$ and $J^{13}=-p_2 E_{13}-P_0 F'$ in $d_0^2 F=d_1^2 E_{23}-d_1 d_2 E_{13}$. With $L=d_1^2/p_1+d_2^2/p_2$ this gives
$$
 (d_0^2+P_0 L)F=-L J^{23}.
$$
For the calibration in [the meter calculation](Meter.md), let $c=1$ centrally and $c=2$ on each side. Then $L=-2c$ and the recurrence is

```math
 (4+2c\delta e^{is})F_{n+1}+[-8+2c(1-2\delta)]F_n
 +(4+2c\delta e^{-is})F_{n-1}=-4c\,\mathbf 1_{n=0}.
```

With zero past, $F_0=0$ and $F_1=-4c/(4+2c\delta e^{is})\ne0$. The bare scalar determinant starts at $-F_1^2$ and stays nonzero by multiplication by $U(k)$. A detector can still eliminate one branch.

## 4. Error budget and a way to fool the test

Use $N(z)=|\Re z|+|\Im z|$, a submultiplicative norm. Suppose each complex entry differs from its ideal value by at most $\eta$ in this norm. For a measured determinant $D$ with four measured entries $x_j$, its error is bounded by $e_D=\eta\sum_j N(x_j)+2\eta^2$ by expanding the two products. Require $N(D)>e_D$ for every determinant.

Write $D_{n,r}=D_n(k_r)$. Define $P=D_{1,0}^2 D_{0,+}D_{0,-}$ and $Q=D_{0,0}^2 D_{1,+}D_{1,-}$. For either product of four determinants, count repeated factors twice and bound the error by
$$
 E=\prod_j(N(D_j)+e_{D_j})-\prod_j N(D_j).
$$
Reject a candidate value $J$ of $\mathcal J$ if $N(P-JQ)>E_P+N(J)E_Q$. Passing this bound only retains the candidate. Include any residual drive effects in the entry bounds.

[Array.py](Array.py) checks 80 exact windows, perturbed trials and failed controls. If just the central pattern gains an extra factor $U(k_0)$ of a rival law on the last two-channel frame, an unshifted signal gives the rival value exactly. This is why the same gain and translation must apply to every pattern. A tilted time slice, an unknown change of cadence, rotation or mode mixing requires a separate model. The source and access to curvature remain physical assumptions. These checks are calculations on the model.
