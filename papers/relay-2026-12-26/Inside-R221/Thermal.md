# The price of judging a law that leaves equilibrium unchanged

**R221 · Analytical draft for review · Autonomous thermal memory**

[Guide](README.md) · [Reproducible checks](thermal.py)

Two worlds have exactly the same equilibrium. They differ in the barriers controlling how fast transitions occur. An observer has one prepared blank. Can the dynamics themselves write the right answer into a stable label without a clock choosing the readout instant?

In this class the answer is yes for any finite holding time, with a sharp asymptotic free-energy price over a range of contrasts. The price of keeping a decision and the price of learning it **add** at leading order. Taking the larger of two separate costs would underestimate the requirement.

## 1 · Resources and result

Take two irreducible continuous-time Markov generators $Q_+,Q_-$ on the same finite states with the same allowed edges. Both obey detailed balance with the same strictly positive probability law $\pi$. Write $c_{b,ij}=\pi_i Q_b(i,j)=c_{b,ji}$ on edges and assume

$$
 |\log(c_{+,ij}/c_{-,ij})|\le\delta,\qquad
 \kappa=\sinh^2(\delta/4)>0.
$$

All blank preparation, states, label sets and transition laws are fixed before starting. The two laws are specified alternatives, and every allowed design obeys this contrast ceiling. There is no external drive during a run. The common initial law $\mu$ is supported off two disjoint readout sets $A_+,A_-$. Require under each $b$ that

```math
 \Pr_b\{X_s\in A_b\ \text{for every}\ T\le s\le T+H\}\ge1-\epsilon.
```

$T$ is a deadline in the performance guarantee. The apparatus takes no action at $T$. A wrong answer, a blank or any exit during the interval is a failure. No observer needs to know when within the interval the label is examined.

The resource is $F=D(\mu\Vert\pi)$ in nats. For Gibbs weights $\pi_i\propto e^{-E_i/(k_B\Theta)}$, expanding the logarithm gives the prepared mean energy minus temperature times entropy, relative to the equilibrium value, in units $k_B\Theta$. This charges the initial departure from equilibrium. It excludes construction, repeated reset machinery, the bath itself, output transduction and all rate engineering beyond the bounds stated here.

**Theorem.** Fix $\delta$ with $0<\kappa\le1/2$. Write $R=H/T\ge1$. Optimizing over finite equipment and a common time scale, the infimum has the following law as $\epsilon\downarrow0$, uniformly in $R$,

$$
 F_{\min}(\epsilon,R)
 =\log R+\frac{\log(1/\epsilon)}{\kappa}
 +o\big(\log R+\log(1/\epsilon)\big). \tag{1}
$$

The upper construction even has bounded degree and uniformly bounded outgoing rates for fixed contrast. It uses a growing deadline in those units. Rescaling all rates together implements any prescribed deadline if an absolute rate bound is dropped. The lower bound holds for every deadline and every set of readout sizes. For $\kappa>1/2$ we prove lower and upper coefficients $\max(1,1/\kappa)$ and $1+1/(2\kappa)$ for the term multiplying $\log(1/\epsilon)$, with the same additive $\log R$. No sharp equality is claimed there.

At equilibrium no common snapshot statistic distinguishes the laws. Under either law a finite irreducible device eventually visits every state, so indefinite storage is impossible. In the finite window, initial free energy can be held either in a high energy blank or in a low entropy preparation. The construction below makes the tradeoff explicit.

## 2 · A lower bound coupling learning and storage

Let $`Q_*`$ have edge conductances $\sqrt{c_+c_-}$. It has the same equilibrium. Write $P_b^t=\exp(t Q_b)$ on observables, including $`b=*`$. Use $\langle\cdot,\cdot\rangle_\pi$ for the equilibrium inner product and $\mathcal E_b(h)=\langle h,-Q_b h\rangle_\pi$ for the sum of $c_{b,ij}(h_i-h_j)^2$ over unordered edges.

For each answer $b$ form the survival function $s_b$ equal to zero off $A_b$ and on it equal to

```math
 s_b=\frac1H\int_0^H \exp(t Q_{b,A_b})\mathbf1\,dt,\qquad g_b=1-s_b .
```

The restricted matrix retains the full diagonal, so the semigroup discards a trajectory at the first exit. This auxiliary average involves no physical monitor. We have $0\le g_b\le1$, $g_++g_-\ge1$, $\mu P_b^T g_b\le\epsilon$ and

$$
 \mathcal E_b(g_b)=\mathcal E_b(s_b)
 =H^{-1}\langle s_b,1-\exp(H Q_{b,A_b})\mathbf1\rangle_{\pi,A_b}
 \le H^{-1}. \tag{2}
$$

The equality follows by differentiating the restricted exponential and integrating. Also $`\mathcal E_*(g_b)\le e^{\delta/2}/H`$.

