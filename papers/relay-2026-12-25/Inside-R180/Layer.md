# Can one clock count the dimensions it touches?

**Daniel John Murray · Bounded Observer · R180 · Inverse geometry working paper**

[Guide](README.md) · [Local dynamics](Local.md) · [What the clock measures](Contact.md) · [Coefficient checks](Series.md) · [Circumference checks](Length.md)

Imagine being confined to one point on an instrument. You have a clock there. You cannot watch a wave travel along a wire, across a sheet or through a volume. You can change the clock's momentum and compare two histories. Can you learn how far the apparatus extends?

**Within a specified family, yes.** One calibration at a known bare inertia and an ideal clock response as a function of duration determine the number of connected layers, every oscillator mass parameter, each spring strength, each directional wave speed, and each periodic length. The proof includes arbitrarily many spatial harmonics. No finite list of selected wavelengths is supplied to the reconstruction.

There is a sharp boundary. An interval with two free ends and a ring without ends can give exactly the same clock data outside this family, even if the clock and every piece of material are locally connected. The final section constructs the pair. This is a theorem about what is identifiable given the architecture. It does not derive three dimensions or flat space from observation.

## 1. The family being identified

There is a point oscillator $U_0$ and an unknown finite number $D$ of additional layers. Layer $d$ lives on the product of the first $d$ circles of circumferences $L_1,\ldots,L_d$. Layer $d-1$ is the slice $x_d=0$. Each new coordinate adds one independent spatial direction. The kinetic mass per coordinate volume is one on every layer, including the point. The positive mass parameters $m_d$ below are restoring frequencies. The stiffness form is

$$
 \mathfrak k[U]=
 \sum_{d=0}^D\int_{X_d}
 \left(m_d^2|U_d|^2+\sum_{j=1}^d c_j^2|\partial_j U_d|^2\right)
 +\sum_{d=1}^D\kappa_d\int_{X_{d-1}}
              |U_d(\cdot,0)-U_{d-1}|^2.                          \tag{1}
$$

All lengths, speeds $c_j$, stiffnesses $\kappa_j$ and masses are finite and strictly positive. Each direction retains its speed on higher layers. Integrals use ordinary length measures, not probability measures on the circles. These normalizations matter for separate recovery of the speeds and lengths. The special case $D=3$ and unit lengths and speeds is [Local §3](Local.md). Each restriction is codimension one, so the trace estimate there applies with changed constants. The rest operator $K$ has compact resolvent and a positive gap.

A clock of known inertia $M$ couples at the point by $b\dot T^2\dot U_0^2/2$ with unknown $b>0$. Work in the static rest vacuum and the regular weak-momentum regime. [Contact](Contact.md) shows how the inverse vacuum mass and the weak return curve recover $b$ and the scalar function

$$
 g_0(s)=\langle e,(K+s^2)^{-1}e\rangle,\qquad s>0,
$$

where $e$ is the unit point vector. Briefly, the static reading fixes the weighted variance $b\mu/2$ at the contact. The required mean frequency is finite by $\mu^2\le\sum_i k_i^2|c_i^{\rm point}|^2=\mathfrak k[e]=m_0^2+\kappa_1$, where $c_i^{\rm point}$ are the point components in a rest eigenbasis and $\kappa_1=0$ at depth zero. The dynamic spectrum consists of nonnegative sums over even numbers of frequencies at that contact. Taking a Laplace transform turns these sums into powers of a single nonnegative number. The resulting strictly increasing function can be inverted. This recovers the frequency measure seen at the point. It requires no access to a hidden coordinate.

## 2. Forward recursion in one variable

Let $f_0(s)=1/g_0(s)$. Eliminate the higher layers by minimizing their positive quadratic forms at fixed lower displacement. With $r_n=(s^2+(2\pi c_j n/L_j)^2)^{1/2}$, define

```math
 \begin{aligned}
 f_D(s)&=s^2+m_D^2,\\
 S_j(s)&=\frac1{L_j}\sum_{n\in\mathbb Z}\frac1{f_j(r_n)},\\
 f_{j-1}(s)&=s^2+m_{j-1}^2+
              \frac{\kappa_j}{1+\kappa_j S_j(s)},\qquad j=D,\ldots,1 .
 \end{aligned}                                                     \tag{2}
```

To verify (2), Fourier transform the shared coordinates. The contribution of each tangential frequency is to add its squared frequency to $s^2$, **the same addition on every higher layer**. At fixed lower Fourier coefficient $x$ the point trace in the new coordinate is $\sum_n y_n/\sqrt{L_j}$ for orthonormal Fourier coefficients $y_n$. The minimum of $\sum_n f_j(r_n)|y_n|^2$ at trace $z$ is $|z|^2/S_j(s)$ by Cauchy–Schwarz, attained with coefficients proportional to $1/f_j(r_n)$. Minimize this plus $\kappa_j|x-z|^2$. The answer is the last term of (2) times $|x|^2$.

The same argument with layer $j$ as the starting point shows that $1/f_j(s)$ is the point resolvent of the remaining system with the first $j$ coordinates suppressed. Consequently, for a probability measure $\sigma_j$ on positive squared frequencies,

