# How can the observer know when to stop?

**R466 · [Boundary theorem](Main.md) · [Measurement model](Observation.md)**

Every fixed finite list eventually becomes visible at small enough phase, in the sense that $S_h(w)=P(hw)/h^2$ tends to $Q(w)$. Watching successive estimates agree gives no bound on how much remains. Here are two different sources of a stopping guarantee. Both require access to successively finer settings and arbitrarily many fresh trials if necessary.

## A. One independent scalar

Supply $U$ with $0\le U-L\le\epsilon/6$ at the requested error. Exact $L$ is a special case. This is a significant input. A procedure for learning the whole law could already estimate $L$ to error $3d$ times its uniform error, by summing three traces. Conversely an independently valid upper confidence bound this tight is enough to learn the entire tensor to the specified accuracy in product-vector norm. If the input itself is statistical, add its failure probability to that of the procedure below.

Use the six rays $w=e_i\pm e_j$ for $`i<j`$. Each $S_h(w)$ is positive and bounded above by $Q(w)$. Summing $Q(w)$ over the rays gives $4\sum_i Q(e_i)$. For unit $p$, and $k$ the third index distinct from $i,j$, write
$$
 c_w(p)=\frac{(p_i\pm p_j)^2-p_k^2}{4}.
$$
Direct expansion gives $Q(p)=\sum_w c_w(p) Q(w)$ and $-1/4\le c_w(p)\le1/2$. The [Lean calculation](Census.lean) verifies these identities for each rank-one spatial term.

At stage $n\ge1$, set $h=2\pi/2^n$ and obtain symmetric estimates within operator error $r=\epsilon/(12d)$ for all six $S_h(w)$. Take lower cuts $F_w=\widehat S_h(w)-rI$. Put

```math
 D=U-\tfrac14\sum_w\mathrm{tr}\,F_w.
```

On coverage each $Q(w)-F_w$ is positive and their traces sum to at most $4D$. Thus their weighted sum is between $-D I$ and $2D I$. Stop at $0\le D\le2\epsilon/3$ and return
$$
 \widehat Q(p)=\sum_w c_w(p)F_w+\tfrac12D |p|^2 I .
$$
Its uniform error is at most $3D/2$. With $`a_h=\sum_w\mathrm{tr}\,S_h(w)/4`$,
$$
 D\le U-L+(L-a_h)+3dr .
$$
The middle term tends to zero and the other two sum to at most $5\epsilon/12$. No monotonicity of $S_h$ is needed.

### Explicit shot schedule

Use $J=6d(d+1)/2$ scalar settings including internal pair sums. Let $b=r/(2d)$ and $`\alpha_n=15\alpha\,16^{-n}`$. Each Bernoulli probability is at most $2Uh^2$. The two-sided Bernstein bound gives scalar error at most $b$ after division by $h^2$ at simultaneous failure cost $\alpha_n$, with
$$
 m_n=\left\lceil\frac{2(2U+b/3)\log(2J/\alpha_n)}{h^2 b^2}\right\rceil
$$
shots per setting. Indeed the variance is at most the mean and the centered outcomes have magnitude at most one. The usual exponential bound follows by expanding the exponential and bounding the absolute moments of order at least two by that variance, with $j!\ge2\cdot 3^{j-2}$ for $j\ge2$. Apply the resulting tail estimate to both signs. Row sums bound the operator error as in [the measurement proof](Observation.md).

After a fixed world-dependent stage, a successful stage always stops. Reaching stage $n+1$ then has probability at most $\alpha_n$. Since $m_n=O(n4^n)$ the expected total is finite in each fixed world. Costs can be large. [The synthetic replay](stop.txt) draws aggregated binomial counts for 384 cases across four path lengths at fixed $Q$, with target error 0.25. Its largest schedule exceeds 55 trillion launches. The experiment [testing a particular alternative](Trial.md) asks a narrower question.

## B. Count the active channels

Instead of a tight total, supply any finite $B\ge L$ and the exact count $K$ of ports with $v_a\ne0$ and $t_a>0$. Require a distinct readable label for each port. There may be other, inactive ports. If $K=0$, return zero immediately. A port is one incidence row block with one shift. Merging several unrelated shifts under a single label invalidates this proof.

In trial $j\ge1$ choose an axis uniformly and an independent uniform integer from $0$ through $m-1$, where $m$ is the smallest power of two strictly above $j$. Use that many turns divided by $m$ along the axis. Choose a uniformly random internal basis vector. Record the label, if any, after one tick. At fixed phase $k$ the port probability averaged over internal inputs is

```math
 \frac{4\sin^2(k\cdot v_a/2)}{d}
 \mathrm{tr}\!\left(A_a\mathrm{sinc}^2\sqrt{M(k)}\right).
```

The trace factor is at most $t_a$. Along each axis the average of the first numerator factor over the grid is either zero or two by finite character orthogonality. Thus the unconditional probability of that label at trial $j$ is at most $2t_a/d$.

Every active port has a nonzero shift coordinate. Near zero on that axis $M(k)\to0$, so the trace factor stays strictly positive on some interval where the phase factor is positive. The increasingly fine grids therefore give a positive probability bounded away from zero for each port eventually, with constants depending on the device. Independent runs and a finite union bound imply that the first time $`T_*`$ when all $K$ labels have appeared has an exponentially decreasing tail in that device.

Fix a weakest port before sampling, with $t_{\min}>0$. If $`2t_{\min}T_*<\beta d`$, this one port was hit within the first $\lfloor\beta d/(2t_{\min})\rfloor$ trials. The union bound for its hits costs at most $\beta$. There is no union over labels or possible stopping times here. Consequently with probability at least $1-\beta$,

```math
 t_a\ge \frac{\beta d}{2T_*},\qquad
 |v_a|^2\le R^2=\frac{2BT_*}{\beta d}
```

for every active port. [Census simulation and alias checks](census.txt)

### From that radius to the law

For any $w$, the [two spectral inequalities](Observation.md) applied to the displacement and then to the tick imply
$$
 0\preceq Q(w)-S_h(w)\preceq
 h^2 |w|^4\left(R^2B/12+B^2/3\right)I.
$$
Use the six rays again. Select a dyadic phase small enough that the right side has norm at most $\epsilon/6$. With fresh data estimate each $S_h$ to operator error $\epsilon/6$ and remaining failure budget $\alpha-\beta$, using the same shot formula with $U=B$ and the new tolerance. Return the six-term interpolation without the shift. The sum of the absolute coefficients is at most three, giving uniform error at most $\epsilon$. Conditioning on the census data validates the second experiment. Use the first adequate dyadic scale, so the cost for fixed accuracy is polynomial in $`T_*`$ and has finite expectation. A loose upper bound on $K$ cannot tell the observer that the last label has appeared. [What fails without the other assumptions](Deadline.md)
