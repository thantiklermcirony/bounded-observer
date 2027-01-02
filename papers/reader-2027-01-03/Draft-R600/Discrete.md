# Keeping a phase record in three dimensions

**R600 · Sharp inverse-volume loss for a local integer alphabet with long-range dephasing**

[One-dimensional obstruction](../Draft-R599/Infrared.md) · [Reference criterion](../Draft-R598/Rate.md) · [Polar transport](../Draft-R598/Many.md) · [Arithmetic and numerical checks](discrete.py) · [Output](discrete.txt) · [Supporting Lean statements](Discrete.lean)

A phase record can survive the full set of long waves on a growing three-dimensional lattice. Each cell here has fixed local levels. No individual writes a fraction of a level spread uniformly across an expanding sheet. The decoder uses two ways of changing the total by one. Their responses to a common phase agree exactly. Their leading harmful nonlinear responses have opposite signs. Combining them coherently makes the error fall inversely with the volume even though the largest noise eigenvalue grows like the square of the side length.

## 1. Claim and scope

Use the periodic cubic grid of even side $L$, with $N=L^3$ sites. Each site takes an integer level $w_x$ from the signed [R595 alphabet](../Draft-R595/spectrum.py). The spacing of that alphabet in physical units is absorbed in the phase and covariance below. As in [Rate](../Draft-R598/Rate.md), a logical level $n$ is supported on words with total $\sum_xw_x=n$. This preserves the ideal phase $e^{-iun}$ for every uniform field $u$. Take a fixed finite set of logical levels, for instance the 31 offsets of R595, and populations $p_n$ in a test entangled with an inaccessible reference. We ask for the minimum loss of squared overlap with the ideal output. The receiver may perform arbitrary coherent processing after the write, without access to the reference or noise.

The spatial channel on words $w,w'$ has multiplier

```math
 \exp\!\left[-\tfrac12(w-w')^TK(w-w')\right].
```

Equivalently the amplitudes receive a phase $e^{ig\cdot w}$ from a centered real Gaussian $g$ of covariance $K$. Take $K$ positive semidefinite and translation invariant with eigenvalues $h(k)$ in the unitary Fourier basis. Use angular wave vectors $k=2\pi j/L$ represented in $[-\pi,\pi)^3$. Our hypotheses are
$$
 0\le h(0)\le C,\qquad 0\le h(k)\le C(1+|k|^{-2})\quad(k\ne0).
$$
The constant $C$ is fixed. The decoder need not know $K$, and the estimate holds uniformly over this class. The spatially uniform mode can be exactly absent. A deterministic diagonal phase can also be removed if known and independent of the unknown signal.

**Theorem.** A single exact encoder and recovery achieve
$$
 1-F_e\ \le\ C'\sum_n p_n n^2/N
$$
for all sufficiently large even $L$. If also $h(k)\ge \nu>0$ for every nonzero $k$, every exact encoder and recovery, even with unaffected ancillary registers, obey

```math
 1-F_e\ \ge\
 \frac{2\pi^2 e^{-\pi^2/\nu}\,\mathrm{Var}_p n}
 {8N+8\pi^2 e^{-\pi^2/\nu}n_{\max}^2},
 \qquad N\ge6n_{\max},\qquad n_{\max}=\max |n|.
```

In particular the optimal loss is $\Theta(1/N)$ at any fixed nonzero input variance. The upper constant can be very large. This is an asymptotic result. A concrete example satisfying both conditions is $h(0)=0$ and $h(k)=a/(4\sum_j\sin^2(k_j/2))$ otherwise, with $a>0$. One can take $\nu=a/12$.

This proves a distinction between two channel models. In one dimension the inverse-square law can expose the exact total asymptotically by [the prefix argument](../Draft-R599/Infrared.md). In this three-dimensional problem a code corrects the noise with vanishing loss. Geometry, the Gaussian multiplier and the covariance envelope are inputs. The theorem does not derive them from the gravitational equations or show that nature selects three dimensions.

## 2. Every encoding pays some cost

Let $P$ project away from constants. Under the lower bound $K-\nu P\ge0$. The part $\nu P$ admits an equivalent environment of independent Gaussian pointers centered at $w_x-n/N$ with position variance $1/(4\nu)$. The overlap of the square roots of two such densities is the required dephasing multiplier. The remaining positive matrix gives an independent factor. This representation uses no added noise.

