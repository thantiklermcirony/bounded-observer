# A finite test with one bare input and no choice of spectral branch

**Daniel John Murray · The Bounded Observer · R189 · Inclusive response**

[Guide](README.md) · [Notation](Budget.md) · [Density version](Density.md) · [Verification](budget.py)

The ideal coherence reading requires a special state. Can the two descriptions disagree on the **total fraction** of one simple launch in a narrow energy window, summing over all lines and hidden channels? Yes. This calculation allows arbitrary spectral multiplicity, including a continuum.

| Supplied experiment | Mean probability in window |
|---|---:|
| Ring constraint | Exactly 0.2 |
| Density constraint with the specified envelope | Above 0.19 |
| Any fixed positive clock below the stated budget, with the same loading | Below 0.082 |

These numbers concern spectral measurements in model Hilbert spaces. They are not event frequencies from a physical detector.

## 1. Protocol

Use [the two labels](Budget.md). Draw $j$ uniformly from 0 through 63 and set $t_j=j/128$. Keep the same self-adjoint $h\ge0$, unitary $U$ and unit vector $w$ throughout. Launch $v=(0,w)$. Ask whether the spectral value lies within $\epsilon=1/4096$ of zero for $C_{t_j}$ or of $E$ for $H_{t_j}$. Count every launch, including failures. The input has no superposition between labels. On the ring it has definite momentum. No eigenvalue needs to be followed as settings vary.

The ring launch lives in the invariant pair of modes $(Uw,0),(0,w)$. The matrix there is $(-5/2+t_j)Q$. Its zero eigenvector is $\Psi$ and its other eigenvalue is at most $-2$. The launch has squared overlap $1/5$ with $\Psi$. No other sector contributes.

## 2. Why a hidden spectrum cannot fill the window

The argument needs only the second column of $H_t-E$. For $b_t=1-2t/5$, this column is $(b_t U, h-3/4+4t/5)^{\mathsf T}$. Define

$$
 \phi=(h+5/4)^{-1}w,\qquad
 \chi=(U\phi,-2\phi)/\sqrt5,\qquad
 (H_t-E)(0,\phi)=v+\sqrt5 b_t\chi .
$$

Here $`\|\chi\|=\|\phi\|\le4/5`$, $Q\chi=\chi$. Let $\Pi_j$ be the positive comparison's window projection. Set $`u_j=\Pi_j v/\|\Pi_j v\|`$ when defined, zero otherwise. All $u_j$ have residual at most $\epsilon$. Taking matrix elements in the last display gives

```math
 \|\Pi_j v\|\le(4/5)\epsilon+\sqrt5|\langle Qu_j,\chi\rangle|. \tag{1}
```

Subtract the residual equations in a cross matrix element for two distinct settings. The same $h$ cancels. Because $Q$ is a projection,

$$
 |\langle Qu_i,Qu_j\rangle|\le\frac{2\epsilon}{|t_i-t_j|}
 =\frac{1}{16|i-j|}.
$$

The Gram matrix of these 64 vectors has diagonal at most one. Every absolute row sum is at most $1+2H_{63}/16<13/8$, where $H_{63}=\sum_{r=1}^{63}1/r<5$ by direct rational addition. Its operator norm is bounded by that row sum, for instance by applying $2|z_i z_j|\le |z_i|^2+|z_j|^2$ in the quadratic form. Therefore

```math
 \sum_j|\langle Qu_j,\chi\rangle|^2\le(13/8)\|\chi\|^2 .
```

Indeed the synthesis matrix sending coordinate $j$ to $Qu_j$ and its adjoint have the same norm. Taking the root mean square of (1) and using the triangle inequality gives

```math
 \boxed{\quad\frac1{64}\sum_j\|\Pi_j v\|^2
 \le\frac{16}{25}\left(\frac1{4096}+\sqrt{\frac{65}{512}}\right)^2
 <0.082.\quad} \tag{2}
```

This is a finite inequality. It uses neither perturbation theory nor a gap around an unknown eigenvalue. Mixed clock preparations follow by linearity with a fixed mixture. For an energy cap below $E$ shift $h$ upwards by the shortfall to compare the same windows.

## 3. Robustness and failure modes

For $n$ equally spaced settings with step $d$, replace $13/8$ by $1+4\epsilon H_{n-1}/d$ and $64$ by $n$ in the derivation. For a setting-dependent bounded perturbation of operator norm at most $\eta$, use the nominal equations with residual $\epsilon+\eta$ in both steps. The input must still be common. A total variation read error per model below 0.05 leaves the stated ideal intervals disjoint, since $0.19-0.082>0.10$. Resolution, calibration and counting errors must be combined, not each assigned the full margin.

For independent binary trials at independently redrawn settings with ideal reads, threshold 0.136 is at least 0.054 from both model ranges. The bounded Bernoulli tail inequality gives per-side error at most $\exp(-2n_{\rm runs}\cdot0.054^2)$, below 0.003 for 1,000 runs. To see the inequality, the log moment generating function of a centered Bernoulli variable has value and derivative zero at zero and second derivative equal to a tilted Bernoulli variance at most $1/4$. Bound it by $s^2/8$, multiply independent moment bounds and optimize the exponential tail estimate. This is a planning calculation conditional on independent resets. It supplies no observations.

At the larger budget 5 in [Budget](Budget.md), the positive clock copies the whole two-mode block, giving exactly 0.2 at every setting. Retuning $h$ with $j$ invalidates the Gram estimate. Changing $U$ or preparing different hidden states can also invalidate it. A poor spectral filter need not preserve (2). Conversely at $t=5/2$ the off-diagonal coupling disappears and the test reduces to comparing an energy of 5 against a budget of $15/4$. Our 64 settings avoid that easy distinction. All individual matter eigenvalues fit.

## 4. What this removes and what it leaves

Summing all spectral weight removes reliance on a chosen line, a preset relative phase between labels, and rejection of inconvenient outcomes. It does **not** turn a kinematic spectral projection into a physical observable of an exactly constrained universe. Within such a universe the constraint is already zero on physical states. A device implementing this response must explain how a launch and a calibrated energy filter are encoded relationally. [A different reflective model](Constraint.md) addresses an internal record directly, with a different comparison class. Conflating the two experiments would assume the central missing step.
