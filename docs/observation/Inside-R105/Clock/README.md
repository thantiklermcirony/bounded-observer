[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R105/Clock/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Two qubits, one moving scalar and a record of volume

[R105](../README.md) · [What cancellation tests](../Echo/README.md) · [Budget](../../../../papers/observation-2026-12-24/Inside-R105/Clock/check.py) · [Results](../../../../papers/observation-2026-12-24/Inside-R105/Clock/results.txt) · [Independent numerical tests](../Replay/README.md)

**Existence result for a chosen reduced quantization.** Two qubits couple at three scalar marks. The first feels a rest energy. The second feels an energy that redshifts like light. Each transfers a binary result to a degenerate memory. With the recorded assumptions, the probability of getting the correct pair in a single run exceeds **0.995** under either of two hypotheses. The result includes the energy of the interactions in the generator, quantum uncertainty of the scalar trigger, finite bandwidth and finite contact duration.

This is a construction in homogeneous quantum mechanics. The register couplings are postulated. No fully local gravitational completion for the bouncing hypothesis is claimed. An equal clock and a common volume argument in the two couplings carry physical content. The construction is an attempt to make those choices testable, not evidence that nature made them.

## 1. How to set up the comparison

Use [the canonical clock chart](../Echo/README.md) with $s$ the scalar coordinate, $P$ its momentum, $x$ the geometric time variable and $-W$ the momentum conjugate to $x$. Compare
$$
L_E=e^x/2,\qquad L_B=\cosh x,\qquad V=LW .
$$
These are the expanding Einstein law $g=p^2$ with $p=-2e^{-x}$ and the zero-tail law $g=\sin^2 p$ with $p=-2\arctan e^{-x}$, respectively. Both have $dp/dx=1/L$. On the unloaded positive branch $W=P$, $ds/dx=1$. The apparatus tests which volume controls the two material energy terms. A canonical rewriting that transforms all apparatus terms along with the geometry produces exactly the same readings.

Assume a periodic scalar $s$ with period $2\pi$. Only one pass is needed. All apparatus controls are functions of this **quantum** variable, with no interventions at scheduled values of $x$. The observation domain is $-1\le x\le1.25$. Put

```math
h=\log 2,\quad w=0.05,\quad b=0.006,\qquad
f(t)=\frac{4}{3w}\cos^4\!\frac{\pi t}{2w}\ \ (|t|\le w)
```

with zero outside and periodic extension. The integral over one period is one. Assume two independent settings $|\zeta_a|,|d_a|\le0.01$ for each of $a=1,2/3$, describing log gain and log gain slope in scalar units. Define
$$
r_a=e^{ah},\quad S_a=(r_a+r_a^{-1})\cosh(h)^a-2>0,\qquad A_a=2\pi/S_a .
$$

For a qubit with projectors $Q_0,Q_1$ onto its computational states, write
$$
F_a(s)= A_a e^{\zeta_a+d_a s}
\left[(r_a f(s+h)+r_a^{-1}f(s-h))Q_0+2f(s) Q_1\right].
$$
Use $`-\pi<s\le\pi`$ in the exponent and extend periodically. The support stays away from the cut. For a strictly positive common baseline let $M=I+F_1$ for the first qubit, $K_{\rm light}=p_0^{1/3}(I+F_{2/3})$ for the second. The classical source is $M+K_{\rm light} V^{-1/3}$. Every branch has nonnegative energy. Negative signs in a phase comparison come from occupying the **other** state. The light normalization is chosen for a known nominal charge $p_0$.

Start each qubit in the $+1$ eigenstate of Pauli $X$, each of two target bits in state zero. For each pair use $G_a=\pi\Pi_-^{\rm probe}\Pi_-^{\rm bit}$ with $\Pi_-=(I-X)/2$. The copy term is $R(s)=f(s-1)\sum_a G_a$. It shifts the scalar momentum to $P+R$ in the scalar energy. In the free translation limit the integrated action flips the corresponding target iff its probe has $X=-1$. This reversible gate writes in a specified basis. It does not clone an arbitrary state or include the cost of resetting the bits.

## 2. A positive finite dynamics

Take $p_0=2^{48}$, $K=2^{24}$, and keep exactly the scalar modes $p_0+n$, $-K\le n\le K$, with orthogonal projection $\Pi$. Hats below signify compression of multiplication to this band. The Hilbert space including both probes and both bits has dimension $`16(2K+1)=536\,870\,928`$. Define
$$
P=\mathrm{diag}(p_0+n),\quad D=P+\widehat R,\quad
A=L D^{-1/2}\widehat M D^{-1/2},\quad
B=L^{2/3}D^{-2/3}\widehat K_{\rm light}D^{-2/3}.
$$
Choose the following ordering for the reduced Hamiltonian.
$$
Y=\left[I+Y^{1/2}A Y^{1/2}+Y^{1/3}B Y^{1/3}\right]^{1/2},
\qquad W=D^{1/2}Y D^{1/2},\qquad i\partial_x\psi=W\psi .
$$

When the matrices commute, this is exactly the reduced energy equation of Echo with $P$ replaced by $D$. The congruence is a choice where they do not commute. The [material construction](../Material/README.md) gives one way to obtain these positive energy coefficients in the classical Einstein sector using additional scalar-dependent interactions. It does not derive the quantization or a local theory for B.

Here are uniform estimates on the entire observation interval. Denote by $`M_*`$ an upper bound for

```math
L\|M\|+L^{2/3}\|K_{\rm light}\|/p_0^{1/3}.
```

Use $L\le\cosh(1.25)$, peak pulse $4/(3w)$ and the largest branch coefficient 2. One gets $`M_*<3000`$. Put $`G_*=2\pi\,4/(3w)`$, $p_-=p_0-K$, $`p_+=p_0+K+G_*`$. Then $p_- I\le D\le p_+I$ and

```math
\|A\|+\|B\|\le \rho=(M_*/p_-)(p_0/p_-)^{1/3}<1.1\times10^{-11}.
```

The fixed point map preserves $I\le Y\le(1+\rho)I$. For $`0<t<1`$, $Y^t$ is $t$-Lipschitz in operator norm there. To see this integrate

```math
Y^t=\frac{\sin\pi t}{\pi}\int_0^\infty z^{t-1} Y(zI+Y)^{-1}\,dz .
```

By the resolvent identity the difference without the scalar weight is bounded by $`z\|\Delta Y\|/(1+z)^2`$. The remaining integral is the scalar derivative at one. The inner map has Lipschitz constant at most $`\sqrt{1+\rho}\,\rho`$ by the product rule for differences. The outer square root halves this bound. This proves existence and uniqueness on the interval and continuous dependence on $x$. A larger solution is excluded by $`\|Y\|^2\le 1+\rho\|Y\|`$.

For $Z=Y-I$ subtract $A+B$ from both sides of $2Z+Z^2=Y^{1/2}A Y^{1/2}+Y^{1/3}B Y^{1/3}$. The same estimate gives $`\|Z-(A+B)/2\|\le 2\rho^2`$. The mass congruence cancels all $D$ powers at first order. The light congruence leaves factors $(p_0/D)^{1/6}$ on both sides of the compressed unit-charge coefficient. Define

```math
d_*=\max\{(p_0/p_-)^{1/6}-1,\ 1-(p_0/p_+)^{1/6}\}.
```

With $U(x,s)=R(s)+\tfrac12\sum_a L(x)^a (I+F_a(s))$, one has

```math
\|W-(P+\widehat U)\|
\le 2p_+\rho^2 + M_*(2+d_*)d_*/2 < 4\times10^{-5}.
```

Here $`d_*<10^{-8}`$. This bounds the whole propagator error by the integral of the norm difference. It compares two evolutions in the same Hilbert space. The full model uses $W$, including the energy and mutual influence of both probes.

## 3. What the clock writes in the limit of free translation

First analyze $-i\partial_s+U(x,s)$ on the full circle. Prepare the envelope $\chi(u)$ proportional to $\cos^4(\pi u/(2b))$ for $|u|\le b$, zero elsewhere, normalized in $L^2$. At $x=-1$ the state is $e^{ip_0 s}\chi(s+1)$ times the probes and blank bits. On a characteristic $s=x+u$ the system evolves by the matrix $U(x,x+u)$. For every occupied offset, the three controlled phases finish before the copy gate begins. The complete gate ends before $x=1.1$. The two bits are available together on $[1.1,1.25]$. No infinite storage time is asserted.

Write $c_{-1}=r_a,c_0=-2,c_1=r_a^{-1}$. Up to a sign convention the relative phase in units of $\pi$ is

```math
T_a(u)=\frac{e^{\zeta_a}}{S_a}\sum_{j=-1}^1 c_j\int_{-w}^w
f(t)e^{d_a(jh+t)}L(jh+t-u)^a\,dt .
```

The identity baselines cancel. The probability of a bit one is $\sin^2(\pi T_a/2)$. The scalar can remain entangled with the probes. A uniform bound for every $u$ bounds the final marginal without measuring or discarding particular offsets.

**E.** The weights cancel the exponential at every offset and for the full pulse duration. Only the slope error survives in the sum, as $2(\cosh(d_a h)-1)$. With $c=d=0.01$ bounding the gain and slope in absolute value,

```math
|T_a|\le \frac{e^{c+(a+d)w+ab}2^{-a}}{S_a}\,2(\cosh(dh)-1)<0.00006 .
```

**B.** At zero offset, no miscalibration and infinitesimal width the definition of $S_a$ gives $T_a=1$. The following bounds retain all three uncertainties. Set

```math
t_0=ab+dh,\quad H=e^{t_0}(t_0^2+a b^2)/2,\quad
J=e^{t_0+(a+d)w}[(a+d)^2+a]\,\sigma_f^2/2,
\quad \sigma_f^2=w^2(1/3-5/(2\pi^2)).
```

Here $\sigma_f^2$ is the pulse second moment from integrating the cosine expansion. At $t=0$ interpolate from zero offset and slope to $u,d_a$ linearly. The log derivative along this interpolation has magnitude at most $t_0$, its second derivative at most $a b^2$. Taylor's remainder for the function itself is thus at most $H$ times the central unperturbed value in each term. At first order the outer terms carry opposite signs, leaving the factor $r_a-r_a^{-1}$. The middle term has zero linear change. Next vary $t$. The first moment cancels and the second derivative costs at most $J$ after integration in the same units. Consequently
$$
|T_a-1|\le e^c-1+\frac{e^c}{S_a}
\left[(r_a-r_a^{-1})\cosh(h)^a(a b\tanh h+dh)+(S_a+4)(H+J)\right]<0.030.
$$

Under either hypothesis the chance of a wrong result in each bit is at most $(0.030\pi/2)^2<0.0023$. The bound is conservative. The two outcomes may be correlated.

## 4. Bringing the comparison into the finite band

Now initialize the finite system with the normalized projection of the preceding state. Remove the carrier $e^{ip_0(s-x+ x_{\rm start})}$ and bound the Fourier tail of the full-circle solution uniformly in $x$. Put $`D_*=2\pi/w+d`$ and
$$
C=\frac83\left[2\pi+\tfrac12\sum_a (r_a+2+r_a^{-1})
  A_a\cosh(1.25)^a e^{c+d(h+w)}\right]<180 .
$$
On each occupied characteristic the integral of $`\|\partial_s^j U\|`$ over the observation interval is at most $`C D_*^j`$ for $1\le j\le4$. The cosine expansion has nonnegative coefficients with sum one before normalization and maximum frequency $2\pi/w$. Each pulse contributes at most $2w$ times the corresponding derivative bound. Its first three derivatives vanish at the endpoints, so the piecewise fourth derivative is the weak derivative. The constant baselines have zero scalar derivatives.

For clarity, take the internal propagator $B_x(u)$ along the characteristic, separate from the envelope. Its derivative norms in $u$ satisfy a recursion from the differentiated Schrödinger equation and unitarity. With $U_0=1$ define

```math
U_j=\sum_{k=1}^j {j\choose k} C D_*^k U_{j-k}.
```

Then $`\|\partial_u^j B_x(u)\|\le U_j`$ on the support. The normalized packet derivative norms through order four are bounded by $`q_*^j=(2\pi/b)^j`$ by orthogonality on its support. Thus the full $`j`$th derivative has $L^2$ norm at most $`E_j=\sum_{i=0}^j {j\choose i} q_*^i U_{j-i}`$. Equivalently

```math
E_0=1,\qquad E_j=q_*^j+\sum_{k=1}^j {j\choose k} C D_*^k E_{j-k}.
```

By Parseval the tail norm is at most $\tau=E_4/(K+1)^4<2\times10^{-9}$. Compare the normalized finite solution with the projection of the full one. The initial normalization changes the projection by at most $\tau$. The projection of the free generator commutes with the band, while omitted input to $U$ costs $`\|U\|\tau`$ per unit time. Restoring the final tail costs another $\tau$. Together with the nonlinear generator estimate the vector norm distance is bounded by
$$
(2+2.25\cdot1900)\tau+2.25\cdot4\times10^{-5}<10^{-4}.
$$
We used $`\|U\|\le M_*/2+G_*<1900`$. The event probability difference for pure states is at most their norm distance by the trace distance formula. A union bound on the two ideal errors and this last loss prove
$$
\Pr_E(00)>0.995,\qquad\Pr_B(11)>0.995
$$
at each fixed reading in $[1.1,1.25]$. The probabilities refer to separate preparations. No repeated-observation assumption is required.

## 5. What the price means

The large charge suppresses changes of the scalar translation by the apparatus. The scalar itself gravitates. On the free ray $V=L p_0$, so increasing charge scales the volume with it at a fixed geometric mark. The proof operates with a chosen cell and finite mode band. It does not show the engineering feasibility, optimality, causal distribution of the interactions or invariance of the apparatus under arbitrary cell rescaling. The construction assumes a prepared packet centred near a specific relative clock offset, calibrated strengths and stored degenerate bits. In particular the B test needs coverage near the proposed turn. It does not establish the availability of that preparation.

Related finite autonomous clock constructions include [Woods, Silva and Oppenheim](https://arxiv.org/abs/1607.04591). Here the response, ordering and bounds are for the specified constrained model. The [script](../../../../papers/observation-2026-12-24/Inside-R105/Clock/check.py) evaluates conservative scalar estimates. No matrix of dimension 536 million was simulated. The separate [replay](../Replay/README.md) checks explicit smaller systems. The [Lean file](../../../../papers/observation-2026-12-24/Inside-R105/Bridge.lean) checks algebraic steps, including combining the rounded bounds. The operator estimates and all physical identifications are written arguments.

## 6. A smaller sufficient construction

The [budget script](../../../../papers/observation-2026-12-24/Inside-R105/Clock/results.txt) also checks $K=2^{18}$, $p_0=2^{36}$, total dimension 8,388,624. Retune $K_{\rm light}$ with that charge. The fixed point proof uses $\rho<3\times10^{-8}$ here. The actual uniform bounds from section 2 are $`M_*<1486`$ and $`\|U\|<920`$. The latter is important for this smaller construction.

Use the exact total variation $\int |f'|=8/(3w)$ and $\int f=1$. Take $C_1=180(20.01)$ and $C_j=180(126)^j$ for $j=2,3,4$ as bounds on the integrals of the derivative norms along any occupied characteristic. A better majorant keeps their time ordering. For fixed offset set $`b_j(x)=\|\partial_u^j U(x,x+u)\|`$. The differentiated equation bounds $`\|\partial_u^j B_x\|/j!`$ by the degree-$`j`$ coefficient of

```math
\exp\left(\sum_{k=1}^4\frac{t^k}{k!}\int_{-1}^x b_k(v)\,dv\right).
```

Indeed, differentiating this scalar series in $x$ gives the same triangular recursion with equality. Compare successively from the constant term using the integral inequality for the unitary propagator. The coefficients are nonnegative. Substitute the integrated bounds and multiply by $e^{1048t}$ for the envelope. With $m=1048+C_1$, the fourth derivative norm is at most
$$
m^4+6m^2 C_2+3C_2^2+4m C_3+C_4 .
$$
This gives $\tau<1.85\times10^{-7}$ and total vector error below $0.00268$. Project onto the event that at least one bit is wrong **before** squaring. Its probability is at most $(\sqrt{0.0046}+0.00268)^2<0.005$. This improves resource sufficiency. It gives no lower bound on the resources necessary.