For outcomes $y_x$, form $T=N^{-1}\sum_x\sin(2\pi y_x)$. For **any** word of total $n$, integrality gives the same law of $T$, with

```math
 \mu_n=-e^{-\pi^2/(2\nu)}\sin(2\pi n/N),\qquad
 \mathrm{Var}_n T\le1/N .
```

This remains true for superpositions at that total since tracing the physical word basis gives a mixture. Receiver processing leaves the environment marginal unchanged.

For two totals let $B$ be the affinity, the integral of the product of square roots of the two outcome densities, and write $\Delta=\mu_n-\mu_m$. Subtract the midpoint of the means from $T$ in the integral for $\Delta$, factor the density difference into a sum and a difference of square roots, and apply Cauchy–Schwarz. The squared norm of the difference is $2(1-B)$. The sum squared is bounded by twice the sum of densities. Thus
$$
 \Delta^2\le4(1-B)(2/N+\Delta^2/2),\qquad
 1-B\ge\frac{\Delta^2}{8/N+2\Delta^2}.
$$
We may use the full pointer outcomes for the affinity. The statistic gives the displayed bound either way. For $N\ge6n_{\max}$ the cosine on the relevant interval is at least $1/2$, so $|\Delta|\ge\pi e^{-\pi^2/(2\nu)}|n-m|/N$.

After dilating any recovery, project each logical output onto its correct basis state, leaving a residual vector $v_n$ with the ideal phase removed. Its pointwise norm at the pointer outcome is bounded by the corresponding square root of the density because logical projection is a contraction. Thus $|\langle v_n,v_m\rangle|\le B$. The score is $`\|\sum_n p_n v_n\|^2`$. Insert the preceding bound using monotonicity in $\Delta^2$, then replace $(n-m)^2$ only in the denominator by $4n_{\max}^2$. Averaging the numerator over two independent totals gives twice their variance. This proves the lower bound.

## 3. Two changes of one unit

Split the sites by the parity of their first coordinate into two sets of size $M=N/2$. On even sites the two levels are $8213,8215$ and on odd sites $1220,1229$. On alternating rows in the second coordinate negate and reverse each pair. These are all allowed levels. The centers sum to zero on each set. A bit on the two sets changes the local level by $2$ or $9$, respectively. Under the Gaussian representation the fixed carrier contributes a common phase only.

For group $a=2,9$ denote by $|D_{a,k}\rangle$ the normalized uniform superposition of bit strings with $k$ ones. Put $m=M/2$, $J=\lfloor\sqrt M\rfloor$ and set
$$
 k_2=m-4n+9b,\qquad k_9=m+n-2b,\qquad
 c_b=\frac{\max(0,J-|b|)}{\sqrt{(2J^3+J)/3}} .
$$
Encode $n$ by the sum over integer $b$ of $c_b|D_{2,k_2}\rangle|D_{9,k_9}\rangle$. The count pairs are distinct, the coefficients have squared sum one and $2(k_2-m)+9(k_9-m)=n$. For sufficiently large $M$ all populations in use and all intermediate steps below are in $[M/4,3M/4]$.

| Route from total $n$ to $n+1$ | Count changes $(k_2,k_9)$ | New index | Linear response | Cubic response |
|---|---|---|---:|---:|
| A | $(-4,1)$ | $b$ | 1 | 697 |
| B | $(5,-1)$ | $b+1$ | 1 | −689 |

Here the linear and cubic columns contract the change with $(2,9)$ and $(2^3,9^3)$. The index shift on B costs little because
$$
 \sum_b(c_{b+1}-c_b)^2=6/(2J^2+1)=O(1/M).
$$

## 4. From count changes to unitaries

Fix the field $g$ for analysis only. Write $\psi_n(g)$ for the encoded vector after the word phases, dropping the common carrier and intended uniform signal. Define
$$
 z_a=M^{-1}\sum_{x\ \mathrm{in\ group}\ a} e^{-ia g_x},\qquad
 \xi_a=z_a/|z_a|,\qquad r_a=\mathbb E z_a=e^{-a^2K_{00}/2}.
$$
At zero choose $\xi_a=1$. The **receiver does not use these numbers**.

