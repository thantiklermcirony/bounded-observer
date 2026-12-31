# Progress when nobody fixes a finishing time

**R524 · A bound on a stopped record**  
[Fixed-length histories](Histories.md) · [Cost of a completed cycle](Cycle.md) · [Calculation](stopped.py) · [Output](stopped.txt)

The directed-run test counts a fixed number of readings. A physical observer might instead stop when a register is full, an answer appears or a failure occurs. Can a finite controller reach an answer reliably using few transitions if it has little initial information and nothing that carries a direction?

## The record and the reference

Record a finite-state trajectory through the last event, counting the transitions actually made. The stop may depend on the history. Include failed runs. Assume finite positive expected count $F$. Denote the initial and final laws by $\mu,\beta$ and the expected number of directed crossings $x\to y$ by $M_{xy}$. Write $w_x=\sum_y M_{xy}$. Conservation along each trajectory gives

$$
\sum_y(M_{xy}-M_{yx})=\mu_x-\beta_x .
$$

Choose a reference transition matrix $Q$ with strictly positive stationary law $\pi$ and physical reversal $\theta$ as in [Arrow.md](Arrow.md). Require absolute continuity on used edges, or take the resulting divergence to be infinite. The actual controller can differ from $Q$. All logarithms below are natural. Let $\bar z_x=(z_x+z_{\theta x})/2$ and define the following three quantities.

$$
K=\sum_{xy} M_{xy}\log\frac{M_{xy}}{w_xQ_{xy}},
\qquad J=\sum_x w_x\log\frac{w_x}{\bar w_x},
\qquad D=D(\bar\mu\Vert\pi).
$$

Zero-weight contributions are zero. $K$ measures aggregate routing differences from the reference. In particular $K=0$ if each next transition, conditional on taking it, uses $Q$ on every history. $J$ measures how unevenly the apparatus occupies states interchanged by reversal, counting repeated visits. It lies between 0 and $F\log2$ and vanishes for a reversal fixing every state. It is not energy spent each time the direction is reused. $D$ measures the initial imbalance after averaging over reversal. All three depend on which variables have been included.

Choose a pointer $h$ invariant under $\theta$ that changes by at most one per allowed transition. Its net average progress is $L=\sum_x(\beta_x-\mu_x)h_x$, taken nonnegative by a sign choice. No ambient spatial metric is used. If the pointer starts at zero, remains nonnegative and shows at least $B$ on success of probability $p$, then $L\ge pB$. An event counted as one that actually performs many pointer updates would change this premise.

## The inequality

For every $\lambda>0$, put $A=(1+\lambda)F$, $d=L/A$, and $b=D+\log(1+1/\lambda)$. For $0\le z<1$ put
$\psi(z)=((1+z)\log(1+z)+(1-z)\log(1-z))/2$, extended as an even function. For $`0<s<1`$,

$$
A[\psi(d)-\psi((1-2s)d)]\ \le\ K+J+s b .
$$

Two useful consequences are

$$
L^2 \le \frac{A}{2}\big(\sqrt{K+J}+\sqrt{K+J+b}\big)^2,
\qquad
K=J=0\ \Rightarrow\ 2L\mathrm{artanh}(L/A)\le b .
$$

Thus with ordinary detailed balance, unaltered routing and a launch whose relative entropy stays bounded, a reliable displacement of order $B$ costs at least order $B^2$ transitions. Take $\lambda=1$ to see this directly. A constant-speed reversible device can evade the conclusion by carrying a direction. So can a steep initial imbalance, an altered controller or a hidden bypass. The bound says where to look. It need not identify which explanation is physically realized.

## Proof

For arrays of equal total mass use the unnormalized divergence $\sum a\log(a/b)$. Add a mathematical reference flow to avoid assigning infinite cost simply because a terminal state never emits another transition. Set

$$
X_{xy}=M_{xy}+\lambda F\pi_xQ_{xy},
\quad Y_{xy}=X_{\theta y,\theta x},
\quad Z_{xy}=(\bar w_x+\lambda F\pi_x)Q_{xy}.
$$

