# What changes if the spectral range is finite and specified?

**R392 · Daniel John Murray · Written theorem**

[Unconstrained solution](Network.md) · [Checks](network.py) · [Output](network.txt)

Use the rates, calibration, controls and temperature of the network problem. Impose an upper limit $W$ on the **total** energy span, including hidden sectors. We solve the resulting optimization at every finite $n$. We also find a limit on what that constraint buys. A small range can make the rates technically correct yet difficult to observe.

## 1. The least range that can carry the specified rates

For uniform mathematical signs $y$, the exact threshold is

$$
\boxed{W_{\min}=2\sup_{u\ne0}\frac{|u\cdot g|}{\mathbb E|u\cdot y|}.}
$$

Use the positive operators $B_y=2^{-n}\prod_i(I+y_iY_i)$ of [Network](Network.md). They sum to the identity and $`\mathrm{Tr}\,\rho B_y=2^{-n}`$. Define $`e_y=2^n\mathrm{Tr}\,\rho B_y H`$. Each is an energy expectation in a genuine normalized state because $[\rho,B_y]=0$. A common shift gives $0\le e_y\le W$, and $\mathbb E y_i e_y=-g_i$. Conversely every such array is realized by the Pauli factors, a tracial state and the Hamiltonian diagonal in the joint third axes with these entries.

The image of this box of arrays under the linear rate map is compact convex. Its support function at $u$ is $W\mathbb E|u\cdot y|/2$ by taking endpoint energies according to the sign of $u\cdot y$. The separating hyperplane theorem gives the threshold.

## 2. Exact optimum, including at the boundary

Minimize over those same arrays the scalar function
$$
F(e)=\log\mathbb E e^{-\beta e_y}+\beta\mathbb E e_y.
$$
Its Hessian in any direction is $\beta^2$ times the variance of that direction under strictly positive Gibbs weights. Thus the minimizing array is unique up to a common shift.

**Why no extra quantum realization can do better.** For the array obtained from any carrier put $p_y=e^{-\beta e_y}/\mathbb E e^{-\beta e_y}$ and $M=\sum_y p_y B_y$. Then $`\mathrm{Tr}\,\rho M=1`$ and $`\mathrm{Tr}\,\rho(M-I)\log\rho=0`$ by the independent sign flips. Direct expansion gives

```math
C-F(e)=D(\rho M\Vert\tau)+
\mathbb E p_y\log p_y-\mathrm{Tr}\,\rho M\log M .
```

The last difference is nonnegative by the conditional Jensen argument of [Network](Network.md). The diagonal realization attains the lower bound.

Equality again forces all active pairs to be Pauli. Otherwise some joint eigenvalue vector $c$ of the $Y_i$ has $|c_i|<1$ at an active site. Flipping any other subset of its coordinates produces joint eigenvalues still present with positive weight. For any setting of $y_{-i}$ one can thus choose a joint eigenvector that gives this setting positive conditional probability and allows **both** values of $y_i$. Strict Jensen equality would require $p_y$ to agree on that pair. Repeating for every setting makes the rate zero, a contradiction. Then $\rho M=\tau$ forces the visible diagonal Hamiltonian tensored with an identity, plus a thermal spectator as before. Its span must fit in the unused energy range.

**How to compute it.** The feasible set is polyhedral. A minimizing array obeys the normal-cone optimality condition, with some real multipliers $\lambda_i$. For a number $\alpha>0$,
$$
p_y=\mathrm{clip}(1+\lambda\cdot y,\alpha,\alpha e^{\beta W}),
\qquad
\mathbb E p_y=1,\qquad
\mathbb E y_i\log p_y=\beta g_i .
$$
Here clip replaces an out-of-range value by the nearer endpoint. Take $\alpha=e^{-\beta W}/\mathbb E e^{-\beta e_y}$. The derivative of the constrained objective in coordinate $y$, after positive rescaling, is $1+\lambda\cdot y-p_y$. It is zero at an interior energy, nonnegative at zero and nonpositive at $W$. These are precisely the clipping conditions. Conversely they suffice by convexity. Only the energy differences are unique. This formulation includes the boundary, with no strict-feasibility assumption on the rates.

## 3. Equal positive rates at the limit

Set every $g_i=g>0$ and $S=\sum_i y_i$. Symmetry and convexity allow the maximizing direction in section 1 to be taken constant, by averaging over permutations after fixing a positive numerator. Thus
$$
W_{\min}=\frac{2ng}{\mathbb E|S|}
=\frac{2g}{p_n},\qquad
p_n=2^{1-n}\binom{n-1}{\lfloor(n-1)/2\rfloor}.
$$

The identity follows by conditioning the sign of $S$ on the other $n-1$ signs, taking sign zero as zero. Stirling's formula gives $W_{\min}\sim g\sqrt{2\pi n}$. This is far below the energy range of the [unrestricted investment optimum](Scale.md).

At this threshold every nonzero value of $S$ must take the endpoint energy $-W_{\min}\mathrm{sign}(S)/2$ in a centered convention. At ties let $a=\Pr(S=0)$. Permutation symmetry and uniqueness force a common tie energy if $a>0$. Differentiating $F$ in that energy gives
$$
e_0=-\beta^{-1}\log\cosh(\beta W_{\min}/2),\qquad
C_{\min}(W_{\min})=(1-a)\log\cosh(\beta W_{\min}/2).
$$
For odd $n$ there are no ties and the same cost formula holds with $a=0$.

A local rate can contribute to a finite reading only when flipping that site changes the majority or reaches a tie. For odd $n$ the exact directional response is
$$
A_i(t)=p_n\sin(W_{\min}t).
$$
For even $n$ both possible one-vote margins of the other sites have probability $p_n$, so it is
$$
A_i(t)=p_n\left[
\sin((W_{\min}/2+e_0)t)+\sin((W_{\min}/2-e_0)t)\right].
$$

Both derivatives at zero equal $2g$. Yet $\sup_t|A_i(t)|\le2p_n\to0$ at this optimum. The local clock is losing the ability to indicate a direction even if the observer can wait as long as desired. This is a direct reason to demand a [finite response](Ticks.md) instead of relying only on a derivative.
