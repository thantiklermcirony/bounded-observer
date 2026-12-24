[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R123/Crossing/Transfer.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# The exact cost of passing information between two moving media

**R123 · One crossing · Operator proof**

[Physical construction](README.md) · [Sharp two-device limit](Pair.md) · [Computation](../../../../papers/records-2026-12-25/Inside-R123/Crossing/modes.py) · [Results](../../../../papers/records-2026-12-25/Inside-R123/Crossing/modes.txt)

A stationary register of width $a$ is crossed by a travelling packet of width $b$. Work on a single longitudinal ray with $`0<x<a`$ and $`0<w<b`$. The amplitudes obey
$$
 \partial_w A=-\bar g B,\qquad \partial_x B=g A .
$$
The inputs are $A(x,0)$ and $B(0,w)$ and the outputs $A(x,b)$ and $B(a,w)$. The coupling $g(x,w)$ can be complex. It is independently programmable as a function of both material labels. This is a stronger control assumption than a single prescribed pump pulse.

The integrated conversion strengths in orthogonal input modes satisfy

```math
 \boxed{\displaystyle \sum_j-\log(1-t_j)
 =-\log\det(I-K^\dagger K)=\int_0^b\int_0^a |g(x,w)|^2\,dx\,dw = G .} \tag{1}
```

Here $K$ maps the stationary input to the travelling output with a blank travelling input, and $t_j$ are its squared singular values. Each counts a probability in a one-excitation state. The right side is dimensionless integrated squared coupling, not a thermodynamic energy. Under increasing relabelings the two amplitudes transform as half densities on their input coordinates, and $g$ as a half density on both, leaving the integral unchanged.

**Both directions.** Every square-integrable coupling gives a Hilbert–Schmidt strict contraction $K$. Every Hilbert–Schmidt $K$ of norm less than one arises from a unique such coupling up to null sets with the stated basis and no diagonal phase terms. Bounded profiles are enough for the explicit physical designs. The inverse on the larger class does not impose a pointwise hardware bound.

## 1. Sweep the packet across a blank input

Let $\mathcal H=L^2(0,a)$ and let the row $c_w$ act by $`c_w f=\int g(x,w) f(x)\,dx`$. For a Hilbert–Schmidt kernel let $\mathcal L$ keep just the part with column variable strictly below the row variable, $`y<x`$. It is a contraction on that kernel space. Write $V_w=\mathcal L(c_w^\dagger c_w)$. Integrate the second field equation from $0$ to $x$ and substitute into the first. The remaining stationary map $R_w$ and emitted row $K_w$ obey
$$
 R_0=I,\qquad R_w'=-V_w R_w,\qquad K_w=c_w R_w .
$$
Since $`\int\|V_w\|_{\rm HS}dw\le G`$, the time-ordered integral series converges. The evolution and its inverse are bounded by $e^G$. In the spatially continuous measure the diagonal has zero area, so $V_w+V_w^\dagger=c_w^\dagger c_w$. It follows in trace norm after subtracting the identity that

```math
 M_w=R_w^\dagger R_w=I-\int_0^w K_v^\dagger K_v\,dv .
```

In particular $M_w\ge e^{-2G}I$, $`\|R_w\|\le1`$ and $`\int\|K_w\|^2dw\le G`$. This also proves the convergence of the emitted amplitude map. With incident $B$ present add the inhomogeneous term $-c_w^\dagger B(0,w)$ to the stationary evolution and $B(0,w)$ to the emitted row's output. Conservation integrated over the rectangle gives an isometry. Solving the reversed characteristic problem gives surjectivity. The full two-input scattering map is unitary.

Differentiate the Fredholm log determinant of $M_w$. The derivative equals

```math
 -K_w M_w^{-1} K_w^\dagger=-c_w c_w^\dagger=-\|c_w\|^2 .
```

This follows also by differentiating the trace series for $\log(I-S)$ where $S=I-M_w$ is positive trace class with norm uniformly below one. The derivative series is dominated by $`\|K_w\|^2/(1-\|S\|)`$, integrable in $w$. Integrating gives (1).

## 2. Reconstruct the coupling

Given the desired map $K$, take its square-integrable family of rows $K_w$. Start $R_0=I$ and solve
$$
 c_w=K_w R_w^{-1},\qquad R_w'=-\mathcal L(c_w^\dagger c_w)R_w .
$$
On sets with $`\|R\|`$ and $`\|R^{-1}\|`$ bounded the right side is locally Lipschitz in operator norm with coefficient bounded by a constant times $`\|K_w\|^2`$. Indeed the inverse difference is $R^{-1}(S-R)S^{-1}$ and the row outer product difference is bounded in Hilbert–Schmidt norm by the norm difference times the sum of the row norms. Picard iteration on subintervals of small integrated coefficient gives the unique local solution. It lives in identity plus Hilbert–Schmidt operators, so there is no operator measurability issue.

While it exists the identity for $M_w$ holds with these prescribed rows. Hence $`\|R_w\|\le1`$ and $`\|R_w^{-1}\|\le(1-\|K\|^2)^{-1/2}`$. The integrated derivative is bounded. At any finite endpoint the operator has a norm limit and the uniform inverse bound makes that limit invertible by the Neumann series. Thus continuation covers the interval. The recovered rows belong to $L^2$ and generate exactly $K$. This proves the inverse and uniqueness.

In particular one can prescribe any finite list of probabilities strictly below one in arbitrary orthonormal modes with that integrated cost. Other profiles can put the same cost into modes to which the observer is blind. A bound on one observed probability alone does not determine the total cost. For $m$ orthogonal modes each to transmit with probability at least $p$ on their whole span one needs $G\ge -m\log(1-p)$ by the singular-value min-max principle. The inverse attains it.

## 3. An explicit one-mode converter

Let $f,h$ be normalized input and output modes, $F(x)=\int_0^x|f|^2$, $Q(w)=\int_0^w|h|^2$. For $`0<t<1`$ set

```math
 D=1-t(1-F)Q,\qquad
 g=\sqrt t\,\bar f(x)h(w)/D .
```

For arbitrary stationary input $z$ put $`Z(x)=\int_0^x\bar f(y)z(y)\,dy`$. Then

```math
 A=z-t Q f Z/D,\qquad B=\sqrt t\,h Z/D
```

obey both equations and the input conditions by differentiation. At $x=a$ we get the single row mode map $`Kz=\sqrt t\,h\langle f,z\rangle`$. Thus this converter spends exactly $-\log(1-t)$ and realizes the largest possible single-mode probability $1-e^{-G}$ at that integrated cost. No other input mode transfers at all.

A receiving converter takes the travelling mode $h$ into a chosen stationary mode $f_B$. Interchange the axes and change the sign/conjugation of the coupling. With $F_B=\int_0^x|f_B|^2$ the result is

```math
 g_B=-\sqrt t\,\overline{f_B(x)}h(w)/[1-t(1-Q)F_B].
```

In particular, for input $h$ from the left the deposited field at $(x,w)$ equals $\sqrt t f_B(x)Q(w)/[1-t(1-Q(w))F_B(x)]$. This exact finite-time formula is used in the [clock experiment](Readout.md).

## 4. A different optimum under a hard peak bound

Allow all mode structures and impose $|g|\le g_0$. Let $J f(x)=\int_0^x f(y)dy$ on the unit interval, $\gamma=g_0\sqrt{ab}$. The largest possible transfer probability for the best input of **one** crossing is exactly

```math
 t_{\max}=1-\|\exp(\gamma^2 J)\|^{-2} .
```

Indeed $`\|K\|^2=1-\|R_b^{-1}\|^{-2}`$. In the ordered expansion of the inverse, each kernel $V_w(x,y)$ is bounded in absolute value by $`g_0^2 \mathbf1_{y<x}`$. Termwise domination on $|f|$ therefore bounds the inverse norm by that for the real constant $g_0$. Rescaling the spatial interval gives the exponential displayed above. The constant coupling attains the comparison. Input and output phase masks can produce further ties.

The peak bound and the integrated bound answer different design questions. The best peak-limited converter need not reject unwanted modes. The [two-device calculation](Pair.md) requires exactly one selected mode on each rail and gives its own sharp peak law.

## 5. How to test a determinant with finite inputs

The full determinant is an infinite-mode statement. In a number-conserving fermionic version prepare $m$ orthonormal stationary modes occupied, with a blank travelling sector. The probability of no travelling occupation equals the Gram determinant of the residual vectors $R_b f_j$. This follows by taking the squared norm of their exterior product. For the first $m$ singular modes the probability is $\prod_{j\le m}(1-t_j)$. A growing complete input basis gives the limit $e^{-G}$ by trace-norm convergence of the finite compressions of $K^\dagger K$. This limit does not require physically filling infinitely many modes in one experiment. For one selected mode in section 3 the single-excitation test already suffices.

## Context and limits

Scattering inversion for related hyperbolic systems has a substantial history. See [inverse scattering on the plane](https://www.sciencedirect.com/science/article/pii/S0022247X09009226). The use of singular modes and alternate input/output controls also occurs in optical storage, including [Nunn et al.](https://arxiv.org/abs/0807.1250), [Gorshkov et al.](https://arxiv.org/abs/quant-ph/0604037) and [Reim et al.](https://arxiv.org/abs/1203.2328). The calculations here derive the formulas for the displayed two-label equations. We have no priority determination. An atomic medium with detuning, dispersion, finite pumping degrees of freedom or spontaneous loss must first be shown to implement these equations before the bounds can be applied to it.