Fix $`0<r<1/\kappa`$. Choose $a>r+2$ large enough that

$$
 \frac{(a-1)(r+1)}{ar}\ge\cosh^2(\delta/4)=1+\kappa .
$$

Use $\Phi(u,v)=u^a v^{-r}$ for $u\ge0,v>0$. Set $g=g_b$, $`U_t=P_*^t g`$ and $V_t=P_b^t g+\epsilon$. Then

$$
 \sum_i \pi_i \Phi(U_t(i),V_t(i))\quad\text{is nonincreasing}. \tag{3}
$$

Indeed, differentiate the sum and pair the two directions of each edge. Its negative derivative is a sum of integrated quadratic forms on the straight segment joining the adjacent pairs $(U_t,V_t)$. The matrix has diagonal $`c_*\Phi_{uu},c_b\Phi_{vv}`$ and off-diagonal $`(c_*+c_b)\Phi_{uv}/2`$. The ratio $\Phi_{uu}\Phi_{vv}/\Phi_{uv}^2$ is $(a-1)(r+1)/(ar)$ in the positive interior. Since $`(c_*+c_b)^2/(4c_*c_b)\le\cosh^2(\delta/4)`$, each matrix is positive semidefinite. Continuity covers $u=0$.

The gain over the initial tangent plane is

$$
 B_i=\Phi(U_T,V_T)-\Phi(g,g+\epsilon)
 -\nabla\Phi(g,g+\epsilon)\cdot(U_T-g,V_T-g-\epsilon)
$$

pointwise. Ordinary convexity gives $B_i\ge0$. The two initial gradient components, viewed as functions of $g\in[0,1]$, have Lipschitz constants bounded independently of $\epsilon$. Each second derivative along this evaluation is bounded by a constant times $g^{a-r-2}$ for $g>0$. For any such Lipschitz function $h$ and generator $Q$,

```math
 |\langle h(g),(I-P^T)g\rangle_\pi|
 \le T\,\mathrm{Lip}(h)\mathcal E_Q(g).
```

Indeed integrate the edge bilinear form with entries $h(g),P^t g$, apply Cauchy–Schwarz, and use $\mathcal E_Q(P^t g)\le\mathcal E_Q(g)$ by diagonalizing the reversible generator. Thus (2) and (3) imply

$$
 \sum_i\pi_i B_i\le C_{\delta,r,a} T/H . \tag{4}
$$

This subtraction preserves the holding-time factor. A bound on total $\Phi$ alone would lose it. An explicit constant for (4) is $C_{\delta,r,a}=e^{\delta/2}a(a-1+r)+r(a+r+1)$, from the two gradient components by the product rule and $0\le g\le g+\epsilon$.

Write $\ell=\log(1/\epsilon)$ and let $G$ contain starting states with $P_b^T g_b\le\ell\epsilon$ for both labels. Markov's inequality gives $\mu(G)\ge1-2/\ell$. At each such state, for at least one $b$, $`P_*^T g_b\ge1/2`$. For this $b$, $B_i\ge 2^{-a}[(\ell+1)\epsilon]^{-r}-C'$, since the initial values and gradients are bounded. Summing (4) over both choices yields

$$
 \pi(G)\le C'' R^{-1}[(\ell+1)\epsilon]^r
$$

for sufficiently small $\epsilon$. Grouping the terms of relative entropy inside and outside $G$ by the log-sum inequality now gives

```math
 F\ge(1-2/\ell)\,[\log R+r\ell-r\log(\ell+1)-O(1)]-\log2.
```

First take $\ell$ large with $r$ fixed, then let $r$ approach $1/\kappa$. This proves the additive lower bound, including when $R$ varies.

For a **single known blank state** $o$ the finite bound is particularly simple. At that same state $V_T\le2\epsilon$ for either label, and one label has $U_T\ge1/2$. The initial tangent evaluated at $(U_T,V_T)$ is at most $a$, since its constant term is $(1-a+r)\Phi\le0$, the $V_T$ coefficient is nonpositive and the $U_T$ coefficient is at most $a$. For the choice of label giving $U_T\ge1/2$, (4) therefore yields

```math
 e^F=1/\pi_o\ge
 R\,\frac{2^{-a}(2\epsilon)^{-r}-a}{C_{\delta,r,a}} .
```

This holds for any admissible $a,r$, and can be weak for finite error.

### The cost of holding even one prescribed answer

For completeness take $G$ above intersected with the blank support and fix one label with set $A$. Sample at steps $T$, putting $P=P_b^T$, $K=P_{AA}$ and $m=\lfloor R\rfloor$. To ensure survival at these steps define $G$ here using the full conditional failure probability in place of $P_b^Tg_b$. This also has $\mu(G)\ge1-2/\ell$. From the conditional equilibrium on $G$ the probability of being in $A$ at steps $1,\ldots,m+1$ is at least $1-\ell\epsilon$. By reversibility it equals $\langle P_{AG}1_G,K^m1_A\rangle_{\pi,A}/\pi(G)$.

