# A detector can balance on average and still overdraw its energy supply

**R71 · Bounded Observer programme · Daniel John Murray**  
[Research guide](../README.md) · [R70 signal](../../R70/Quantum/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Budget.lean) · [Compiler](Lean-log.txt)

Give the R70 pointer a finite width and ask who supplies the work it does on the wave. The pointer is initially balanced. Its mean force on the field vanishes. Its mean **energy cost** survives because the two spin components drive opposite waves whose energies add.

Two positive streams of radiation can supply the missing local energy and momentum at the level of expectation values. At the R70 parameters their combined effect with the driven wave adds less than $9\times10^{-19}$ to the clock's log comparison over the whole readout. Identical loading cancels from the three-patch comparison.

There is a serious limit to that construction. Enforce the very same exchange as an exact operator equation for a positive energy supply. With the sufficient classical preload derived below, the proposed output would assign **over 23.6% probability to a negative remaining charge** before the remote message even arrives. This is a contradiction in the proposed quantum implementation. It is distinct from the probability of misreading the sign.

## 1. Which system is being solved?

Use the [areal metric and material clock](../../R70/Wave/README.md) with $8\pi G=c=\hbar=1$,

$$
ds^2=e^{2\sigma}(-dt^2+dx^2)+t(dy^2+dz^2),\quad x\sim x+2\pi,\quad C=\log t.
$$

Write $\kappa=2^{-24}$ for the squared scalar radius, $\mathcal A=2^{48}$ for transverse coordinate area, $I=\mathcal A\kappa=2^{24}$, $\gamma=1/8$ and $\lambda=\gamma/I$. Use the [R70 schedule](../../R70/Window/README.md) $w=w(C)$ supported between $t=1$ and $8+\pi$. A dot here means differentiation with respect to **area time**. The schedule satisfies $\int|\dot w|dt<38$. The signal action and the interaction with a single pointer are

```math
\int dt\,dx\left[\frac{I t}{2}(\theta_t^2-\theta_x^2)
-\gamma Z w f(x)\theta_t\right],\qquad
f(x)=(1+\cos(2\pi x))\,\mathbf1_{|x|\le1/2}
```

using shortest signed coordinate from the station. The periodic profile is $C^1$, has integral one, and is fixed in material coordinates. The pointer Pauli operator $Z$ is conserved and the initial state is $+X$. The spatial smear is a specified collective coupling. A causal microscopic implementation of that collective pointer would require additional dynamics. The time and spatial controls here are prescribed. The stream equations below encode their exchange with the field and supply a stress tensor for it.

Use the R70 zero-winding quantization with zero rotor momentum, free oscillator vacuum and the two coherent displacements. In the forced evolution

```math
\widehat{\theta}=\widehat{\theta}_{\!0}+Z d,\qquad
(t d_t)_t-t d_{xx}=s,\quad s=\lambda\dot w f,\qquad d(1,x)=d_t(1,x)=0.
```

Only derivatives of the lifted expression are used, so the compact zero mode needs no absolute-angle operator. The zero mode of $d$ is included. This equation follows by varying $\theta$ or by completing the canonical momentum square with conjugate momentum $It\theta_t-\gamma Z w f$. The contact term in the Hamiltonian is central, and its spatial integral is finite. The factor $e^\sigma$ cancels from the reduced field action. This permits the same field solution while solving for a classical lapse.

We use an **explicit relative-stress prescription**. First subtract the free vacuum expectation of each derivative bilinear in the same areal mode convention at finite cutoff, then take the cutoff away. The free contribution of a coherent state is its classical wave $\theta_c$ in these bilinears. Define

$$
E(u)=t(u_t^2+u_x^2)/2,\qquad P(u)=tu_tu_x,\qquad
R(u)=(u_t^2-u_x^2)/2.
$$