$$
 1/f_j(s)=\int\frac{d\sigma_j(\lambda)}{s^2+\lambda}.                \tag{3}
$$

The measure has total mass one because the remaining point has unit mass. This representation will isolate the circumference terms without assuming high moments of $\sigma_j$.

## 3. Which part of the signal counts directions?

Suppose $1/f_j(s)$ has an asymptotic series in $1/s$ starting with $s^{-2}$. Write $d_\ell$ for its coefficient at $s^{-\ell}$. Then

$$
 S_j(s)\sim \frac1{c_j}\sum_{\ell\ge2} C_\ell d_\ell s^{1-\ell},
 \qquad C_\ell=\frac1{2\pi}\int_{\mathbb R}(1+x^2)^{-\ell/2}dx>0.    \tag{4}
$$

Indeed, approximate the summand through degree $r^{-\ell}$ with remainder $O(r^{-\ell-1})$ uniformly for $r\ge s$. The summed remainder is $O(s^{-\ell})$ by integral comparison. For each explicit power use the infinite trapezoid sum with step $2\pi c_j/(L_j s)$. The integral error decays faster than each inverse power because repeated integration by parts makes the Fourier transform of $(1+x^2)^{-\ell/2}$ decay faster than every power since all derivatives are integrable. Equivalently, periodize this function and sum its absolutely convergent Fourier series at zero. The normalization $1/L_j$ cancels the step's length factor. This proves (4) order by order. The last layer starts the induction. Reciprocation and (2) then give an expansion to every finite order on every layer.

In particular $C_2=1/2$ and $d_3=0$ because $f_j(s)=s^2+O(1)$. If another layer is present,

$$
 f_{j-1}(s)=s^2+C-A/s+B/s^2+O(s^{-3}),
 \quad C=m_{j-1}^2+\kappa_j,\quad
 A=\frac{\kappa_j^2}{2c_j},\quad B=\frac{\kappa_j^3}{4c_j^2}.
$$

Thus the first three coefficients give

$$
 \boxed{\kappa_j=A^2/B,\qquad c_j=A^3/(2B^2),\qquad
               m_{j-1}^2=C-\kappa_j.}                               \tag{5}
$$

If $A=0$, positivity of the springs rules out another layer. The current layer is terminal and its mass squared is $C$. All later coefficients must then vanish. A nonpositive inferred squared mass or nonpositive $B$ with $A>0$ rejects the class.

If $A>0$, expand $S_j=(f_{j-1}-s^2-m_{j-1}^2)^{-1}-1/\kappa_j$. Equation (4) gives every coefficient of $1/f_j$ by division by a known positive constant. Invert to obtain $f_j$ and repeat. This procedure **does not need any circumference in advance**.

More precisely, coefficients through $s^{-n}$ in $f_{j-1}$ give those through $s^{-n-1}$ in $1/f_j$, hence through $s^{-n+3}$ in $f_j$. Three orders are spent at each interface. Through $s^{-(3D+1)}$ in $f_0$ one can certify the terminal layer at depth $D$. To see how one order less can fail, reduce $m_D^2$ by $\delta\in(0,m_D^2)$ and attach one more layer with spring $\delta$. This preserves the terminal constant term. Its first change is at order $s^{-1}$ on layer $D$ and hence $s^{-(3D+1)}$ at the point. Each transmission coefficient is nonzero by (4) and the positive spring. These are **asymptotic coefficients** of the point impedance. They are not the same number of raw observations. In detail, if a deeper coefficient at degree $n\ge0$ changes by $h$ with all preceding coefficients fixed, reciprocation changes the coefficient at $n+4$ by $-h$. The transverse sum transmits that change at $n+3$ with factor $C_{n+4}/c_j$. The spring contributes $-\kappa_j^2$, for net multiplier $\kappa_j^2 C_{n+4}/c_j>0$. This supplies the triangular hypothesis of [the Lean proof](LayerLaw.lean) of arbitrary-depth identification. See [Series](Series.md).

## 4. The information missed by every power