All have mass $A$. The extra flow has no effect on net progress. The log-sum inequality gives

$$
D(X\Vert Z)\le D(M\Vert \bar w Q)=K+J.
$$

For the reversed flow, the self-entropy sums cancel by permutation and the reference balance identity gives

$$
D(Y\Vert Z)-D(X\Vert Z)
=\sum_x(\mu_x-\beta_x)\log\frac{\bar w_x+\lambda F\pi_x}{\pi_x}
\le D+\log(1+1/\lambda).
$$

To check the last inequality, divide the numerator by $A$ inside the log, which changes nothing since the signed mass sums to zero. The resulting density against $\pi$ is even under reversal and at least $\lambda/(1+\lambda)$. Average the initial term against $\bar\mu$ and apply nonnegativity of relative entropy to the normalized numerator. Bound the terminal term by the log of the density floor.

Normalize all three arrays by $A$. On an edge produce a binary result with chance $(1+h_y-h_x)/2$ of the first outcome. This is a legitimate stochastic map by the step bound. Under $X,Y$ the means are $(1+d)/2,(1-d)/2$. Applying log-sum to the two divergences and then minimizing their weighted sum over the binary probability under $Z$ gives the displayed inequality. The minimum is at the weighted average. Direct expansion yields the difference of $\psi$ terms.

Since $\psi''(z)=1/(1-z^2)\ge1$ and $\psi'(0)=0$, the difference of $\psi$ terms is at least $2s(1-s)d^2$. Minimize the resulting bound over $s$ to get the square-root form, using a limit if $K+J=0$. In that case divide the original inequality by $s$ and send it to zero to get the inverse hyperbolic tangent form.

## Two checks on the order of growth

An ordinary symmetric walk on a path of length $B$, with a fair stay or right move at zero, takes exactly $B(B+1)$ steps on average to hit the far end from zero. This follows by solving the difference equation with a reflecting start. A point start has a logarithmic preparation charge against the uniform reference. For a constant-charge example use the uniform distribution over the first quarter, and choose $h$ zero throughout that quarter, followed by unit increments. Its launch divergence stays bounded by $\log4$ when the initial segment has at least a quarter of the states, the displacement grows linearly and the mean passage is still quadratic.

For a contrasting device take a directed cycle of $2B$ phases with reversal $i\mapsto-i$ and $h_i=\min(i,2B-i)$. Start at zero and stop on reaching $B$. Then $F=L=B$, $K=0$, $D=\log(2B)$ and $J=(B-1)\log2$. Omitting $J$ would predict an impossible restriction on this device. Taking $s=1/2$ and $\lambda=1/B$ in the full bound shows more. For ballistic $F=L=B$ and $D=O(\log B)$ one needs $K+J\ge B\log2-O(\log B)$ since $\psi(1-\epsilon)=\log2-O(\epsilon\log(1/\epsilon))$. The cycle attains the leading coefficient. The cost here is the counted asymmetry of repeated occupancy. The machine only needs the initial phase selection once.

A different clock with one-way rates could exhibit the same pointer path. An apparent directed record alone cannot distinguish the two. An observer needs a test of the hidden direction, the start distribution or the reverse transitions. The rates in [Bias.md](Bias.md) provide examples of how a nominal speed control can change those assumptions.

## Context

Counting visits until a stopping time is classical. See [Aldous and Fill on hitting and occupation times](https://www.stat.berkeley.edu/~aldous/RWG/Book_Ralph/Ch2.S2.html). The relationship of activity, graph transport and dissipation has established roots in work by [Dechant](https://arxiv.org/abs/2110.01141) and [Shiraishi](https://arxiv.org/abs/2310.12714). Additional internal state can accelerate motion in lifted chains, as discussed by [Apers, Ticozzi and Sarlette](https://arxiv.org/abs/1705.08253). Here the accounting uses expected counts up to a stop, a specified time reversal and a padded reversible reference. The extra flow is solely a proof device. No entropy-production interpretation of $K+J$ is necessary.