For the two spin branches the classical wave shifts are $\theta_c\pm d$. Their cross terms cancel because $\langle Z\rangle=0$. Thus the relative field contributions are $\kappa[E(\theta_c)+E(d)]$ and likewise for $P,R$. This uses the unconditional pointer state. Projecting onto a $Z$ branch or allowing initial field-pointer correlations generally changes the source. No state-independent four-dimensional vacuum stress, anomaly prescription or metric fluctuations are derived here. The relative prescription defines a reduced semiclassical model.

## 2. The missing conservation law

For additional matter besides the material clock, let $\mathcal E=tT_{tt}$, $\mathcal P=tT_{tx}$ and $\mathcal R=e^{2\sigma}p_\perp$, where $p_\perp$ is transverse physical pressure. The chosen sources have $T_{xx}=T_{tt}$ and equal transverse pressures. Direct calculation of the Einstein tensor gives $G_{tt}=G_{xx}=\sigma_t/t+1/(4t^2)$, $G_{tx}=\sigma_x/t$ and $G_{yy}=G_{zz}=te^{-2\sigma}(-\sigma_{tt}+\sigma_{xx}+1/(4t^2))$. Subtracting the clock gives the longitudinal constraints and two local identities,

$$
\sigma_t=\frac1{4t}+\mathcal E,\qquad \sigma_x=\mathcal P,\qquad
\mathcal P_t-\mathcal E_x=0,\qquad
\mathcal E_t-\mathcal P_x=-\mathcal R.
$$

The last two equations enforce the momentum constraint and transverse Einstein equation. The driven wave alone fails both in general,

```math
P(d)_t-E(d)_x=s d_x,\qquad
E(d)_t-P(d)_x=-R(d)+s d_t .
```

The force defect is local even in an experiment with zero net momentum. In the first ramp $\dot w=144(t-1)+O((t-1)^2)$, so at a smooth interior point $d_x=24\lambda f'(x)(t-1)^3+O((t-1)^4)$. The product $s d_x$ is nonzero for small positive times where $f f'\ne0$. An extra source that is separately conserved cannot remove this defect.

## 3. An explicit causal stress completion for the mean

Add two longitudinal null streams. Their scaled energy and momentum are $U,V$ and they have zero transverse pressure. Their two nonnegative intensities in this normalization are $(U+V)/2$ and $(U-V)/2$. Impose the local exchange law

$$
(\partial_t\mp\partial_x)(U\pm V)=-\kappa s(d_t\pm d_x),\qquad
U(1,x)=B,\quad V(1,x)=0 .
$$

Integrate along the two null characteristics. The sum and difference give $U_t-V_x=-\kappa s d_t$ and $V_t-U_x=-\kappa s d_x$. With

$$
\mathcal E=\kappa[E(\theta_c)+E(d)]+U,\quad
\mathcal P=\kappa[P(\theta_c)+P(d)]+V,\quad
\mathcal R=\kappa[R(\theta_c)+R(d)]
$$

both local identities are now exact. Periodic initial total momentum zero persists. The longitudinal metric follows by integrating its two compatible first derivatives. Its transverse equation holds by the work identity. The material clock remains a free solution because its wave operator is independent of $\sigma$ after reduction. These equations determine the exchange and geometry on the prepared history. The stream force is phenomenological. An independent local action for the clock, actuator and quantum streams would have to generate that force.

**Finite positive supply.** Put $L(t)=\int_1^t |\dot w|du$ and $M=\max f=2$. The null derivatives $D_\pm=d_t\pm d_x$ obey

$$
(\partial_t\mp\partial_x)D_\pm=s/t-(D_++D_-)/(2t).
$$

Their maximum absolute value is at most $\lambda M L(t)$. At any face of the square $|D_\pm|\le H(t)$ the damping term points inward or is tangent, and the outward forcing is at most $\lambda M|\dot w|$ since $t\ge1$. Taking $H=\lambda M L+\varepsilon t$ and then sending $\varepsilon$ to zero proves the bound by first contact on the compact circle. Consequently

```math
|(U\pm V)-B|\le\kappa\lambda^2 M^2 L(t)^2/2,\qquad
B=\kappa\lambda^2 M^2\,38^2/2.
```