Enlarge $A$ to $A'=G^c$, which only increases this probability, and replace $K$ by $P_{A'A'}$. Then $P_{A'G}1_G=(I-K)1_{A'}$. In the spectral basis of $K$, eigenvalues $0\le\lambda<1$ follow from positive definiteness of the exponential and strict escape from $A'$ for nonempty $G$. The probability for the enlarged set is $\sum p_\lambda\lambda^m$, with $`p_\lambda=(1-\lambda)\|\Pi_\lambda1_{A'}\|_\pi^2/\pi(G)`$, total weight at most one by stationary flow. Since $\lambda^m\le y/(y+m)$ at $y=1/(1-\lambda)$, Jensen with unused weight at $y=0$ bounds the sum by

$$
 \frac{\pi(A')}{\pi(A')+m\pi(G)} .
$$

It follows that $\pi(G)\le \ell\epsilon/[m(1-\ell\epsilon)]$. This gives the additional coefficient 1 by the same entropy argument.

## 3 · A reversible lattice that reaches the leading cost

Here is a design needing no timed switch. Two integer counters $x,y$ move up and down. Their sum $d=x+y$ tracks consumption of the blank. Their difference $z=x-y$ records which direction is faster. Fix $L=\log(5/\epsilon)$, take $h=L^{-1/4}$ and put $s=\delta/2$. Initially both counters are zero. For label $b=\pm1$ their four unrestricted jump rates are

$$
 q_b(x\to x\pm1)=e^{bs}e^{\pm h/2},\qquad
 q_b(y\to y\pm1)=e^{-bs}e^{\pm h/2}.
$$

On interior states these rates obey detailed balance with weights $e^{hd}$, independently of $b$. The log ratio of corresponding rates between the two laws is $\pm\delta$. The total jump rate is $\Lambda=4\cosh s\cosh(h/2)$.

Define

```math
 t=\min\{h/2,\mathrm{arsinh}(\cosh s\,\sinh(h/2))-h/2\},\quad
 u=\mathrm{artanh}[\tanh s\,\tanh(h/2+t)].
```

Both are positive. In the unrestricted walk $e^{W_b}$ with $W_b=td-buz$ is a nonnegative supermartingale from the origin. For $b=+1$, its generator divided by the exponential and by two is

$$
 e^s\cosh(h/2+t-u)+e^{-s}\cosh(h/2+t+u)-2\cosh s\cosh(h/2)\le0 .
$$

Indeed the first two terms sum to $2\sqrt{\cosh^2 s+\sinh^2(h/2+t)}$. The other label interchanges counters. The independent Poisson increments give the supermartingale property and allow stopping at the first event or the finite deadline, whichever comes first.

### The finite device

Reflect at $x,y\ge -M$ with $M=\lceil L/h\rceil$ by removing attempts beyond the two walls. The active states satisfy $`td+u|z|<L`$. Each neighbouring state beyond this frontier is a terminal state. Keep the component of the origin with all its terminal neighbours and omit terminal-to-terminal edges. This graph is finite since $`d<L/t`$ inside and both coordinates are bounded below. All active states are blank. A terminal state has label given by the sign of $z$, with ties assigned arbitrarily to one fixed label.

Set

```math
 T=\frac{L+hL/(2t)}{4\cosh s\,(\cosh(h/2)-1)},\qquad H=RT.
```

Keep all outgoing interior rates along retained edges, including jumps into a terminal state. At each terminal state multiply its equilibrium weight by $e^{B(d)}$, where

```math
 B(d)=\log(1+\Lambda(T+H))+\max(0,\,2L+t+u-2td).
```

Reduce all rates from that state back to active neighbours by the common factor $e^{-B(d)}$. The generator remains reversible with a common equilibrium. The per-edge log contrast is unchanged and the exit rate never exceeds $\Lambda$. No terminal state is absorbing. These fixed depth-dependent barriers allocate extra protection to records reached early.

### Error budget

Couple to the unrestricted walk until the first wall visit, first terminal hit or $T$. Four bounds suffice.

1. The probability of hitting either lower wall before stopping is at most $2e^{-hM}\le2e^{-L}$ by the two exponential martingales $e^{-hx}$ and $e^{-hy}$.
2. Failure to hit a wall or the frontier by $T$ requires $`d(T)<L/t`$ for the unrestricted walk. The mean of $e^{-hd(T)/2}$ equals $\exp[-4T\cosh s(\cosh(h/2)-1)]$ by the jump rates, giving probability at most $e^{-L}$.
3. A wrong terminal hit has $W_b\ge L$. The stopped supermartingale thus gives probability at most $e^{-L}$.
4. A correct terminal hit has $td+u|z|\le L+t+u$ by the one-step overshoot bound. Hence $W_b\ge2td-L-t-u$. The conditional probability of any exit after that hit through time $T+H$ is at most $\Lambda(T+H)e^{-B(d)}\le e^{W_b-L}$. Average over correct hits with the stopped supermartingale. The contribution is at most $e^{-L}$.

Together these give total failure at most $5e^{-L}=\epsilon$. The last step prices a memory failure against how surprising the observed trajectory would be under the other kinetics. A union bound charging the same severe barrier at every terminal would waste free energy.

### Price

The blank at the origin has weight one, hence $F$ is the log of the sum of all unnormalized weights. There are $O_\delta((L/h)^2)$ states since $t/h\to\min(1/2,\kappa)$ by $(\cosh s-1)/2=\kappa$ and $u=O_\delta(h)$. Also $\log(1+\Lambda(T+H))=\log R+O_\delta(\log L)$ because $T$ grows polynomially in $L$. At a terminal state $d\le L/t+1$ and the lower-wall bound gives $d\ge -2M$. The contribution beyond the common holding barrier is

```math
 hd+\max(0,2L+t+u-2td)=\max(hd,\,2L+t+u+(h-2t)d).
```

Since $2t\le h$, this maximum occurs at the largest allowed depth and is bounded by $hL/t+O_\delta(h)$. The same bound covers all active weights. As $t/h\to\min(1/2,\kappa)$ this proves

$$
 F\le\log R+\max(2,1/\kappa)L+o_\delta(L),
$$

which closes (1) for the stated range.

### Sharper construction for large contrasts

For $\kappa>1/2$ drop the cap $h/2$ in the definition of $t$, so $t/h\to\kappa$. Recompute $u$, the frontier, deadline and holding interval using this $t$. The exponential $e^{W_b}$ is now a martingale by the same generator calculation with equality. Put $\alpha=h/(2t)$, which lies in $(0,1)$ for sufficiently small $\epsilon$. Replace the terminal barrier by

```math
 B(d)=\log(1+\Lambda(T+H))
 +\max\{0,(1+\alpha)L+\alpha(t+u-2td)\}.
```

The first three error estimates are unchanged. On a correct hit the conditional exit probability is at most $e^{-L+\alpha W_b}$ because $W_b\ge2td-L-t-u$. At the stopped time $\mathbb E e^{\alpha W_b}\le1$ by concavity of the power $\alpha$ applied to the stopped exponential. This gives the same fourth error bound. The terminal log weight beyond the common holding barrier is now

```math
 \max\{hd,\,(1+\alpha)L+\alpha(t+u)\}
 \le (1+\alpha)L+O_\delta(h),
```

using $2\alpha t=h$ and $hd\le 2\alpha L+h$. This also bounds the active log weights. Hence the upper coefficient becomes $1+1/(2\kappa)$. It approaches the single-label holding coefficient 1 as contrast grows. The [finite script](thermal.py) tests the original capped design. This refinement is analytical.

## 4 · What the thermal hypothesis buys

The prepared origin and the cost of departing from equilibrium matter even with unlimited state space in the family. The inequality in section 2 applies before any detailed implementation of the counters, including one with a separate internal clock or many hidden registers, provided their joint generator obeys the contrast ceiling and detailed balance at a shared equilibrium. A change in connectivity, a hidden driven reservoir, an equilibrium distribution depending on the unknown answer, or a measured trajectory supplied by another device changes the problem.

The construction makes a robust choice between two labels with no timed operation after launch. The labels collect many possible counter states. If distinct output digits are needed, attach a blank, plus or minus digit deterministically to the corresponding state. Every active-to-terminal transition then changes both a counter and the digit and its reverse restores both. This is a relabeling of the allowed configurations. It assumes such joint transitions are available. Locality in a material substrate, finite measurement resolution of digits, the origin of the initial preparation and a microscopic justification for the bath remain open. This is a classical counterpoint to the quantum models, with no inference that detailed balance follows from the bounded-observer premises.

A direct falsification test inside this model class is to measure the entire generator and the blank distribution, check reversibility, common equilibrium and the maximum log conductance ratio, then compare the fraction of uninterrupted correct trajectories over increasing holding windows. At fixed contrast in the sharp range, a sequence with errors tending to zero beneath the asymptotic free-energy bound by a fixed proportional margin would contradict at least one step or assumption. A successful trial with one finite device does not certify an asymptotic optimum.

[The numerical replay](thermal.py) enumerates a finite counter graph, verifies detailed balance for each law, evaluates deadline probabilities and uninterrupted survival by matrix exponentials and checks the tangent estimate ingredients. Its finite checks support the construction. The asymptotic claim rests on the mathematical argument.