Any change of circumference alone preserves **every** coefficient in (4). To see what survives, combine (3) with the [partial fractions of the hyperbolic cotangent](https://dlmf.nist.gov/4.36). For $T_j=L_j/c_j$, $q=\sqrt{s^2+\lambda}$, positivity permits interchange of sum and integral to give

```math
 S_j(s)=\int\frac{\coth(T_j q/2)}{2 c_j q}\,d\sigma_j(\lambda).
                                                                    \tag{6}
```

If $`T_j<T'_j`$ are the only difference between two chains, subtract their terms. Since $\coth(x/2)=1+2/(e^x-1)$,

```math
 S_j(s)-S'_j(s)\sim \frac{e^{-T_j s}}{c_j s}.
```

For fixed $\lambda$, $q-s\to0$ and $s/q\to1$. After scaling by $s e^{T_j s}$ the integrand is bounded by an integrable constant for $s\ge1$. Dominated convergence uses only the unit mass in (3). Therefore

```math
 f_{j-1}(s)-f'_{j-1}(s)\sim -(\kappa_j^2/c_j)s^{-1}e^{-T_j s}.       \tag{7}
```

Primes here mark a second model.

**Propagation toward the point.** If $`f_i-f'_i\sim C s^{-p}e^{-Ts}`$, and the parameters of interface $i$ agree, exact subtraction in (2) yields

```math
 f_{i-1}-f'_{i-1}=
 \frac{\kappa_i^2}{(1+\kappa_iS_i)(1+\kappa_iS'_i)}
 \,\frac1{L_i}\sum_n
 \frac{f_i(r_n)-f'_i(r_n)}{f_i(r_n) f'_i(r_n)} .
```

The summand is uniformly asymptotic to $C r_n^{-p-4} e^{-Tr_n}$ for $r_n\ge s$. Put $x=2\pi c_i n/(L_i\sqrt s)$. Then $r_n-s=x^2/(1+\sqrt{1+x^2/s})\to x^2/2$. For $s\ge1$ the difference is at least $x^2/(2+|x|)$. The corresponding decreasing integrable bound controls both tails of the Riemann sums. The Gaussian integral supplies

```math
 f_{i-1}-f'_{i-1}\sim
 \frac{C\kappa_i^2}{c_i\sqrt{2\pi T}}\,s^{-p-7/2}e^{-Ts}.            \tag{8}
```

The half power comes from the $\sqrt{s}$ transverse modes contributing at this scale. Combining (7) and (8), changing the length at direction $j$ first appears at the point on the scale

```math
 \boxed{e^{-Ts}s^{-1-7(j-1)/2}},\qquad T=\min(L_j,L'_j)/c_j .         \tag{9}
```

Its coefficient is nonzero and its sign indicates which length is shorter. [Length](Length.md) tests the estimates without subtracting nearly equal leading terms.

## 5. All the lengths, including tied travel times

Compare two chains whose algebraic parameters already agree and telescope their difference by changing one length at a time. In each summand all the other lengths match. Equations (7)–(9) therefore apply to that summand, and the leading coefficient is independent of the other lengths. The smallest changed transit time dominates. For a tie the smallest direction index wins by the distinct powers of $s$. This unique term cannot cancel. Thus two different length assignments cannot produce the same $f_0$.

There is also an ideal recovery procedure. Compute a reference with all unknown circumferences taken to infinity, replacing each unknown transverse sum by its integral. At any fixed $s>0$ these reference functions are well defined by (2) and $f_j(r)\ge r^2$. Equation (6) then has its cotangent factor replaced by one for an unbounded direction. Equation (3) still holds by the positive closed form on products of circles and lines, with a possibly continuous spectral measure. For an unbounded outer direction the Riemann sum in (8) is already the corresponding integral. Hence (9) applies when comparing with this reference.

Write $H$ for the difference of the actual and reference impedances at the point. While unknown directions remain, extract

$$
 T=-\lim_{s\to\infty}s^{-1}\log|H(s)|,\qquad
 p=-\lim_{s\to\infty}\frac{\log|H(s)|+Ts}{\log s}.
$$

Use fixed units for the logarithms. Then $j=1+2(p-1)/7$ identifies the direction and $L_j=c_jT$. Insert that length in the reference and repeat. This accounts for all $D$ lengths. With no unknown directions $H$ is exactly zero.

This result is ill-conditioned. A length hidden behind two interfaces can affect $f_0$ at order $e^{-Ts}s^{-8}$. Fitting a polynomial to an arbitrarily long sequence of response coefficients would still miss it. The algebra determines the connected dimension count in this family. Information about periodic closure lives in the remainder. The two signatures are analytically distinct.

## 6. A connected counterexample outside the family

Use one circular wire of circumference $L$, with the point spring at coordinate zero. Compare it with an interval $[-L/2,L/2]$ with the same spring at the midpoint and Neumann conditions at the two far ends. Both are connected, with identical density, speed and mass. Reflection splits each wire into even and odd systems. Odd modes vanish at the contact. In the even sector of the ring the periodic join is equivalent to a Neumann condition at $L/2$ on the folded half. Exactly the same condition holds for the even sector of the interval. The two even forms, including the point degree of freedom, are isometric under restriction with both halves counted.

The odd spectra differ. For instance a sine vanishing at the origin has nonzero wave numbers $2n\pi/L$ on the ring and $(2n+1)\pi/L$ on the interval. Yet the entire coupled even system is identical. Free odd factors drop out of every visible experiment starting in the rest vacuum with only the specified point coupling. Finite propagation and local connectedness alone cannot make this clock a detector of the global topology. An off-center contact could see information which this one misses.

More generally the measurement identifies the spectral measure of a cyclic subspace generated by the contact. It leaves orthogonal invariant subspaces unrestricted. The reconstruction of dimensions and lengths is conditional on a particular relation between those data and the architecture (1). A branched material, an unknown mass density, a zero spring, a different wave operator or a different clock coupling changes the inverse problem.

For context, the [boundary control approach to inverse geometry](https://arxiv.org/abs/1306.3040) concerns measurements on a boundary. The restricted reconstruction here starts with a scalar contact measure and exploits the separable recursion of nested periodic layers. It does not recover a general manifold from a point or establish that the universe has this architecture.
