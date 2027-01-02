# Transfer of the instrument and field limits to a smaller penalty

**R567 · Conditional exponent audit**  
[Equilibrium proof](Scale.md) · [Matrix theorem](Matrix.md) · [Signal suppression](Limits.md) · [Integer pulse](Pulse.md) · [Arithmetic](powers.py) · [Transcript](powers.txt)

The baseline results and detailed proofs use the old sufficient example $\beta=q^{96}$. This addendum gives a different path with the same limiting conclusions and weaker quantitative errors. This changes the allowed physical model sequence. It does not accelerate a fixed experiment at the old penalty.

Use $b=3/4$, $\beta=q^{16}$, $B=\log_{1/b}\beta$ and

$$
 L=\left\lfloor\tfrac{21}{128}B-2\log_{1/b}B\right\rfloor.
$$

Under [Scale](Scale.md), the cutoff $S\le Cq^2 B/\beta$ gives a commuting approximation of Frobenius error $\epsilon=O(q^{-21/8}B^{1/4})$. The same estimate applies on the doubled cutoff. The good event gives the earlier exponential Fourier control with $m$ of order $\log\log q$, with a tail probability smaller than any power of $q$. As before $a=m^{-1/10}$ and $t=\lfloor m^{1/3}\rfloor$. All bounds below absorb fixed powers of $B,m$ into $q^{o(1)}$ except where a logarithmic margin matters.

## 1. Surface and scalar-probe results

Here $b^L\asymp q^{-21/8}B^2$. Thus $\epsilon b^{-L}=O(B^{-7/4})$, which still beats every inverse power of $m$. The additional full-weight Hessian correction $\beta^{-1} Lq^2 b^{-2L}$ is at most $q^{-35/4+o(1)}$. This establishes the hypotheses of [Shared Pole](../Draft-R566/paper/SharedPole.pdf) and [Gauge](../Draft-R566/Gauge.md). The independent free-wall criterion is unchanged.

On the smooth cutoff the norm of the loop residual $\mathcal R$ is $q^{-7+o(1)}$ or smaller, the inverse norm is $O(b^{-L})$ by the Neumann estimate, and the logarithmic determinant derivative per unit tangent is at most $q^{37/8+o(1)}$ by the dimension bound $O(Lq^2b^{-L})$. In [Fluctuations §3](../Draft-R566/Fluctuations.md), division by $\sqrt\beta$ makes this last contribution $q^{-27/8+o(1)}$, and the divergence costs $q^{-6+o(1)}$. The derivative of the moving direction times the ring gradient costs $q^{-7+o(1)}$. The cutoff and moment bootstrap therefore still work. The uniform-probe conclusions use only this argument and the commuting trace and variance estimates, which have unchanged limits.

## 2. Gaussian interpolation and the edge

Use [Matrix §2](Matrix.md) with $N=\sqrt{\beta q}=q^{17/2}$. Before Gaussian smoothing, the summed absolute coefficient bounds in the derivative of the interpolation are now the following, up to $q^{o(1)}$.

| Derivative of the comparison function | Bound | Exponent |
| --- | --- | ---: |
| First in the force | $q^2(q^2+q^{37/8})/N$ | $-15/8$ |
| Mixed in the doors and force | $q^2/N$ | $-13/2$ |
| Second in the force, residual part | $q^4 q^{-1} q^{-7}$ | $-4$ |
| Second in the force, moving Gaussian | $`q^4\|g\|/(\sqrt q N)`$ | $-4$ times $`\|g\|/q`$ |

Smooth with Gaussian standard deviation $q^{-5/2}$ per real coordinate. The cost against the force Lipschitz constant is $O(q^{-3/2})$ by dimension. The second derivatives gain at most $q^{5/2}$ times the force Lipschitz constant, and the mixed derivatives the same factor times the door constant. The replacement by the commuting Gaussian has Frobenius cost $q^{-17/8+o(1)}$ by the approximation bound. Thus the comparison error for either Gaussian is at most

$$
 q^{-5/4} L_z + q^{-15/4} L_U
$$

eventually for fixed test lists. This weaker bound suffices for the operator-norm ramp. For the fixed trace-moment bootstrap no smoothing is needed. On $`\|g\|\le q^2`$ the last coefficient is still at most $q^{-3+o(1)}$, so one may use $q^{-3/2}$ in place of $q^{-25}$ in the differential inequality. No moment order grows during this step. The growing-order proof of the spectral edge is on the Gaussian proxy only. Its row sums and maximal entry estimates use the same angular window. This transfers the limiting trace moments, spectral norm convergence, and fixed translation or derivative extensions with their polynomial-in-$`m`$ costs. It does not transfer the original $q^{-20}$ excess probability estimate.

## 3. Deformation and lower bound

The [coupled alternative](Limits.md) changes the doors by operator norm $O(a\sqrt{q/\beta})$ and Frobenius norm $O(aq/\sqrt\beta)$ on the good event, using the newly established norm limit. The Taylor remainder is $q^{-6+o(1)}$ or smaller, since $\sqrt\beta$ times two factors of order $q^{-7+o(1)}$ has this order. The clipped Lipschitz test in Limits §3 uses projection of each scaled matrix onto the Frobenius ball of radius $q$ and divides the final norm by $\sqrt q$. Its Lipschitz constants are therefore $L_z\le P_m/\sqrt q$ and $L_U\le P_m\sqrt q$ by differentiation of the bounded word operators, with $P_m$ polynomial in $m$. The comparison in §2 suffices. The projection changes the test with vanishing probability by the norm bounds. The remaining sector identity and the dominated convergence argument use the same Fourier control as before. This proves the same band suppression, with the lower query order now $q^{15/2}/a$.

## 4. Instrument and the order test

In the [route proof](Pulse.md) set $D=q^{15/2}$, $\eta=O(q^{-7}\sqrt B)$ and $N=q^2$ cycles. The three errors $D\eta^2$, $N\eta$ and $D^2\eta^2/N$ respectively have powers $-13/2,-5,-1$, before factors polynomial in $m$ and logarithms. The finite counters and programming argument still apply. The error per pulse is $q^{-1+o(1)}$ or smaller. This also suffices for the growing equal-weight experiment up to $n\le q^{1/3}$ in [Carriers §3](Carriers.md). A compiled route on the paired carrier is exactly conjugation by the same route. The small-angle approximation in [Pair](Pair.md) remains applicable since $q\eta\to0$, and even $D\eta^2$ times fixed powers of $m$ tends to zero.

For fixed annular unit tests and fixed nonzero exposure, the upper and lower distinguishing costs now match at

$$
 \Theta(q^{15/2}m^{1/10}).
$$

This improves a sufficient preparation path. It gives neither the best possible growth law nor a finite size at which a laboratory can reach this regime. The asymptotic order is still prohibitive. [Scale §§7–8](Scale.md) describes an additional path with a smaller power under further estimates. The two scalar floors in [Reader](Reader.lean) apply to the particular inequalities in those proofs, without optimizing over other arguments. A different intrinsic penalty or layer law may change or remove the whole limit.