Both intensities stay nonnegative and $0\le U\le2B$. Since $d_t^2+d_x^2=(D_+^2+D_-^2)/2$, we have $\kappa E(d)\le t B$. For the R70 clock measurement $D(a,b)=\sigma(b,0)-\sigma(a,0)-\log(b/a)/4$, the extra contribution obeys

```math
0\le D_{\rm load}\le B[(b^2-a^2)/2+2(b-a)]<9\times10^{-19}
\quad (1\le a<b\le12).
```

This bound uses $B=9.55559\ldots\times10^{-21}$ per unit coordinate length. The loading includes the preload. All controls and $I$ held fixed, the loading is independent of the coherent signal. It cancels exactly in matched clock differences. At different scalar radii one must recompute the bound because $\kappa\lambda^2=\gamma^2/(\mathcal A^2\kappa)$.

For the [R70 three-patch comparison](../../R70/Twin/README.md) use identical independent $+X$ pointers centered at $-1,0,1$. The mean source corrections add since $\langle Z_i Z_j\rangle=0$ for $i\ne j$. Give each an identical pair of streams. Through $t=1.3$ the retarded disturbances of width $1/2$ cannot reach any other center a unit away, and the uniform preloads are identical everywhere. Thus the three local additions to $D$ are equal within each hypothesis and drop out of the second difference. This establishes one narrow robustness result. It supplies no mechanism for producing the separate scalar velocity offsets.

For one remote sign experiment, the width $1/2<\pi/2-(\sqrt e-1)$ keeps the complete early reference region signal-free. The R70 late-kernel identity holds at every translated station. The coherent sign mean therefore remains $\pm2\pi$. The spatial Fourier multipliers have modulus at most one, preserving the R70 variance bound and sign error below $3.2\times10^{-7}$. The numerical 256-mode sign error is about $3.76\times10^{-10}$. This conclusion uses the externally controlled quantum interaction and the mean-source metric.

## 4. A failed operator completion

Suppose the prescribed Heisenberg wave and its coupling remain exact and all compensating work flows into or out of a positive supply with zero transverse pressure. Require the same exchange law now at the operator level before taking expectations. Initial field and pointer are in the specified pure states and independent of an initially finite supply. Let $`H(t)=\int U(t,x)\,dx`$ denote its scaled energy. The integrated work identity would then require at $b=\exp(1/8)$,

```math
\widehat H(b)=\widehat H(1)-W_0-\kappa\lambda Z\,\widehat X,\qquad
W_0=\kappa\int_1^b\int s\,d_t\,dx\,dt,\qquad
\widehat X=\int_1^b\dot w\int f(x)\partial_t\widehat\theta_0(t,x)\,dx\,dt .
```

Spatial boundary flux integrates to zero on the circle. The operator $Z$ commutes with the free field and $Z^2=1$. This is a proposed identity for **final energy in the Heisenberg picture**. It requires no joint measurement of noncommuting initial and final energies. The three terms on the right commute in the initial tensor-product representation.

During this interval $\dot w\ge0$, $L(b)=3/4$ and the remote signal has yet to arrive. The bound above, with $\int f=1$, gives $`|W_0|\le W_*=\kappa\lambda^2 M L(b)^2/2=9\kappa\lambda^2/16`$. The free field contributes a centered Gaussian quadrature. Its variance is finite because of the spatial smear and nonzero even in vacuum. To see this quantitatively let $g_n$ be the R70 time coefficient before oscillator normalization,

$$
g_n''+g_n'/t+n^2g_n=0,\qquad g_n(1)=1,\qquad g_n'(1)=-1/2-in .
$$

The even spatial profile selects cosine oscillators with multiplier
$`F_n=\int f\cos(nx)\,dx=8\pi^2\sin(n/2)/[n(4\pi^2-n^2)]`$. The rotor momentum is zero. In either coherent sign state the random variable $\kappa\lambda Z X$ has variance

