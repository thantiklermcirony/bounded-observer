# Reading a matrix from one-tick events

**R466 · Daniel John Murray · [Theorem](Main.md) · [Proof](Boundary.md)**

## What happens on a single launch

Use the [incidence and true winding controls](../Draft-R465/Register.md). For clarity the generator has off-diagonal blocks $`C,C^*`$ where

```math
 (Cf)_{x,a}=B_a(f_x-f_{x+v_a}).
```

Here the letter $C$ denotes the incidence map locally. The cone in [the boundary proof](Boundary.md) is a separate object. At momentum $k$ prepare the normalized vertex wave $N^{-3/2}e^{ik\cdot x}u$ with real unit polarization $u$. A link from $x$ acquires phase $e^{iNk\cdot\lfloor(x+v_a)/N\rfloor}$ on its shifted term. The physical twist is **$Nk$**. The matching spatial phase of the launch matters.

In this invariant subspace the incidence has rows $(1-e^{ik\cdot v_a})B_a$ and its squared vertex frequency matrix is
$$
 M(k)=\sum_a 4\sin^2(k\cdot v_a/2)A_a.
$$
The odd terms of the exponential of $-i$ times the generator give edge amplitude equal to $-i$ times the incidence applied to $W(k)u$, where $`W(k)=\mathrm{sinc}\,\sqrt{M(k)}`$, with $`\mathrm{sinc}\,x=\sin x/x`$ and value one at zero. Thus the event of being anywhere on an edge after one tick has probability
$$
 u^\mathsf{T}P(k)u,\qquad P(k)=\sin^2\sqrt{M(k)}.
$$
This uses independent resets. The total edge detector can ignore the port name. [Full-device calculation](wave.py) · [Transcript](wave.txt)

For any real $x$, the bound $|x-\sin x|\le |x|^3/6$ gives
$$
 0\le x^2-\sin^2x\le x^4/3 .
$$
Consequently $0\preceq P(hw)\preceq M(hw)\preceq h^2Q(w)$ and $P(hw)/h^2\to Q(w)$. The inequalities remain valid through frequency aliases. They do not guarantee that an arbitrary single setting is informative.

## Recovering the missing directions together

An upper bound on each diagonal direction alone does not control the signs of the cross terms. Use the product tent

```math
 K(x)=\prod_{r=1}^3 (1-|x_r|)_+,\qquad
 (T_h)_{ij}=\frac{1}{2h^2}\int M(hx)\,d(\partial_i\partial_j K)(x).
```

Each of the nine entries is a $d$ by $d$ block. For a single tent its first derivative is $+1$ on $(-1,0)$ and $-1$ on $(0,1)$. Its second derivative is the three point masses with weights $1,-2,1$ at $-1,0,1$. In three dimensions take the product of the respective distributions including untouched tent factors. Every resulting signed measure has total variation four and support in the unit cube $[-1,1]^3$.

Integrating by parts twice sends the derivatives to the cosine. The transform of the one-dimensional tent, a convolution of two unit-width boxes, is $\mathrm{sinc}^2(z/2)$. Hence
$$
 T_h=\sum_a b_h(v_a)v_av_a^\mathsf{T}\otimes A_a,\qquad
 b_h(v)=\prod_r\mathrm{sinc}^2(hv_r/2).
$$
The weights lie in $[0,1]$. Halving $h$ increases them weakly by the sine double-angle identity. Both $T_h$ and $T-T_h$ belong to the positive product cone of the main theorem and $T_h\to T$. No monotonicity of the directly observed sine-squared probabilities is assumed.

## A finite confidence ball

Take $h=2\pi/2^n$. Round quadrature locations within Euclidean distance $\eta$ to a finite dyadic mesh in the cube. Separate the pieces at zero and retain the atoms. Use the exact signed mass of each cell. For $x,y$ in the cube,

```math
 \|M(hx)\|\le3Bh^2,\qquad
 \|M(hx)-M(hy)\|\le 2\sqrt3 Bh^2 |x-y|.
```

The second inequality follows by differentiating each cosine along the segment and using $|\sin z|\le |z|$. Rounding the integral of $M$ therefore costs at most $4\sqrt3 B\eta$ per block. At the rounded nodes replacing $M$ with $P$ costs at most $6B^2h^2$ per block by the one-tick spectral inequality. This order avoids assuming an operator Lipschitz estimate for $P$.

At each node use basis states and normalized pair sums. With all scalar probabilities within $a$ of their means, the reconstructed off-diagonals have error at most $2a$ by subtracting half the two diagonal estimates. The operator error is at most $2da$ by the maximum absolute row sum. For $J$ scalar settings at this stage, $\lceil\log(2J/\alpha_n)/(2a^2)\rceil$ fresh shots per setting suffice by the bounded Bernoulli tail inequality. Combining the blocks gives a symmetric estimate $Y_n$ with

```math
 \|Y_n-T_h\|_{\mathrm{op}}\le\rho_n
 =3\left(4\sqrt3 B\eta+6B^2 h^2+4da/h^2\right).
```

Use $\eta=2^{-n}$, $a=h^2 2^{-n}$, $\alpha_n=\alpha 2^{-n}$ for $n\ge1$, for example. Account for any rounding in the reported matrix by enlarging the radius by a known vanishing tolerance. Stored settings are exact dyadic fractions of a turn in the ideal model.

All balls cover their targets together with probability at least $1-\alpha$. Even on the remaining events only finitely many stage failures occur almost surely since the sum of the tail probabilities tends to zero. This proves both soundness at a data-dependent stopping time and eventual convergence, by imagining the fresh measurements continued past the first successful test.

[Quadrature test](tent.py) · [Results](tent.txt). The replay fixes the grid and uses exact population probabilities up to floating-point error. Its conservative upper bound does not vanish with a fixed grid. The proof refines the grid.
