[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R139/Gain/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# How much of a small wave can come back?

[Lean algebra](../../../../papers/signal-2026-12-25/Inside-R139/Gain/Gain.lean) · [Dependency report](../../../../papers/signal-2026-12-25/Inside-R139/Gain/Gain-log.txt) · [Numerical transport](../../../../papers/signal-2026-12-25/Inside-R139/Gain/check.py) · [Results](../../../../papers/signal-2026-12-25/Inside-R139/Gain/check.txt) · [Derivation from the clock](../Packets/README.md)

We study the two counterpropagating slow amplitudes $A,B$ in space $X$ and time $T$. Their signs refer to positive frequency in the right-moving field and negative frequency in the other. In particular an input in $B$ used to determine the conjugating part of a response is a **complex basis solution**. One can reconstruct it from two real quadrature experiments.

## 1. An exact threshold for these transport equations

Write $`s=\mathrm{sech}\,X`$ and take $\rho\ge0$. The mixed channel has equations

$$
A_T+A_X=\rho s B,\qquad 3B_T-B_X=\rho s A .
$$

The natural squared norm of a pair is $`\int (|A|^2+3|B|^2)\,dX`$. The corresponding **difference** is conserved for decaying waves by integration by parts. The weights follow from the two carrier frequencies. A physically normalized second amplitude is $\sqrt3 B$.

Let $U(T)$ denote the solution map on this weighted space. The characteristic integral equation has a convergent iteration at finite time, since the coefficients are bounded. The map preserves componentwise positivity and dominates the absolute values of solutions from complex data by evolution of their absolute values.

* **Below $\rho=1/2$**, the norm of $U(T)$ stays bounded uniformly in time. Put $\delta=(\pi/2-\pi\rho)/2$, $\theta=\delta+2\rho\arctan e^X$. Then $(\sin\theta,\cos\theta)$ is stationary. Both entries are between $\sin\delta$ and $\cos\delta$. Positivity bounds the row sums of $U$ by $\cot\delta$. The adjoint for the weighted measure is spatial reflection of the generator, since $s$ is even. The same bound applies to column sums in that measure. The weighted $L^2$ bound follows by Cauchy–Schwarz on each positive kernel row followed by integration.
* **Above $\rho=1/2$**, an exact solution has shape

$$
(A,B)=e^{\sigma T+dX}s^\rho(e^{X/2},e^{-X/2}),
\qquad d=\sigma=(\rho-1/2)/2 .
$$

Substitute $s e^{\mp X}=1\mp\tanh X$. Both tails are square integrable. At equality the stationary shape has nonzero outgoing limits, so this formula no longer proves growth in the space of finite packets.
* **At $\rho=1/2$**, there is a linear upper bound and a linear lower bound for the norm at large $T$. The proof below also locates the growth in a particular input-output coefficient. It uses no stationary infinite input beam.

The integrated coupling $\pi/2$ at threshold is familiar from localized parametric resonance. See [Levkov, Panin and Tkachev, equations 30–34](https://arxiv.org/pdf/2004.05179#page=6). Our question is a finite-packet cost at equality in this two-speed problem. We make no claim of priority for the threshold.

## 2. No exponential growth at equality in this envelope

Let $f=e^X/\sqrt{1+e^{2X}}$, $b=1/\sqrt{1+e^{2X}}$, $c=fb=s/2$. Then $f'=cb$, $b'=-cf$ and $f^2+b^2=1$. The stationary vector $F=(f,b)$ is bounded. Since $c\le f$ and $c\le 3b$, the vector $(1,1)+TF$ is a supersolution with initial values one. Thus each row sum is at most $1+T$. Reflection and the same column argument yield

```math
\|U(T)\|\le 1+T .
```

This is an estimate on the limiting transport system only. At nonzero physical amplitude, small corrections can matter over longer times.

## 3. A finite input with large conjugate output

Seek a comparison solution from $F$ and its perpendicular $(b,-f)$,

$$
Y=(T+p)F+q(b,-f),\quad p=X-2\log(2\cosh X),\quad q=-4\arctan e^X.
$$

Direct substitution works since $p'=-f^2+3b^2$ and $q'=-4fb$. The first component of $Y(0)$ is everywhere nonpositive. The second is at most $2\pi$, and is nonpositive for $X\le-1$. Indeed $p\le3X$ there, $-q\le4e^X$ and $f/b=e^X$, so $Y_2(0)/b\le3X+4e^{2X}<0$.

Fix a final slow time $T$. Prepare $A(0)=0$ and $B(0)=2\pi g$, with $g=1$ on $[-1,4T/3]$, zero outside $[-2,4T/3+1]$ and smooth tapers between 0 and 1. Detect in a window $\eta=1$ on $[0,T]$, zero outside $[-1,T+1]$, with the same kind of tapers. The two characteristic speeds are 1 and −1/3. The union of backward domains of $[0,T]$ at the initial time lies in $[-T,4T/3]$. Our initial pair dominates $Y(0)$ throughout this domain. Positivity therefore gives $A(T,X)\ge Y_1(T,X)$ on $[0,T]$, and $A\ge0$ everywhere.

For $0\le X\le T$, $p\ge-X-2e^{-2X}$, $f\ge 1-e^{-2X}/2$, $b\le e^{-X}$ and $q\ge-2\pi$. Hence

$$
A(T,X)\ge T-X-(T/2+2)e^{-2X}-2\pi e^{-X}.
$$

Integrate over $[0,T]$ and divide by $`\|\eta\|_2\sqrt3\|2\pi g\|_2`$. The denominator is at most $2\pi\sqrt{(T+2)(4T+9)}$. Write $\beta(T)$ for this normalized output projection. The resulting lower bound is

$$
\boxed{\displaystyle\beta(T)\ge
\frac{\max(0,T^2/2-T/4-1-2\pi)}
{2\pi\sqrt{(T+2)(4T+9)}}.}
$$

In particular $\beta(T)\ge T/40$ for $T\ge12$ by $2\pi<7$ and $\sqrt{(T+2)(4T+9)}\le2T+5$. The leading slope of the displayed bound is $1/(8\pi)$. Together with the upper bound this proves linear order for the optimal norm and this particular cross response. The input shape and the receiver window change with $T$. The input norm is always one. Extending the test therefore requires more time and space.

## 4. Reproduction and limits

The replay uses a seventh-degree smoothstep with three vanishing derivatives at either end. In the canonical variables $(A,\sqrt3 B)$, evolve the local mixing by its exact hyperbolic matrix for half a step, translate three and minus one grid sites, then mix for another half-step. The grid spacing is $1/(3n)$, with $n$ steps per unit time. The box contains the entire characteristic fan. Two resolutions agree to within 0.0003 in the chosen projection through $T=64$. This is a numerical check on the proof. The [packet calculation](../Packets/README.md) separately integrates the original linearized equations.

Lean checks the two carrier ratios, differential substitutions, pointwise inequalities, polynomial lower estimate, root bound and implication from a projection to the [quantum cost](../Readout/README.md) given a noise inequality. Positivity of the propagator, the characteristic and integration arguments, the field approximation and quantization are written arguments outside Lean.
