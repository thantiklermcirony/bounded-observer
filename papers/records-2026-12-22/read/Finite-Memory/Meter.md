[All studies](../../ORDER.md) · [Original source](../../collection/Finite-Memory/Meter.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The price of a reliable one-bit reading

[Guide](README.md) · [Optical theorem](Cycle.md) · [Local measurement](Local.md) · [Calculation](../../collection/Finite-Memory/meter.py) · [Output](../../collection/Finite-Memory/meter.txt)

**Result.** For the current channel below, with a tunable two-level meter, equal time windows and half the initial transverse circumference required at the deadline, let $A_{\min}(p)$ be the infimum of initial transverse area allowing a correct sign decision with probability at least $p$. Then

```math
 \boxed{\displaystyle
 \lim_{p\uparrow1}\frac{-\log(2p-1)\ A_{\min}(p)}{4\pi G_{\rm N}\hbar}
 =\frac{\pi\,\mathcal G_*}{32Q_*^2}\simeq 4.222880 .} \tag{1}
```

Thus cutting a small error rate by ten eventually requires ten times the area. The coefficient depends on the apparatus class, time windows and survival condition. This is a conditional result using the outgoing mean stress.

## 1. Specify the experiment

Use the [chiral current](Local.md) with its affine vacuum and normal ordering, $j=X'$, $\Gamma=4\pi G_{\rm N}$ and $s=u/L$. The initial torus has area $R^2$, initial radius derivative zero, and $y=r/R$. The five consecutive unit intervals in $s$ have the following roles.

| Interval | Incoming coherent mean for one sign | Meter |
|---|---|---|
| $[0,1]$ | zero | reference |
| $[1,2]$ | write, integral $\Delta>0$ in $u$ | full coupling |
| $[2,3]$ | zero | sample |
| $[3,4]$ | reset, integral $-\Delta$ | off |
| $[4,5]$ | zero | off, survival margin |

The second equally probable sign reverses the whole mean $c$. Closure avoids the infrared divergence of an uncompensated step. Only the final meter can be used to guess. Choose two nonnegative $L^2$ temporal densities of mass one in the reference and sample intervals. Let $w(s)$ be sample minus reference, $w_L(u)=w(u/L)/L$, $h(u)=\int_u^\infty w_L(v)dv$. Hence $h=1$ during the write and zero during reset.

Start a balanced qubit in the positive $x$ direction. Its controlled unitary is
$$
 U=\exp[i e Z J(h)/(2\hbar)],\qquad J(h)=\int h j ,
$$
where $Z$ has eigenvalues $\pm1$ and $e>0$ is an adjustable coupling. No charge quantization is assumed for this meter. It measures a difference, $\int w_L X$. Its support includes the write. It is distinct from the [charged particle that travels after the write](Route.md). Restricting this current measurement to the empty plateau would give zero signal.

The coherent mean of $J(h)$ is $\pm\Delta$. Its variance is $\hbar\mathcal G(w)/(4\pi)$ with

```math
 \mathcal G(w)=\int_0^\infty|\widetilde w(k)|^2\,\frac{dk}k
 =-\iint w(s)w(t)\log|s-t|\,ds\,dt .
```

The arbitrary additive constant cancels since $\int w=0$. See the [log-kernel derivation](../Live-Relay/Quantum.md). The off-diagonal meter element is one half the Gaussian characteristic function at $e/\hbar$. Its real part is the same for both signs and its imaginary part changes sign. The optimal binary contrast is therefore
$$
 \mathcal D=2p-1=e^{-e^2\mathcal G(w)/(8\pi\hbar)}
             |\sin\theta|,\qquad \theta=e\Delta/\hbar . \tag{2}
$$
The current commutator gives $U^\dagger j U=j+eZw_L/4$. Conditional on the two $Z$ branches, the outgoing coherent means are $\pm c\pm e w_L/4$. Disjoint supports imply identical squared means in every branch. The two inputs have the same unconditional outgoing excess energy
$$
 K=\int c^2du+\frac{e^2}{16L}\int w^2ds .
$$
Use the following *additional* optical hypothesis once on the outgoing channel,
$$
 -y''=\frac{\Gamma}{R^2y}\left[L^2 c(Ls)^2+e^2w(s)^2/16\right],\qquad
 y(0)=1,\quad y'(0)=0,\quad y(5)\ge1/2 . \tag{3}
$$
This counts the outgoing signal once. It grants an emitter and coherent controller capable of preparing that channel. It leaves out the controller's stress during the interaction, radiation in other modes and the source of the work. It neither quantizes the metric nor models stress fluctuations. Those restrictions define the scope of (1).

## 2. A sharp noise floor

Shift the origin to halfway between the reference and sample. More generally let the two intervals be $[-b,-a]$ and $[a,b]$, $`0<a<b`$. Write $K_{\rm ell}(k)=\int_0^{\pi/2}(1-k^2\sin^2 t)^{-1/2}dt$, using the [modulus convention](https://dlmf.nist.gov/19.2). Then

```math
 \boxed{\displaystyle \mathcal G_*=2\pi\frac{K_{\rm ell}(a/b)}
     {K_{\rm ell}(\sqrt{1-a^2/b^2})}.} \tag{4}
```

The minimizer among finite logarithmic energy measures is odd. On the positive interval its density is
$$
 \mu(x)=\frac{C}{\sqrt{(x^2-a^2)(b^2-x^2)}},\qquad
 C=\frac{b}{K_{\rm ell}(\sqrt{1-a^2/b^2})}.
$$
Normalization follows by $x^2=a^2+(b^2-a^2)\sin^2 t$. Its potential is

```math
 V(x)=\int_a^b\mu(y)\log\frac{x+y}{|x-y|}\,dy\qquad(x>0).
```

Differentiating inside the support in the principal-value sense is justified by subtracting the local value of the smooth interior density in a symmetric neighborhood. With $t=y^2$,

```math
 V'(x)=C\,{\rm PV}\int_{a^2}^{b^2}
 \frac{dt}{(t-x^2)\sqrt{(t-a^2)(b^2-t)}} .
```

An affine cosine substitution followed by the tangent half-angle gives zero on $(a,b)$ and $\pi C/\sqrt{(a^2-x^2)(b^2-x^2)}$ on $(0,a)$. In the first case the primitive is a difference of logarithms with cancelling principal values. The potential is continuous at both endpoints since the integrable inverse square-root singularity against the log kernel has local integral $O(\sqrt{\epsilon}(1+|\log\epsilon|))$. Using $V(0)=0$, the constant on the positive support is $\pi C K_{\rm ell}(a/b)/b$. The negative support has its opposite. Integrating gives (4).

For every other pair with the same two masses the mixed term against this potential cancels exactly. Thus $`\mathcal G(w)-\mathcal G_*=\mathcal G(w-w_*)\ge0`$. The identity extends to these finite-energy measures by the exponentially regularized Fourier kernel and its logarithmic limit. Zero difference requires identical Fourier transforms and hence identical measures. No symmetry assumption on the competitors was needed.

**At fixed nonzero coupling the best visibility costs infinite radiation.** The minimizing density is outside $L^2$. Truncating the endpoints symmetrically and renormalizing approaches the infimum by integrability of the log kernel. If any minimizing sequence had a bounded $L^2$ subsequence, a weak limit would keep its interval masses. Pointwise Fourier convergence and Fatou would force the unique minimizer into $L^2$, a contradiction. With fixed $L,e$ the energy term in (3) therefore diverges. A finite radius with a positive safety interval rules this out.

For the actual windows $a=1/2$, $b=3/2$, $`\mathcal G_*\simeq4.018918754`$. At $e^2/\hbar=1$ and $\theta=\pi/2$, the supremum success before imposing a finite area is **92.6111%**. Constant densities give $\mathcal G=9\log 3-8\log2$ by direct integration, or **92.0663%**. These figures are specific to this coupling and timing.

## 3. How the two sharp bounds meet

Let $`Q_*`$ denote the [two-pulse optimum](Cycle.md) at $d=w_{\rm reset}=g=1$, $\eta=1/2$. The idle reference before the signal leaves that optimum unchanged in the absence of the meter. Including its kicks as extra positive focusing gives

```math
 \frac{\sqrt\Gamma\Delta}R\le Q_*,\qquad Q_*\simeq0.305668152 .
```

This holds even if the signal changes direction within each interval. Set $\tau=-\log(2p-1)>0$ and $\alpha=\arcsin|\sin\theta|\in[0,\pi/2]$. From (2), achieving the target requires

```math
 \frac{e^2\mathcal G_*}{8\pi\hbar}
 \le\tau+\log\sin\alpha,\qquad
 \alpha\le\theta\le\frac{e R Q_*}{\sqrt\Gamma\hbar}.
```

Eliminating the coupling gives the finite bound

```math
 \frac{\tau A_{\min}(p)}{\Gamma\hbar}\ \ge\
 \frac{\mathcal G_*}{8\pi Q_*^2}
 \min_{\arcsin(e^{-\tau})<\alpha\le\pi/2}
 \frac{\tau\alpha^2}{\tau+\log\sin\alpha} . \tag{5}
```

The minimizing angle solves $2(\tau+\log\sin\alpha)=\alpha\cot\alpha$. The difference of the two sides increases strictly since its derivative is $\cot\alpha+\alpha\csc^2\alpha$. For the limit, replacing the denominator by $\tau$ and the angle by $\arcsin(e^{-\tau})$ already proves the required lower limit.

**Construction giving the upper limit.** Fix any finite-energy sampler $w$ and any $`0<q<Q_*`$. Reduce the optimal two-pulse profile to amplitude $q$ so the final radius has strict slack. Choose
$$
 e^2=8\pi\hbar\tau/\mathcal G(w),\qquad
 \Delta=\pi\hbar/(2e),\qquad R=\sqrt\Gamma\Delta/q .
$$
The contrast is exactly the target. The normalized signal profile stays fixed. The integrated additional forcing coefficient in (3) is $`\Gamma e^2\|w\|_2^2/(16R^2)=O(\tau^2)`$, so for sufficiently small $\tau$ continuous dependence preserves the margin. This construction has
$$
 \tau R^2/(\Gamma\hbar)=\pi\mathcal G(w)/(32q^2).
$$
Take the upper limit at fixed sampler and $q$ first, then let $`q\uparrow Q_*`$ and truncate less of the optimal sampler. This order avoids any assumption of finite energy at the noise floor. It proves (1). The result survives smooth approximations with interior support by the same slack argument.

**What changes physically?** The meter coupling goes to zero and the signal excursion grows without bound. Holding the coupling fixed rules out this route. Holding the area fixed also rules it out. The cost of the more accurate record is in the signal that prepares it. For fixed $L$, $\int c^2du\ge2\Delta^2/L$. This is an apparatus-dependent trade between preparation, available geometry and accuracy.

## 4. Finite checks and a deliberately incomplete control

The [program](../../collection/Finite-Memory/meter.py) uses $\Gamma=\hbar=L=1$. It integrates the log energy by quadrature independently of the elliptic formula. It removes an angular interval at each end of the sampler, rescales the density, and uses the optimal bare write and reset shapes. It chooses $\theta=\pi/2$ and solves for the actual radius with both kicks present. The last column is the achieved upper bound for the optimal cost in the same units as the lower bound.

| Required success | Example initial radius | Lower bound (5) on $\tau R^2$ | Constructed $\tau R^2$ |
|---:|---:|---:|---:|
| 90% | 4.59935 | 3.469054 | 4.720376 |
| 99% | 14.51274 | 4.153735 | 4.255088 |
| 99.9% | 45.94161 | 4.216027 | 4.225490 |
| 99.99% | 145.30315 | 4.222195 | 4.223023 |
| 99.999% | 459.50189 | 4.222812 | 4.222882 |

At 90% success, sizing the initial section for the signal alone then restoring the meter gives $y(5)\simeq0.45354$ against the required 0.5. The error becomes small in the high-accuracy limit. Both the lower bound and construction approach 4.222880. This is a numerical illustration of an analytic limit. There is no exact finite optimum claimed in this table.

## 5. Which conclusions survive a change of receiver?

The logarithmic noise floor and (1) concern this family of meters. Here is a separate statement using the more general [locality theorem](Local.md). Suppose each actual outgoing field has nonnegative local excess flux $j_{\rm out}$ with all of its energy $K_\pm$ carried before a fixed additional affine distance $d_0>0$. Suppose the same initially parallel outgoing constraint with radius at least $\eta R$ at the deadline holds separately for each sign. Integrating twice and using $r\le R$ gives
$$
 K_\pm\le (1-\eta)R^2/(\Gamma d_0).
$$
At fixed $R,d_0,\eta$ a local apparatus satisfying that theorem must then lose every fixed fraction of the optimal sign contrast as the pulse width goes to zero at fixed input energy. For the explicit qubit in that calculation, a necessary width is

```math
 \ell\ge \frac{1.79519\,\hbar}{(1-\eta)R^2/(\Gamma d_0)-I}
```

with a positive denominator. Nonnegative localized excess stress is an extra hypothesis for arbitrary quantum outputs. The theorem does not impose it through locality alone.

A broader optimization can genuinely differ. A device granted the entire incoming mode can in principle use the global binary measurement of [the incident calculation](../Live-Relay/Quantum.md). With a fixed closed shape and adjustable amplitude its input error falls exponentially with occupation. Its implementation and output stress have not been provided here. Establishing the cost of that operation within the same geometry is necessary before extending (1) to other devices.
