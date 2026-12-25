[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R128/Cell/Propagation.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Controlling the two directions

[Stationary result and definitions](README.md) · [Exact rational checks](../../../../papers/signal-2026-12-25/Inside-R128/Cell/bounds.py) · [Transcript](../../../../papers/signal-2026-12-25/Inside-R128/Cell/bounds.txt)

All norms on operators are spectral norms. Write $`h_*=L^{-3}=P^{-1/2}`$, $Q=1024$, $m=g+q/(2P)$ on each eigenline, $k=2P\sqrt{2m}$ and $k_0$ for its initial value. Then $m>0.99$, $k>2P$ and the maximum ordinary perturbation is $5/P$ or less. Each echo perturbation has norm at most $`3h_*`$. Throughout this proof $q=-E$ is in the retained band. No smallness of the **background change** is assumed.

## Forward action

Work in the fixed real orthonormal eigenbasis of each slot, using the original basis at joins. The unperturbed scalar wavenumber may change with the background. Suppress scalar phases in comparing unitary actions. On a constant background $v$, set $U=v+q/(2P)$. For an ordinary slot with perturbation $z$, subtract $2P\sqrt{2U}$, integrate the linear term $\sqrt2 P z/\sqrt U$ and use the unit-area profile. This gives $K/\sqrt U$. The change from using $v$ is less than $2000/P$ in norm. Taylor's second derivative remainder costs less than $25/P$ since the second derivative of $2\sqrt{2m}$ has magnitude below 1. This estimate applies to the tag too.

On an echo, expand through degree three about $U=u+q/(2P)$. The integral of both odd terms vanishes. The second-order term is

```math
 -\frac{J}{2\sqrt2\,U^{3/2}}
 \big((n^2\alpha^2+\beta^2)I\ \pm 2n\alpha\beta Z\big).
```

Here $\int h^2=60\cdot64^2/(13\binom{12}6)=J$. The scalar part need not be measured. The signed term gives the angle in the main text because the propagation uses $\exp(-i\int k)$, with $U$ in place of $u$. The fourth derivative of $2\sqrt{2m}$ has magnitude less than 4. Thus the integrated remainder is at most $`60P(4/24)(3h_*)^4`$. The change from replacing $U$ by $u$ in the signed term is at most $J\cdot2\cdot2\cdot Q/(2P)$ by the derivative bound for $m^{-3/2}$. Summing the two echoes and nine ordinary gates costs less than $`110000/P<h_*/10`$. Unitary telescoping is valid even for noncommuting slots. These estimates apply just after each complete gate or echo. There is no approximation of a large common phase by a small number.

## Reflection and normalization

At energy $-q$ the equation is $\phi''+k^2\phi=0$. Define

```math
 F_\pm=\tfrac12\left(\sqrt{k/k_0}\,\phi\ \pm i\phi'/\sqrt{k k_0}\right).
```

Direct differentiation gives diagonal generators $\mp ik$ coupled by $b_0=k'/(2k)=m'/(4m)$. In the interaction picture of these diagonal generators the off-diagonal blocks are $b_0\exp(\pm2i\int k)$ in a single slot, up to constant unitary factors. At joins the wavenumber is scalar. The norm of the integrated coupling, bounded by the integral of its norm on all ordinary and echo slots, is at most

```math
 \eta=\frac{9\cdot2\cdot5/P+2\cdot4\cdot3h_*}{4\cdot0.99}.
```

Use twice the peak for the variation of a single bump. Products over these slots differ from the uncoupled transfer by at most $e^\eta-1\le\eta/(1-\eta)$, also for any prefix.

On the large ramp a variation bound alone would stay of order one. Integrate the oscillatory block by parts instead, using $(\exp(\pm2i\int k))'=\pm2ik\exp(\pm2i\int k)$. On every prefix the primitive of the interaction generator has norm below $253/P$ by $|b_0|,|b_0'|,|k'/k|\le1$, length 252 and $k>2P$. Indeed the two endpoint terms cost at most $1/(2P)$ and the integral term at most $252\cdot2/(4P)$. The total coupling integral there is below $0.3$ by monotonicity and $\log(m_{\rm end}/m_{\rm start})/4$. If $T'=AT$ in this picture with initial identity and $R=\int A$, then $T-I=RT-\int RAT$. Its norm is at most $(253/P)e^{0.3}(1+0.3)<1000/P$. This use of the primitive is important when the propagation distance is large.

Combine both bounds by multiplying the factors $1+\mathrm{error}$. The pair transfer error on every prefix is below $`6.5h_*`$. Starting with $(v,-v)$ costs a factor $\sqrt2$. Including the phase estimate with the same factor still costs less than $`10h_*`$ on the pair. At the wall add the mismatch on each direction. Reality of the slot generators gives conjugate forward and backward unitaries on the same $v$. Division by the positive scalar $\sqrt{k_0/k}$ at the wall and summation of the two directions yields the $2d$ estimate. On the free plateau $k=k_u$, with $k_0/k_u>0.55$. Everywhere $`\|k_0/k\|\le1.02`$, so $`\|\phi\|^2/2\le2(1.02)(1+6.5h_*)^2<2.1`$.

## Matter checks

These are checks along the prescribed homogeneous eigenlines. With dots denoting derivatives with respect to $\log a$, density and pressure are $\rho=2Pm/a^4$, $p=2P(m-\dot m)/(3a^4)$. The inequalities $m>|\dot m|$, $4m>5|\dot m|+|\ddot m|$, $8m>2|\dot m|+|\ddot m|$ suffice for decreasing density, $`0<p<\rho`$ and $`0<dp/d\rho<1`$ there.

On the ramp $|\dot g|/g\le0.52$, $|\ddot g|/g\le0.69$ since $|S'|\le15/8,\ |S''|\le6$ and $\log 3<1.10,\ \log64>4$. They also imply the ordinary derivative bounds used in the integration by parts since $a\ge4$. Outside it each slot has ordinary first and second derivatives at most $`12\cdot3h_*`$ and $`120\cdot3h_*`$ by differentiation of the bump on width at least one. Multiplying by $L$ and $L^2$ as appropriate still gives the claimed inequalities, including the distant return. This is one reason for the large $P$. No microscopic construction of this substance or spatial stability proof is supplied.

The paired transfer calculation is related to [Visser's transfer bounds](https://arxiv.org/abs/quant-ph/9901030). This specific finite model and the estimates above are written mathematics. The [Lean steps](../../../../papers/signal-2026-12-25/Inside-R128/Cell/Stationary.lean) and [arithmetic replay](../../../../papers/signal-2026-12-25/Inside-R128/Cell/bounds.py) check selected implications and constants.
