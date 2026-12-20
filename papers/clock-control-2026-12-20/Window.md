# How long must the two meters interact?

[Illustrated guide](When-the-Meter-Returns.pdf) · [Two meters](Pair.md) · [Radiation](Radiate.md) · [Exact certificate](Window.py) · [Transcript](Window.txt) · [Lean arithmetic](Duration.lean)

A light signal has reached the other lab. Has there been enough time for the two probes to become entangled? For the point or radially smeared axial vacuum coupling of Pair, even a full round trip is too short.

**Conditional result.** Measure time in units of the one-way light time between centres. Put both effective drives in a common interval of length $D$, including quiet gaps. Thus $D$ is the wave speed times the effective duration divided by the centre distance. This timing theorem does not cover the extended line actuator or arbitrary distributions along the axis.

| Duration | Result after tracing out the field |
|---|---|
| $D\le 2.377$ | No allowed pulse pair entangles initially separable probes, at any strength. |
| $D=2.378$ | An explicit pair of identical profiles gives an entangled state, even at the small variance $v=0.001$. |
| Larger windows | The same example fits. A longer pulse in [Pair](Pair.md) gives a substantial Bell score at a different strength. |

The middle row is a strict sign result. It gives no useful experimental resolution by itself. Entanglement does not automatically give an observable violation of a particular Bell inequality.

