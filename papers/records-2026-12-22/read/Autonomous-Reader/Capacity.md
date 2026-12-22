[All studies](../../ORDER.md) · [Original source](../../collection/Autonomous-Reader/Capacity.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The price of a quiet clock reading is a capacity

**Bounded Observer · A quantum field, an energy cost and a geometry test · 21 December 2026**  
[Guide](README.md) · [Clock charge test](Price.md) · [Spatial reconstruction](Geometry.md) · [Two-time alternative](Echo.md) · [Calculation](../../collection/Autonomous-Reader/capacity.py) · [Results](../../collection/Autonomous-Reader/capacity.txt) · [Algebra](../../collection/Autonomous-Reader/Capacity.lean)

The classical reader loses a measurable clock charge. To see that change we may need to measure a very small momentum on top of a large uniform background. How quiet can a single reading be? The spatial weight must collect all of the response inside a region and must vanish outside a larger region. Let it vary freely between them.

In a specified free quantum field, the best leading cost as the allowed standard deviation $\sigma$ tends to zero is

```math
 \boxed{\lim_{\sigma\downarrow0}\sigma^2 E_{\min}(\sigma)
       =\frac18\,\mathrm{Cap}.} \tag{1}
```

The capacity is the minimum classical gradient energy integral with unit and zero boundary values, **without** the Hamiltonian's factor of one half. It is also the coefficient of a symmetric field displacement test and a short-time commutator. The result permits arbitrary states, including entanglement and modes outside the observation region. The upper construction assumes control over a collective incoming mode. No energy needed to manufacture that control is included.

## 1. Precisely which theory and which reading?

Use $\hbar=1$. On a static patch with real canonical fields in a chosen material chart, take
$$
 H=\tfrac12\left(\langle\pi,B\pi\rangle+\langle\phi,L\phi\rangle\right),
 \qquad L=-\partial_i A^{ij}\partial_j .
$$
Here $B$ is a smooth positive multiplication coefficient and $A$ a smooth symmetric positive tensor density, with the integration measure of the chart. Take a bounded cavity with fixed zero field on its boundary and uniformly elliptic coefficients, with both $B$ and $B^{-1}$ bounded, or the flat massless theory on all of three-space with $B=1,A=I$. The first case removes zero-mode ambiguities. In the second case use the ordinary free Fock representation and the completion in gradient norm. Quantize around a known classical mean and subtract vacuum energy. The energy $E$ in (1) counts excitation in fluctuations around that mean. It is also a lower bound on the corresponding total excitation required at fixed mean. A displaced state can carry additional energy. The homogeneous rolling background on infinite space has infinite total energy. We use finite fluctuation energy relative to the stipulated background.

Measure $`P(w)=\int w\,\pi`$. The allowed real weights have finite form energy, equal one on the prescribed open inner region and zero on the open exterior of the larger region. Use nested regular regions with intervening space and a nonempty admissible class. Equality in these open regions is almost everywhere. This is a **direct spatial sum with fixed gain**. It does not cover arbitrary nonlinear estimators or a detector measuring a known waveform by a different filter. Write
$$
 C[w]=\langle w,Lw\rangle=\int A^{ij}\partial_iw\partial_jw,\qquad
 \mathrm{Cap}=\inf_{\rm allowed}C[w].
$$
The admissible set in the form space is closed and affine. Its minimum-norm element is denoted by $`w_*`$. In three-space the homogeneous Sobolev inequality ensures distributional convergence under form convergence. The compact outer support also makes each admissible weight square-integrable. The minimum is positive for the ordinary nonempty regions here. Minimize over both state and weight subject to $`\mathrm{Var}\,P(w)\le\sigma^2`$.

## 2. A state that reaches the coefficient

Transform to $Q=B^{-1/2}\phi,\ P=B^{1/2}\pi$ with frequency operator $\Omega=(B^{1/2}LB^{1/2})^{1/2}$. This is a canonical change of field variables defining the reference free representation. Put $h=B^{-1/2}w$. The vacuum variance of the selected momentum is $v_w=\langle h,\Omega h\rangle/2$. The one mode it samples is proportional to $\Omega^{1/2}h$. Its mean frequency equals $C[w]/(2v_w)$. This does not require the mode to be a frequency eigenvector.

Squeeze its momentum by a factor $s=\sigma/\sqrt{v_w}<1$, leaving orthogonal modes in vacuum. The occupancy is $(s^{-1}-s)^2/4$ and the energy is
$$
 E=\frac{C[w]}{8\sigma^2}(1-\sigma^2/v_w)^2. \tag{2}
$$
Thus the upper coefficient follows with $`w=w_*`$. Alternatively take smooth admissible approximations and let their Dirichlet energies tend to capacity after taking the precision limit.

## 3. A matching lower bound for all states

Let $U$ be the union of the two open regions on which the weight is fixed. Choose any real smooth compact test $f$ in $U$. Then
$$
 [\phi(f),P(w)]=i d_f,\quad d_f=\int fw,\qquad
 K_f=\tfrac12\langle f,L^{-1}f\rangle,\qquad
 v_f=\tfrac12\langle B^{1/2}f,\Omega^{-1}B^{1/2}f\rangle .
$$
The pairing $d_f$ is independent of the transition of $w$. The inverse of $L$ denotes the finite-energy weak solution. In three-space $K_f$ and $v_f$ are finite for every such test, including tests of nonzero integral.

Write $\phi(f)=a(z)+a^\dagger(z)$ with $z=\Omega^{-1/2}B^{1/2}f/\sqrt2$. Its squared norm is $v_f$ and $`\|\Omega^{-1/2}z\|^2=K_f`$. Cauchy–Schwarz applied to the annihilation amplitudes in the energy norm gives $`\|a(z)\Psi\|^2\le K_f E`$ on a centred state. The creation commutator adds $v_f$ to this squared norm. One may equivalently use centred annihilation operators, subtracting the means before this estimate. Purification covers mixed states. The uncertainty inequality and the triangle inequality imply
$$
 \frac{|d_f|}{2\sigma}\le \Delta\phi(f)
 \le\sqrt{K_f E}+\sqrt{K_f E+v_f}.
$$
For $d_f\ne0$ this gives the finite bound

```math
 \boxed{\sigma^2 E\ge
 \frac{d_f^2}{16K_f}
 \left(1-\frac{4\sigma^2v_f}{d_f^2}\right)_+^2.} \tag{3}
```

The lower coefficient after optimizing the test is exactly the one in (1). To see this, write $\mathcal H$ for the real completion in the norm $`\|w\|_{\mathcal H}^2=C[w]`$. Let $\mathcal V$ be the space of variations vanishing on $U$. The minimizer $`w_*`$ is orthogonal to $\mathcal V$. The closed span of $L^{-1}f$ for the chosen tests is $\mathcal V^\perp$, because its orthogonal complement consists exactly of functions with zero pairing with every test in $U$. This span can be approximated by single tests by linearity. Consequently

```math
 \sup_f\frac{d_f^2}{2K_f}
 =\sup_f\frac{|\langle w_*,L^{-1}f\rangle_{\mathcal H}|^2}{\|L^{-1}f\|_{\mathcal H}^2}
 = C[w_*].
```

First take the lower limit in (3) at a **fixed** test, then optimize. This avoids exchanging a singular test limit with an energy limit. Together with (2) this proves (1) and includes weights that depend on the requested accuracy.

## 4. A finite test at the clock's scale

In flat space use concentric radii $a=4.10$ and $b=4.25$ in sampling-radius units. This covers the entire classical response on the laboratory slice $t=3$. The [flux argument](Price.md) lets that classical integral be evaluated on the laboratory slice. Here we explicitly assume a free clock fluctuation on this fixed slice. We have not quantized the fluctuating material slice itself.

The minimizing weight is constant one to $a$, then $(1/r-1/b)/(1/a-1/b)$, then zero. Direct integration gives $\mathrm{Cap}=4\pi/(1/a-1/b)$. A sharp discontinuous edge has infinite gradient energy. To evaluate (3) take $f$ equal to the difference of two unit-mass constant volume densities on $[a-\epsilon,a]$ and $[b,b+\epsilon]$. Smooth approximation justifies these tests. Then $d_f=1$. The angular average of $1/|x-y|$ is $1/\max(r,s)$ by direct integration. The outer shell's self pairing is at most its pairing with the inner shell. Thus

```math
 K_f\le K_+=\frac{1/(a-\epsilon)-1/(b+\epsilon)}{8\pi},\qquad
 v_f\le\sqrt{K_+\|f\|_2^2/2}.
```

The last inequality uses spectral Cauchy–Schwarz. The squared norm is the sum of reciprocal shell volumes.

Use the [earlier illustrative split](../Physical-Reader/Load.md) rounded to $t_s^2=4747$, and take $x=0.001t_s$, $b_s\ge t_s$. Suppose the background, gain and first record are known exactly apart from the bounded classical error. To make a standard deviation in $\mathcal P$ of $0.00002$ or smaller sufficient for any allowed first gain, choose the direct momentum target

```math
 \sigma=0.00002\,(1-0.000096)^2 x^2/t_s
 \simeq1.378\times10^{-9}.
```

This is an illustrative precision requirement on one contribution to the error. A standard deviation does not guarantee a particular decision on each trial.

| Quantity | Result in sampling units |
|---|---:|
| Capacity divided by eight | 182.47417 |
| Lower energy at $\epsilon=10^{-5}$ | $9.612\times10^{19}$ |
| Upper energy from (2), rounded up | $9.614\times10^{19}$ |
| Background kinetic energy of the clock in the ball of radius 4.25 | $7.632\times10^5$ |

The upper bound uses $`\sigma^2<v_{w_*}`$, also immediate from (3)'s uncertainty estimate in vacuum with the same test. Energies are in $\hbar c/R_{\rm sample}$. A large ratio compared with the background makes an undisturbed semiclassical apparatus assumption particularly questionable. The clock's local energy in that ball is a scale comparison. An incoming state could have been prepared far away. The calculation prices fluctuation suppression on the outgoing slice, without constructing such a state from an interacting input.

**What follows.** The classical difference is physically specified. A direct one-run measurement at the conservative target would require a very different energy supply in this quantum model. Alternative observables, repeated trials, side information, changed readout regions and a joint measurement of initial and final data are separate experiments. [The echo test](Echo.md) follows one of these alternatives. [The geometry test](Geometry.md) shows how to estimate the leading coefficient without preparing an extremely quiet state.