```math
s_X^2=\frac{(\kappa\lambda)^2}{2\pi I}\sum_{n\ge1}
\frac{F_n^2}{n}\left|\int_1^b\dot w\,g_n'(t)dt\right|^2 .
```

Indeed, each independent vacuum oscillator contributes its coefficient modulus squared. A coherent displacement changes only the mean, which is zero on this interval for the smeared derivative. The product with the independent spin sign leaves the centered Gaussian law unchanged. The oscillator energy bound from R70 gives $|g_n'|=O(n)$, while $F_n=O(n^{-3})$, proving convergence.

**Lower bound from ten modes.** Put $`Y_n=-\mathrm{Im}\,g_n`$ and $J=(b-1)^2/2+(b-1)^3/3$. For $1\le n\le10$ we have $n^2 J<1$. While $Y_n'$ is positive, $(t Y_n')'=-n^2 tY_n$ gives $Y_n(t)\le n(t-1)$. Hence $tY_n'(t)\ge n(1-n^2J)>0$, excluding a first zero. Throughout the interval $Y_n'\ge n(1-n^2J)/b$. Retaining these ten imaginary parts alone proves

$$
s_X^2\ge s_{10}^2=\frac{(\kappa\lambda)^2}{2\pi I}
\sum_{n=1}^{10}\frac{F_n^2}{n}
\left[\frac{3n(1-n^2J)}{4b}\right]^2,\qquad s_{10}>8.3537\times10^{-20}.
$$

**Contradiction.** For an initial charge $h\ge0$ the proposed final energy has probability at least

```math
p(h)=\tfrac12\mathrm{erfc}\left(\frac{h+W_*}{\sqrt2\,s_{10}}\right)
```

of being negative. This follows by using the largest allowed remaining mean and the smallest standard deviation in a centered Gaussian tail. The bound is strictly positive for every finite $h$. It survives an independent random initial charge with finite mean since $p(h)$ is convex for $h\ge0$, so $\mathbb E p(H(1))\ge p(\mathbb E H(1))$.

For $\mathbb E H(1)=2\pi B$ the [interval check](results.txt) gives $p(2\pi B)>0.23615$. Any positive final energy distribution must differ from the ideal exchange law by at least this much in total variation, using just the event of negative final energy. To bring even this lower bound below $10^{-7}$ requires mean preload greater than $`5s_{10}-W_*`$, more than **6.95 times** the already sufficient classical preload. No finite independent preload permits the exact identity on a positive supply.

This is a restriction on the specified work distribution. Matching pointer statistics alone permits different exchange laws. The bound does not imply a corresponding sign error. A physical reservoir could modify the coupling, recoil, store energy in other pressure components, or produce correlations that the prescribed field evolution excludes. A model that does so must rederive its output statistics and metric.

## 5. Reproduction and limits

The [calculation](check.py) checks all Einstein components symbolically and encloses the mean budget and ten-mode witness at 192-bit Arb precision. It also solves the driven first ramp in physical space with Fourier derivatives and fourth-order Runge–Kutta time stepping. In the [transcript](results.txt), $S=\kappa\lambda^2$. At the end of the first half-ramp the peak omitted momentum defect divided by $S$ is about 2.19. The discrepancy between the integrated clock gradient and the repaired spatial constraint decreases from about $3\times10^{-5}$ to $2\times10^{-6}$ in these units as the grid grows from 256 to 1024 points. The 256-mode work calculation estimates a forbidden mass of 0.3023 for a sharp preload. These simulation outputs are diagnostics. The positivity contradiction uses the analytic Gaussian law and the ten-mode enclosure.

The [16 Lean statements](Budget.lean) check local algebra, the paired transport equations, positivity and budget implications, common offsets, scaling and the forbidden-event logic. The field construction, characteristic estimates, Gaussian law, integrals and no-go argument are written proofs. The calculation posits the clock, frame, stress subtraction, Einstein equations, prepared state and controller. It rules out one exact completion and retains an explicit mean solution. It does not solve quantum gravity, assign the controls their own microscopic Hamiltonian, or establish physical evidence for this model.