This threshold depends on the model. Assume the flat, linear, quantized transverse traceless field and vacuum, scalar commutators with Weyl relations, conserved axial quadrupoles with no overlapping contacts, no other interaction, independent initial probes and field, and fixed qubit label coupling throughout. Take real compact profiles, either smooth or in the finite-norm closure specified below. The two profiles, strengths and signs can differ. No intermediate rotations, measurements or feedback. Do not extend this bound to arbitrary quadrupole orientations, an arbitrary mediator, initially excited fields or the full nonlinear gravity problem. Work on scalar fields such as [Hidaka, Iso and Shimada](https://arxiv.org/abs/2211.09441) already connects two-way influence and loss of coherence. Here we bound the optimization over pulse shapes for a particular tidal coupling.

## 1. The test for entanglement

Write $v_A,v_B$ for the vacuum variances of the two integrated couplings, $c$ for their symmetrized covariance and $u,w$ for the directional gains of [Pair, section 2](Pair.md). Set $\alpha=(u+w)/2$. Use $X=+1$ for both initial qubits. Put $r=e^{-2v_A}$, $s=e^{-2v_B}$ and $`d_\pm=rs\,e^{\mp4c}`$.

Transpose the B indices in the output matrix and multiply by four. In the basis pairing opposite labels, the symmetric and antisymmetric blocks have diagonals $1\pm d_-,1\pm d_+$ and upper off-diagonal $s e^{-2iw}\pm r e^{2iu}$. Only the minus determinant can be negative. The determinants are
$$
 (1-r^2)(1-s^2)\ \pm\ 2rs[\cosh(4c)-\cos(4\alpha)] .
$$
Thus the output is entangled exactly when

$$
 \sinh^2(2c)+\sin^2(2\alpha)>\sinh(2v_A)\sinh(2v_B).
 \tag{1}
$$

This uses the [two-qubit partial transpose criterion](https://arxiv.org/abs/quant-ph/9605038). For any other pure product input the output is the plus-input matrix multiplied on each side by local diagonal filters and their adjoints. Take each filter to have diagonal entries $\sqrt2$ times the corresponding input amplitudes. This proves the exclusion for all separable inputs by convexity.

If $c^2+\alpha^2\le v_Av_B$, (1) is impossible. Cauchy–Schwarz on the positive series gives $\sinh(2v_A)\sinh(2v_B)\ge\sinh^2(2\sqrt{v_Av_B})$. The series for $\sinh^2(2t)$ starts at $4t^2$ with nonnegative remaining coefficients. Use $\sin^2(2\alpha)\le4\alpha^2$. Conversely if the quadratic inequality fails strictly, scale both drives down together. All four parameters shrink quadratically in drive amplitude, so (1) holds for sufficiently small nonzero amplitude. Zero variance implies zero drive in the class below.

## 2. The two real kernels

Use units with wave speed and separation one. For each lab with a radial compact spatial profile, convolve its time profile with the probability density of a single axial coordinate in that profile. This is the **effective drive** $f_i$, including its real strength. The operation multiplies its frequency transform by the radial form factor. It works for the cross response by the two shell averages in Pair and for the covariance by the angular integral below. The two source radii must sum to less than one. If both original drives fit a common duration $D_0$ and each radius is at most $d$, the effective drives fit $D_0+2d$.

Set $g_i=f_i''$. Its integral and first moment vanish. Divide out the common positive normalization $1/(240\pi\hbar\mu)$ from each of the four quantities in the quadratic comparison, absorbing quadrupole strengths in the drives. This does not change the comparison. Then the variance is

```math
 J(g_i)=\int_{\mathbb R}|\omega|\,|\widehat g_i(\omega)|^2\frac{d\omega}{2\pi}
```

and the normalized cross quantities $\alpha,c$ are bilinear integrals against $`g_A(t)g_B(t')\,dt\,dt'`$ with kernels at $z=|t-t'|$ given by

$$
 K_R(z)=\frac{15}{4}(z^3-z)\mathbf1_{z>1},\qquad
 K_C(z)=\frac{15}{4\pi}(z^3-z)\log\left|\frac{1+z}{1-z}\right| .
 \tag{2}
$$

Take the continuous value zero at one.

**Response.** The retarded term for a common drive is $15[3A(1)-3A'(1)+A''(1)]$ in these units. For different drives use the symmetric cross autocorrelation. To move both pairs of derivatives onto the kernel, take its fourth derivative in the signed lag. On the positive half-axis the fourth derivative of $(z^3-z)\mathbf1_{z>1}$ is $`6\delta_1+6\delta'_1+2\delta''_1`$. The negative half is its reflection. There is no contribution at zero. This gives precisely the two directional terms with the factor of one half.

**Shared fluctuation.** The normalized angular weight of the axial projection is $p(x)=15(1-x^2)^2/16$ on $[-1,1]$ and zero elsewhere. Its transform multiplies $|\omega|$ in the cross variance. In real time this is the Hilbert transform of $p'$. Dividing $x^3-x$ by $z-x$ in the principal value integral gives $K_C$ plus $15(4/3-2z^2)/(4\pi)$. The polynomial integrates to zero by the two missing moments. Dropping the covariance altogether changes the entanglement test.

## 3. What has to be optimized

Set $L=D/2$, translate the window to $[-L,L]$ and put $h(x)=g(Lx)$. The norm $J$ is unchanged. Each kernel on $[-1,1]$ becomes $L^2 K(D|x-y|/2)$. In the real Hilbert space with squared norm $J$ and the two moments removed, denote the symmetric bilinear forms by $R,C$. Use the closure of smooth compactly supported functions with these moments. Every such smooth function is a second derivative of a compact drive by integrating twice from the left endpoint.

For two unit vectors the length of the pair of real bilinear values equals the largest linear combination with coefficients $(\cos\phi,\sin\phi)$. The forms are bounded by the estimates below. A symmetric form has the same supremum on pairs as on equal arguments in absolute value. This follows by polarizing and using the parallelogram law. The exact criterion for some entangling pulse is therefore

$$
 B(D)=\sup_{J(h)=1}\sqrt{R(h,h)^2+C(h,h)^2}>1 .
 \tag{3}
$$

This removes the need to guess two switching functions, their relative delay and their relative strength. The function $B$ is nondecreasing since a longer window admits all shorter drives. It is continuous by uniform continuity of the scaled kernels on compact ranges and the norm bound below. Thus there is a critical duration $`\inf\{D:B(D)>1\}`$, and at equality with the threshold there is no strict entanglement. The two certified evaluations bracket this number. No assumption of a unique maximizing pulse enters.

## 4. Reduction to two finite matrices with a uniform error

Let $`\rho(x)=\sqrt{(1-x^2)_+}`$ and let $U_j,T_j$ denote Chebyshev polynomials of the second and first kind. Use

```math
 e_m(x)=\sqrt{2/(\pi m)}\,\rho(x) U_{m-1}(x),\qquad m=1,2,\ldots
```

By [Radiate, section 6](Radiate.md) and [Dyda, Kuznetsov and Kwaśnicki](https://arxiv.org/abs/1509.08529), $|\partial|(\rho U_{m-1})=m U_{m-1}$ inside the interval. Hence the $e_m$ are orthonormal for $J$. For smooth compact $h$ the coefficient at $m$ is $\sqrt{2m/\pi}\int h U_{m-1}$. The first two coefficients vanish. Chebyshev Parseval applied to $h/\rho$ with weight $\rho$, then Bessel for $J$, gives

$$
 \int |h|^2\le\int |h|^2/\rho=\sum_{m\ge3}|\langle e_m,h\rangle_J|^2/m\le J(h)/3 .
$$

The estimates extend to the closure. The basis functions with $m\ge3$ belong to it by the endpoint cutoff argument in Radiate, followed by adjusting the two moments with two fixed smooth bumps with different centres. For polynomial kernels the finite expansion uses only polynomial moments, so no unproved completeness in the energy norm is required.

### The polynomial

Expand the joint kernel $L^2(K_C+i K_R)$ in $T_n(t)$ with $t=(x-y)/2$. Write $t=\cos\theta$, $\theta_0=\arccos(1/D)$ for $D>1$ and

$$
 (D\cos\theta)^3-D\cos\theta=A\cos\theta+B\cos(3\theta),
 \qquad A=3D^3/4-D,\quad B=D^3/4 .
$$

Only even $n$ occur. For odd integers $j$, put
$$
 b_j=\cos(j\theta_0)/|j|+i\sin(j\theta_0)/j.
$$
The joint coefficient is
$$
 a_n=\frac{15L^2}{4}\frac2\pi
 [A(b_{n-1}+b_{n+1})+B(b_{n-3}+b_{n+3})],
$$
with half the displayed value at zero. For the imaginary part integrate the truncated cubic over $0\le\theta\le\theta_0$ and use evenness in $t$. For the real part the cosine series of the logarithm in (2) at signed argument $D\cos\theta$ is $4\sum_{j>0,\ j\ {\rm odd}}\cos(j\theta_0)\cos(j\theta)/j$. This follows by subtracting the two log-sine series, or by expanding $\log(1-r e^{iu})$ and taking $r\uparrow1$ in mean square.

At even $n>3$ replace every denominator $n\pm k$ by $n$. The result vanishes because $A\cos\theta_0+B\cos(3\theta_0)=0$. Bounding the differences gives
$$
 |a_n|\le\frac{15L^2}{4}\frac{4(A+3B)}{\pi(n^2-9)}
$$
at the two durations being checked, where $A,B$ are positive. In particular the combined series is absolutely convergent.

### Controlling the discarded frequencies

For unit $J$ inputs, their cross correlation $`F(z)=\int h_A(x)h_B(x-z)\,dx`$ obeys $|F|\le 1/3$ as above and $|F'|\le1$ by Cauchy–Schwarz in frequency space with one half power on each factor. A polynomial $T_n$ contributes the integral of $H(\theta)\cos(n\theta)$ on $[0,\pi]$, where $`H=2\sin\theta\,F(2\cos\theta)`$. Integrate the cross term by parts in the derivative norm to obtain

```math
 \int |H'|^2=\int(4\sin^2\theta\,F^2+16\sin^4\theta\,|F'|^2)
 \le (2/9+6)\pi .
```

Integrate each cosine once by parts. Bessel on the resulting sines bounds the squared norm of the omitted joint value by $(28\pi^2/9)\sum_{n>N}|a_n|^2/n^2$. For even $N$, monotonicity bounds $\sum_{n>N,\ n\ {\rm even}} n^{-6}$ by $1/(10N^5)$. Thus a uniform squared error is
$$
 E_N^2=\left(\frac{15L^2}{4}\right)^2
 \frac{28}{9}\frac{16(A+3B)^2}{10N^5(1-9/N^2)^2}.
 \tag{4}
$$

### Exact entries and all directions

Take $N=160$. For $`\int e_m(x)x^p\,dx`$, use the factor $`\sqrt{\pi/(2m)}\,2^{-p}`$ times $\binom pj-\binom p{j-1}$ when $j=(p-m+1)/2$ is a nonnegative integer, and zero otherwise. This follows by iterating $2xU_k=U_{k+1}+U_{k-1}$ with $U_{-1}=0$. A binomial expansion in $x,y$ now integrates every kernel term. The factor $\pi/2$ cancels $2/\pi$ in the coefficients. Only $3\le m\le N-1$ contribute, since $m+n\le N+2$ for a nonzero entry with indices $m,n\ge3$.

In [Window.py](Window.py), write $D=a/b$ in lowest terms. The cosine recurrence uses $b/a$. Every sine divided by $\sqrt{a^2-b^2}$ is also rational by the same recurrence. Entrywise rounding towards zero at scale $10^{11}$ uses integer square roots. Each real matrix therefore has operator error below $N/10^{11}$ by its Frobenius norm. Combining both errors with (4) costs **less than 0.00066** at either duration.

For the short duration call the rounded matrices $R_N,C_N$. The program verifies for every real slope $t$ and the vertical direction
$$
 \mathrm{tr}[(R_N+t C_N)^6] < (0.9993)^6(1+t^2)^3 .
$$
For the vertical direction take the leading coefficients. The left polynomial is the sum of the squared entries of the cube. The difference is tested on both signs of $[0,1]$ and with reversed coefficients for the outer rays. Subdivide until all degree-six Bernstein coefficients on each piece are positive. [The transcript](Window.txt) records eight pieces. Every sixth power of an eigenvalue is nonnegative, so every unit direction has norm below 0.9993 before the error. This proves $B(2.377)<0.99996$, including untested pulse shapes.

## 5. A witness just above the exclusion

At $D=2.378$ take the same $h$ on both sides, proportional to the sum of $e_3,e_5,\ldots,e_{19}$ with successive coefficients

$$
 (10000,-1065,144,-45,22,-12,6,-3,1).
$$

Normalize in $J$, set $g(t)=h(t/L)$, integrate twice and choose the physical amplitude to give the original dimensionless variances, before removing any normalization, $v_A=v_B=v=0.001$. The two missing moments close the drive at both ends. In units of $v$ let $a=\alpha/v$, $b=c/v$. After including all errors the code certifies $\sqrt{a^2+b^2}>1.0003$ and $|a|,|b|<1$. To check (1) at finite strength, put $x=2v=1/500$. Then
$$
 \sinh^2 x-\sinh^2(bx)-\sin^2(ax)
 \le x^2(1-a^2-b^2)+2x^4<0 .
$$
Use $\sin^2 y\ge y^2-y^4/3$ for $|y|\le1$ and $\sinh^2x\le x^2+x^4$ here by the series for $\cosh(2x)$ with the tail after the fourth degree bounded by a geometric series. This proves strict entanglement. The margin survives sufficiently small smooth approximations. One may first contract the pulse slightly, then smooth in time and convolve with a sufficiently narrow nonzero radial profile, all within the original duration. Dilation and these approximate identities are continuous in the $J$ norm by the Fourier formula. This existence argument does not specify the largest workable physical source radius.

The conclusion concerns the onset of entanglement in a **specific noiseless control model**. A reliable earlier signal in the same geometry would challenge at least one premise, including possible extra interactions. Failure to see this tiny positive example would require quantitative control of noise and sensitivity to be informative. The interval does not follow from an observer bound alone.

[Duration.lean](Duration.lean) checks selected algebra and numerical margins. The operator reduction above is a written proof. The finite all-directions calculation uses integer and rational arithmetic, without a floating point eigenvalue decision.

[Two local clocks](Drive.md) generates the pulses autonomously and accounts for both supplies in a finite-time effective model. The internal pointers still need a material realization.
