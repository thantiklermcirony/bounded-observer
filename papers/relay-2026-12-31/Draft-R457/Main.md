# A local observer must keep the rare answers possible

**Daniel John Murray · Bounded Observer R457 · 30 December 2026 · Written theorem for review**

[Guide](README.md) · [Depth and time](Boundary.md) · [Construction](Tile.md) · [Earlier energy result](../Draft-R456/Main.md) · [Prior work](Context.md)

[R455](../Draft-R455/Stream.md) counted the memory needed to turn independent randomized inputs into a given stream. R456 constrained the arrangement of the energy store. Here we drop energy conservation altogether. Is there still a cost to having enough information available at the right place and time?

## 1 · Experiment

On a finite open line put $N$ distinct port sites of dimension $d$ and any number of private sites. Every site has dimension at most a fixed $q\ge d$. Ports and storage may be interleaved at will. At launch the ports are independently maximally mixed and the private state is independent of them. It may be mixed and entangled across the entire line. The private dimension $m$ counts all extra sites, including clocks, controllers and work registers. Each port is read in a fixed basis at the end. Require the joint output distribution to be close in total variation to $p^{\otimes N}$ for one fixed law $p$ on $d$ letters.

A unitary acts on the line. No extra information enters, and no uncounted register is discarded along the way. Gates may be tailored to the law and size. A supplied external schedule is allowed. Time-independent devices are included in the continuous comparison. There is no condition on the source energy or its graph beyond the restrictions on **dynamics** below.

Use natural logs and define
$$
 R_N=\frac{\log m}{N},\qquad
 D_\beta(p)=\log d+\frac{\log\sum_j p_j^\beta}{\beta-1}
 \quad(1<\beta<\infty).
$$
This is the order-$`\beta`$ Rényi divergence from uniform. Its endpoints are $D_1=\log d-H(p)$ and $`D_\infty=\log(d\,p_{\max})`$.


## 2 · The bound

For a circuit of $t_N$ layers of disjoint nearest-neighbour gates set $B_N=2t_N\log q$. For evolution for time $T_N$ under a piecewise continuous sum of on-site terms and nearest-neighbour interactions of norm at most $J$ per bond set $B_N=4qJT_N$ in units with $\hbar=1$. The [boundary estimate](Boundary.md) allows smaller budgets, in particular $6JT_N$ on a qubit line.

**Theorem.** Suppose $\limsup B_N/\log N\le\alpha<\infty$. If
$$
 \limsup R_N < D_{1+1/\alpha}(p),
$$
then total variation distance of the **entire word** tends to one. Use $D_\infty$ when $\alpha=0$. Thus a sequence with error eventually bounded away from one requires $\liminf R_N\ge D_{1+1/\alpha}(p)$, by applying the same argument on subsequences.

* At sublogarithmic depth or time the required rate is exactly $D_\infty$. [Independent finite tiles](Tile.md) attain the rate with zero error under scheduled control.
* At any fixed positive $\alpha$ this is a lower bound. [Counting each private site once](Guard.md) gives a stronger circuit bound and an exact test for a relaxed model. Optimality for actual circuits is open.
* If $p$ is nonuniform on its positive support and $R_N\to D_1$, depth divided by $\log N$ must **diverge** for error bounded away from one. The same holds for $JT_N/\log N$. Indeed strict Jensen for the exponential of $(\beta-1)\log p_X$, $X\sim p$, gives $D_\beta>D_1$ at every fixed $\beta>1$. A bounded subsequence would contradict the theorem. If $p$ is uniform on its support, all orders agree.

## 3 · Which exceptional words should a tester count?

For any law $v$ on the positive support of $p$ write
$$
 L(v)=\log d+\sum_j v_j\log p_j,\qquad
 I(v)=\sum_j v_j\log(v_j/p_j).
$$
Zero terms contribute zero. At $\alpha>0$ set $Z=\sum_j p_j^{1+1/\alpha}$ and $u_j=p_j^{1+1/\alpha}/Z$. Expanding the logarithm gives
$$
 L(v)-\alpha I(v)=\log d+\alpha\log Z-\alpha D(v\Vert u).
