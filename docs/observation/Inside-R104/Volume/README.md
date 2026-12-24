[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R104/Volume/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Which volume does an observer measure?

[R104](../README.md) · [No turn for the metric](../Turn/README.md) · [Wave test](../Ordering/README.md) · [Reproduction](../../../../papers/observation-2026-12-24/Inside-R104/Volume/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R104/Volume/results.txt)

Two descriptions can have exactly the same homogeneous constraint, transport and scalar-clock records. One contains an expanding universe with an early singularity. In the other a variable called volume decreases, stops and increases again. **Which volume do the instruments read?** This is a question about the dynamics of those instruments. Even a perfect fit to the curve does not settle it.

## 1. An explicit change of variables for every tail

Use the expanding half of a flat Einstein massless-scalar model with physical volume $V_E>0$, conjugate momentum $p<0$, $D=P^2/2>0$ and conserved scalar charge $P$. Its constraint is $C_E=D/V_E-\gamma V_Ep^2$. In [Turn](../Turn/README.md) units $\gamma=3b/8$. In the original R101 physical normalization $\gamma=6\pi G_{\rm N}$. Keep one normalization throughout. Let
$$
B=((1+q)/(1-q))^2,\quad c=1-1/B,\quad
\alpha=\sqrt{\gamma/\rho_c}=\delta\sqrt B/2,\quad |q|<1.
$$
Define

```math
x_c(z)=\int_0^z\frac{dt}{1-c\,\mathrm{sech}^2 t},\quad
d=\lim_{z\to+\infty}(x_c(z)-z)=\int_0^1\frac{c\,du}{1-c+cu^2},\qquad A=2e^d .
```

Use $x=-\log(-\alpha p/A)$ and $z=x_c^{-1}(x)$. The map is increasing in $z$ and covers the whole real line. Set

$$
T=Ae^{-x}\cosh z,\quad V_B=T V_E,\quad p_B=-\theta(z)/\delta,
\qquad \cot(\theta/2)=\sqrt B\sinh z,\quad 0<\theta<2\pi .
$$

The R101 symbol gives $y=B\sin^2(\theta/2)/[1+(B-1)\sin^2(\theta/2)]=\mathrm{sech}^2 z$. Differentiate to find $`d\theta/dx=-2\mathrm{sech}\, z/\sqrt B`$ and $dp_B/dp=1/T$. Thus $`\{V_B,p_B\}=1`$ even at the minimum of $V_B$ along the trajectory. Since $\rho_c y T^2=\gamma p^2$, **off shell**
$$
C_B=\frac{C_E}{T}=\frac{D}{V_B}-\rho_c V_B y(\theta),\qquad V_B C_B=V_E C_E .
$$
On shell the parameter times obey $`d\tau_B=T\,d\tau_E`$. The volumes satisfy

```math
V_E=\sqrt{D/\rho_c}\,e^x/A,\qquad V_B=\sqrt{D/\rho_c}\cosh z .
```

The normalization makes $T\to1$ at late times. Toward the early singularity $T$ diverges. The transformation is regular at every finite $x$ and fails to be uniformly bounded on the complete history. A bounded calibration cannot conceal this difference forever.

At $q=0$, $x=z$, $T=1+\delta^2p^2/16$, $p_B=(4/\delta)\arctan(\delta p/4)$. The zero-tail change has a close precedent in [Ben Achour and Livine, equations 2.22–2.24](https://arxiv.org/pdf/1904.06149#page=12). For the symmetric transport in R101 the half-density change from $p$ to $x$ sends $i(p\partial_p+1/2)$ to $-i\partial_x$ on compactly supported test functions. The reduced transport therefore has a counterpart even here. We do not identify the domains or spectra of both volume operators.

## 2. What must happen to a local signal?

On a region where $`p=2\mathrm{tr}\,P_{\rm metric}/3<0`$, apply the same point transformation to the volume element $s_E$ and its momentum at each point, keeping the unit-determinant metric and its conjugate fixed. Here $P_{\rm metric}$ is the undensitized gravitational momentum, distinct from the scalar charge. Then $s_B=T s_E$ and $h_B=T^{2/3}h_E$. This canonical change respects spatial relabeling since $p$ is a scalar and $s$ is a density. Dividing the transformed constraint by $T$ preserves weak first-class closure. Curvature in the new variables involves spatial derivatives of momentum. That is exactly where this example leaves the [gravity classification](../Gravity/README.md). It does not evade the theorem for the original metric.

The pullback of a free scalar is very restrictive. Let $v=\pi_\phi/s_E$, $w=\pi_\phi/s_B$, $`X=|\partial\phi|_E^2/2`$, $`Y=|\partial\phi|_B^2/2`$. With a scalar Hamiltonian density $s_B M_B(p,w,Y)$ added to the transformed vacuum generator, undo the map. This gives the Einstein-frame matter function
$$
M_E=T^2 M_B(p,v/T,X/T^{2/3}).
$$
Suppose $M_B(p,w,0)=w^2/2$ for every nearby $p,w$, and no other terms or constraints are added. The Einstein-frame classification applies. Its shear coefficient is unchanged. The homogeneous condition eliminates the possible linear trace term. No $p$ dependence can remain in $M_E$, which must satisfy $`(M_E)_v(M_E)_X=bv`$. At $X=0$ its value is $v^2/2$. With $`F=(M_E)_v`$ one gets
$$
F_X+(bv/F^2)F_v=b/F .
$$
Along the characteristics $F/v$ is constant wherever $v,F\ne0$. Nonzero homogeneous charge gives local initial value one for this ratio. Thus $M_E=v^2/2+bX$ near that ray. Equivalently,

```math
\boxed{M_B=w^2/2+b\,T^{-4/3}Y .}
```

The signal speed of the inherited scalar relative to the nominal B lapse and B distances, divided by its late-time speed, is $T^{-2/3}$. The same result follows directly from $d\tau_B=T d\tau_E$ and $dl_B=T^{1/3}dl_E$. At the zero-tail minimum it is $2^{-2/3}=0.62996\ldots$. Installing a minimally coupled scalar with coefficient $b$ in B units would fail the same test whenever $T\ne1$. This restricts the specified vacuum generator with the specified matter ansatz. See also [Aoki et al.](https://arxiv.org/abs/1810.01047) on the importance of the matter coupling under canonical changes of gravity.

## 3. A dimensionless test with no external clock

The free charge clock on the expanding E branch obeys
$$
d\phi/dx=P/(2\sqrt{\gamma D})=\mathrm{sgn}(P)/\sqrt{2\gamma}.
$$
This follows by dividing $\dot\phi=P/V_E$ by $\dot x=2\sqrt{\gamma D}/V_E$. Both velocities change by the same factor under the transformation. Equal increments of this scalar are equal increments of $x$ in both descriptions.

Add weak probes only as a **diagnostic**. Assume geometric optics with conserved comoving wave number, comoving receivers, a fixed mass gap in the metric being tested and negligible backreaction. A massless mode has locally measured frequency proportional to $1/a$ by the null dispersion relation and conservation of spatial momentum. The ratio $r$ of its frequency to the local gap is therefore proportional to $V^{-1/3}$. This is a dimensionless record. It can be defined by comparisons with identical comoving modes at successive times. Neither an outside clock nor a density inferred from the candidate volume enters the ratio. The same probes minimally coupled to B are a **rival reading hypothesis**. Section 2 already rules out assigning that coupling to the source in the pure transformed model.

Record $r_-,r_0,r_+$ at three equally spaced scalar marks. Form
$$
\mathcal R=\frac{r_- r_+}{r_0^2},\qquad
\mathcal R^3=\frac{V_0^2}{V_-V_+}.
$$
Unknown gain $e^{a+dx}$ cancels, even with unknown $a,d$. The Einstein metric gives $\mathcal R=1$ at **every** triple. Testing B at $x=-h,0,h$ gives
$$
\mathcal R=(\mathrm{sech}^2 z(h))^{1/3}<1,\quad h>0.
$$
For $q=0$ there is no need to locate the turn to observe the sign of the difference. At arbitrary centre $m$,
$$
\mathcal R^3=\frac{\cosh^2 m}{\cosh^2 m+\sinh^2 h}<1 .
$$
The signal gets small far from the turn. Other tails need the exact formula. Log convexity away from the centre need not hold for $c<-1/2$.

At $q=0$, $m=0$, $`h=\mathrm{arcosh}\,\sqrt2`$, one gets $1$ versus $2^{-1/3}\approx0.7937005$. Each individual log reading can have bounded error $\eta$, including residual nonlinear calibration. Then the log statistic has error at most $4\eta$. The two worst-case intervals are disjoint for $\eta<\log(2)/24\approx0.02888$, assuming exact scalar marks and hypotheses. The bound is sharp for independent box errors. With no control of nonlinear drift, an arbitrary mass variation can hide the signal again. For example a gap proportional to $T^{-1/3}$ in B units offsets the volume change in the nominal B signal ratio.

The comparison is conditional on actual access to records across the proposed minimum. A continuous null pulse with the same comoving wave number can be sampled in ideal transparent propagation. The calculation has no proof of preparation, repeated access, storage or backreaction control at those densities. An experiment in a simulator could test the statistic and the two instrument laws. It would not decide which metric the universe uses. A purely passive change of variables gives identical records from every consistently transformed apparatus.

## 4. A direct countercheck on replacing the gradient

Set $b=1,\ q=0,\ \delta=4$. Replacing the inherited B gradient coefficient by one means that the E-frame coefficient becomes $d(p)=(1+p^2)^{4/3}$. Use a flat torus as in [Turn](../Turn/README.md). Let $\phi=\epsilon\sin x_1$, $v=r=\sqrt3|\ell|$, $\ell=-1/2$, $P_{\rm metric}=\mathrm{diag}(a,L,L)$, $a=\ell+r\phi/2$. The spatial constraint is exact. Solve

```math
a^2/2-2aL+r^2/2+d(2(a+2L)/3)\,|\partial\phi|^2/2=0
```

for $L$ near $\ell$. This is smooth for small $\epsilon$ since the derivative at zero is $-2\ell$. In the normal bracket $A^{11}=2a-(4/3)d'(p)|\partial\phi|^2/2$. For lapses $1,2+\sin x_1$ the variation in this extra trace term is of order $\epsilon^2$, whereas the matter current already changes at first order. The bracket per unit coordinate volume equals
$$
r[d(2\ell)-1]\epsilon/2+O(\epsilon^2).
$$
Its nonzero leading coefficient is $0.658110934\ldots$. The [numerical replay](../../../../papers/observation-2026-12-24/Inside-R104/Volume/results.txt) solves the exact sheet equation and evaluates the integrated bracket. Keeping the inherited B gradient gives $d=1$ and zero instead. This second smooth example isolates the error in **how matter is coupled**. The first smooth example in Turn isolated the error in changing just the gravitational trace.

## 5. Count the energy of the standards and the duration of a reading

The ideal diagnostic neglects the instruments. Here is a robustness result with **finite positive source energy** in the homogeneous comparison. It tests the rival as a prescribed homogeneous model, without repairing its local constraint failure.

Take two cyclic phase variables with positive conserved actions $N,J$ and apparatus energy
$$
E_{\rm app}=mN+kJ V^{-1/3},\qquad m,k>0.
$$
This is an ideal homogeneous model of a rest standard and isotropically balanced massless modes. Treat their phase equations and form of the energy as input. Their stress follows from differentiating the same energy in volume. The total source is
$$
\rho=D F(V)/V^2,\qquad F(V)=1+a V+d V^{2/3},\qquad a=mN/D,\quad d=kJ/D .
$$
Hamilton's equations give the phase rates $m$ and $k V^{-1/3}$. Their ratio reads volume as before. The clock coordinate $x=\sqrt{2\gamma}\mathrm{sgn}(P)(\phi-\phi_0)$ now labels equal scalar increments, **not** the old vacuum log volume. It obeys $\dot x=2\sqrt{\gamma D}/V$. Use the source and volume of each hypothesized metric. In a passive reformulation of E one must transform this entire Hamiltonian too.

**E.** Set $\ell=\log V$. On the expanding branch $\ell'^2=F$ with primes denoting $x$ derivatives. Thus $\ell''=aV/2+dV^{2/3}/3$. If $F-1\le\eta$ throughout the interval, the log-frequency curvature is between $-\eta/6$ and zero. The second difference of a smooth function at steps $h$ is its second derivative integrated with the triangular weight $h-|t|$ from $-h$ to $h$. Therefore
$$
-\eta h^2/6\le\log\mathcal R_E\le0 .
$$
The exact value one in the original E test should **not** be used unchanged with a gravitating apparatus.

**B, zero tail.** Assume a smooth join with no waiting interval at the minimum $V_b$ where $\rho=\rho_c$. Centre the scalar marks there. Write $s=\log(V/V_b)$, $F_b=F(V_b)$ and $y=e^{-2s} F(V)/F_b$. The R101 homogeneous law gives
$$
s'^2=F(V)(1-y)=\frac{F(V)}{F_b}\left[F_b-e^{-2s}F(V)\right]\ge1-e^{-2s}.
$$
Indeed the ratio in front is at least one, and the bracket equals $1-e^{-2s}+aV_b(1-e^{-s})+dV_b^{2/3}(1-e^{-4s/3})$. Integration on either moving side from the minimum yields $|x|\le\mathrm{arcosh}(e^s)$. Thus $s(\pm h)\ge\log\cosh h$, and
$$
\log\mathcal R_B\le-\tfrac23\log\cosh h .
$$

**Finite readings.** Compare the two integrated phase increments over each window of half-width at most $\Delta$ in scalar units. Their ratio is a positive weighted average of the instantaneous ratio with weight given by the rest phase increment. With the same load bound in both models over all windows, $|\ell'|\le\sqrt{1+\eta}$ there. Consequently a window costs at most $\Delta\sqrt{1+\eta}/3$ in absolute log error per reading relative to the central instantaneous value. Include any additional log error $\sigma$ in the reported ratios after calibration. An affine log gain applied at the centres still cancels. Unspecified within-window drift must enter the error budget.

The two allowed intervals are strictly separated when
$$
8(\sigma+\Delta\sqrt{1+\eta}/3)
<\tfrac23\log\cosh h-\eta h^2/6 .
$$

For $`h=\mathrm{arcosh}\,\sqrt2`$, $\eta=1$ and $\Delta=0.01$, the inequality permits $\sigma=0.007$ per reading. The equipment may carry up to the scalar energy throughout this comparison. The source bound, centring, usable phase resolution and access across the minimum all need independent support. The unknown location of the minimum matters for the quoted margin. The calculation includes the energy of two ideal phase variables. It does not implement a quantum detector, charge preparation, a memory or the cost of transporting the readings.