For one group use $(2/M)\sum_x\sigma_x^+$ between weights $k$ and $k+1$. Pad all population spaces to the same dimension with zeros and take a unitary extension of the polar factor. Denote the resulting transport by $U_{a,k}$. The argument from [Many, section 4](../Draft-R598/Many.md) applies pointwise in $g$. In detail, at the output word the unpolarized amplitude ratio divided by $2\sqrt{(M-k)(k+1)}/M$ is the average of $e^{-ia g_x}$ over its $k+1$ ones. For the adjoint use the conjugate average over the $M-k$ zeros. The conditional means are $z_a,\bar z_a$. The mean squared residuals after this division are
$$
 \frac{M-K'}{K'(M-1)}(1-|z_a|^2),\qquad K'=k+1\ \text{or}\ M-k .
$$
This follows by expanding the square for a subset sampled without replacement. In each singular direction of singular value $s$, twice the sum of the two squared residuals, after absorbing the target phase, is
$$
 (s+|z_a|)^2|x-y|^2+(s-|z_a|)^2|x+y|^2.
$$
Consequently on $|z_a|\ge r_a/2$ the polar factor transports the phased population state to $\xi_a$ times its neighbor with norm error $O(1/\sqrt M)$ provided $r_a$ stays bounded below. The adjoint has the conjugate phase. Section 5 verifies this lower bound and the probability of the good event.

Form the route unitaries $U_A,U_B$ by the specified fixed numbers of polar steps in each group. Use a direct sum over $b$, padded to a common finite range larger than the support by at least two. A acts on equal indices, B uses a cyclic shift with no wrap on the support. Complete unused blocks arbitrarily. The shift estimate of section 3 and the triangle inequality give on the good event
$$
 U_A\psi_n=\xi_2^{-4}\xi_9\psi_{n+1}+O(M^{-1/2}),\qquad
 U_B\psi_n=\xi_2^5\xi_9^{-1}\psi_{n+1}+O(M^{-1/2})
$$
in norm. Errors from different $b$ are orthogonal before the envelope comparison. Inverting these unitary relations gives the adjoint estimates.

The final step from $n$ to $n+1$ is a unitary polar extension of
$$
 R=\alpha U_A+\beta U_B,\quad \alpha=689/1386,\quad \beta=697/1386 .
$$
The corresponding scalar is $\mu=\alpha \xi_2^{-4}\xi_9+\beta\xi_2^5\xi_9^{-1}$. Section 5 proves $\mathbb E|\mu-1|^2=O(1/N)$. Hence both $R\psi_n-\psi_{n+1}$ and $R^\dagger\psi_{n+1}-\psi_n$ have norm $O(N^{-1/2})$ in the joint space including the Gaussian variable. The bad event costs at most four times its probability in squared norm. Apply the same singular-direction inequality now with scalar one. Taking the polar factor of $R$ therefore implements the adjacent transport with the desired norm error, without using $g$ or its distribution.

Coherently retain $n$ as the output and transport the remaining state to the central sector using these maps or their adjoints, including intermediate sectors absent from the original logical alphabet. For each $n$ the residual differs from the same central state by at most $C_1|n|/\sqrt N$. By orthogonality of output labels the squared distance to the ideal record times that common state is at most $C_1^2\sum p_n n^2/N$. Discard the residual only at the end. This proves the score bound once section 5 is established.

## 5. Why the third power matters

Write $K_x=K_{0x}$ and $M_p=N^{-1}\sum_k h(k)^p$. The frequency shell of integer sup radius $j\ge1$ has at most $24j^2+2$ points and each symbol there is bounded by a constant times $L^2/j^2$. Thus

```math
 K_0=M_1=O(1),\qquad M_{4/3}=O(1),\qquad M_2=O(L),\qquad \|K\|=O(L^2).
```

In particular each $r_a$ has a positive uniform lower bound. Parseval gives $\sum_x K_x^2=M_2$. Also
$$
 \sum_x K_x^4\le M_{4/3}^3,\qquad
 \sum_x |K_x|^3\le (M_2 M_{4/3}^3)^{1/2}=O(\sqrt L).
$$
For the fourth power take three independent uniform wave vectors and a fourth equal to minus their sum modulo the frequency grid. The sum of fourth powers is the expected product of the four symbols by Fourier orthogonality. Write the product as the geometric mean of the four triple products raised individually to power $4/3$. Each triple is independent. Hölder gives the bound. The second claim follows by Cauchy–Schwarz.

For $Y_a=\Im z_a/r_a$ Gaussian integration gives the normalized sine covariance at sites $x,y$ with charges $a,b$,
$$
 \frac{\mathbb E[\sin(a g_x)\sin(b g_y)]}{r_a r_b}
 =\sinh(ab K_{x-y}).