$$
Relative entropy is nonnegative with equality at $v=u$. Hence the maximum is exactly the divergence in the theorem. At zero budget ratio choose a letter with largest probability.

Choose $R'$ strictly between the limsup of the actual rate and the maximum. For a maximizing $v$ choose $c>0$ with
$$
 c I(v)<1,\qquad c(L(v)-R')>\alpha .
$$
The available interval is nonempty by the strict rate gap, with no upper restriction if $I(v)=0$. Set $b=\lfloor c\log N\rfloor$. Order the ports along the line and group them into $K=\lfloor N/b\rfloor$ disjoint intervals of $b$ ports each. Use the hull from the first to the last port of each group. Omit leftovers. The sum of their internal log private dimensions is at most $NR_N$. At most $NR_N/(bR')$ intervals can cost more than $bR'$. Thus at least a fixed positive fraction have private dimension at most $e^{bR'}$. Select $M$ such intervals with $M$ of order $N/b$. The test may depend on the layout. It never depends on the observed answers.

## 4 · A rare event with many chances to appear

Round $bv$ to counts adding to $b$ on its support, with empirical law $v_b\to v$. The test event $E$ on one interval consists of all words with exactly those counts. Under the target its probability is
$$
 s=|E|d^{-b}e^{bL(v_b)}\ \ge\ (b+1)^{-d}e^{-bI(v_b)}.
$$
Indeed, under $v_b$ those counts are a mode. Changing a count vector away from the mode by moving one unit from a donor with current count $k_i\le bv_{b,i}$ to a recipient with $k_j\ge bv_{b,j}$ multiplies its mass by $k_i v_{b,j}/((k_j+1)v_{b,i})\le1$. All other supported counts can be reached by such moves, and there are at most $(b+1)^d$ possibilities. The likelihood ratio under $p$ versus $v_b$ on this type is $e^{-b I(v_b)}$.

Thus $Ms\ge N^{1-cI(v)+o(1)}\to\infty$. By [the boundary lemma](Boundary.md) each selected event has actual probability at most

```math
 r=|E|d^{-b}\exp(bR'+B_N)=s\exp\{B_N-b(L(v_b)-R')\}=o(s).
```

Write $X$ for the number of hits. Under the ideal law it is binomial with mean $Ms$ and variance at most $Ms$. Under the actual law its mean is at most $Mr$ even with arbitrary correlations. Testing $X\ge Ms/2$ and applying Chebyshev and Markov gives

```math
 {\rm TV}\ge 1-\frac4{Ms}-2\,r/s\longrightarrow1.
```

This proves the theorem. [Finite examples](Challenge.md) use exact binomial tails.

## 5 · A stronger error estimate

Any $k$ of the selected events jointly have probability at most $r^k$, by applying the lemma to the union of their intervals. For $z\ge1$, expand $\prod_i(1+(z-1)1_{E_i})$. This gives $\mathbb E_{\rm actual} z^X\le(1-r+rz)^M$.

Let $P,Q,F$ be the laws of $X$ for the device, the ideal binomial and a binomial of parameter $r$. For $`0<r<s<1`$ and $0<\theta<1$, $Z=(Q/F)^{1-\theta}$ is a positive constant times $z^X$ for some $z>1$. The overlap of the original streams is no larger than the overlap after counting. Therefore

```math
\begin{aligned}
1-{\rm TV}&\le\sum_x\min(P_x,Q_x)
\le\sum_x(P_xZ_x)^\theta(F_x Z_x)^{1-\theta}\\
&\le(\mathbb E_P Z)^\theta(\mathbb E_F Z)^{1-\theta}
\le\mathbb E_F Z\\
&=\big[r^\theta s^{1-\theta}+(1-r)^\theta(1-s)^{1-\theta}\big]^M .
\end{aligned}
```

For $\theta=1/2$ this is at most $\exp[-M(\sqrt s-\sqrt r)^2/2]$ by expanding squared differences. The first-moment proof already covers deterministic targets.

The calculation assumes a line and a pattern of contacts. It does not derive space itself. It shows what the mechanics of that assumed arrangement would forbid even if any available energy cost were paid.