$$
The linear term in this formula contributes $O(1/N)$ to $\mathbb E Y_a^2$, since averaging on one parity selects only $0$ and $\pi e_1$, both bounded. All terms from degree three on are bounded in absolute value by a constant times $|K_{x-y}|^3$ since $|K_x|\le K_0$. Thus $\mathbb E Y_a^2=O(\sqrt L/N)$.

Now put $T=(729Y_2-8Y_9)/1386$. For the linear term in $\mathbb E T^2$ the same argument works. For the cubic term, the coefficient vector is proportional to $(-1)^{x_1}$ because $729\cdot 2^3=8\cdot 9^3$. Thus only the $\pi e_1$ Fourier coefficient of the entrywise cube remains. This coefficient is
$$
 N^{-2}\sum_{p,q} h(p)h(q)h(\pi e_1-p-q).
$$
At least one of these three arguments has absolute first coordinate at least $\pi/3$ on the frequency circle. Its symbol is bounded, and the mean product of the remaining two is $M_1^2$ for each of the three choices before restriction. Hence the coefficient is bounded. Including the spatial averaging normalization, this costs $O(1/N)$. The Taylor remainder after the cubic term is bounded by a constant times $|K_{x-y}|^5$, which is summable uniformly by the fourth-power estimate and the bounded diagonal. This proves
$$
 \mathbb E T^2=O(1/N).
$$

It remains to control the normalization of empirical phases. Represent $g=K^{1/2}X$ with $X$ a standard Gaussian vector. The real and imaginary parts of $z_a$ have gradient norms in $X$ bounded by $`a\sqrt{\|K\|/M}=O(L^{-1/2})`$. For either part $F$, Jensen applied with an independent copy $X'$ gives
$$
 \mathbb E|F-\mathbb E F|^{12}\le
 \mathbb E|F(X)-F(X')|^{12}=O(L^{-6}).
$$
Indeed integrate the derivative along $X\cos t+X'\sin t$, $0\le t\le\pi/2$. At each $t$ the velocity is a standard Gaussian independent of the point. Jensen on the interval bounds the right hand side by $(\pi/2)^{12}$ times the twelfth moment of a standard real Gaussian times the twelfth power of the gradient bound. Therefore the event that either $|z_a-r_a|>L^{-1/4}$ has probability $O(L^{-3})=O(1/N)$.

On its complement and for sufficiently large $L$, $|z_a|\ge r_a/2$ and
$$
 \xi_a=1+iY_a+O(L^{-1/4}|Y_a|).
$$
For the imaginary part use the inverse modulus difference. The real part differs from one by $O(Y_a^2)$ because the real part of $z_a$ stays positive. The same expansion holds for any of the fixed integer powers used above with the linear term multiplied by that power. As $-4\alpha+5\beta=729/1386$ and $\alpha-\beta=-8/1386$,

```math
 \mu=1+iT+O\!\left(L^{-1/4}(|Y_2|+|Y_9|)\right).
```

The expected squared remainder on this event is $O(L^{-1/2}\sqrt L/N)=O(1/N)$. On the exceptional event $|\mu-1|\le2$. This proves the remaining estimate.

## 6. Numerical and formal checks

The [replay](discrete.txt) uses $a=0.1$ in the inverse-Laplacian example. The table shows the variance of the indicated linear combination of normalized empirical sines multiplied by $N$. The single route uses $-4Y_2+Y_9$, the combined route uses $T$.

| Side length | Cubic term, A | Cubic term, combined | All terms, A | All terms, combined |
|---:|---:|---:|---:|---:|
| 8 | 2.16033 | .000137 | 9.74654 | .030614 |
| 32 | 3.28486 | .000182 | 11.09016 | .030666 |
| 128 | 4.11162 | .000194 | 11.98796 | .030680 |

These are covariance calculations of the phase statistics. They do not simulate the full register or measure its actual loss. [discrete.py](discrete.py) also checks all 31 logical totals on a side-80 cube, 120 small dense single-step polar comparisons and 64 synthetic route combinations. [Discrete.lean](Discrete.lean) checks ten supporting arithmetic and inequality statements with an [axiom trace](Discrete-log.txt). The spatial estimates, code construction and asymptotic theorems are paper proofs.

Holding area fixed while length grows, keeping only a sheet average, introducing unknown nonlinear phases, constraining preparation time, or requiring the decoder to be a material apparatus changes the problem. A physical application must obtain the multiplier, its normalization and the permissible controls from the same underlying dynamics.
