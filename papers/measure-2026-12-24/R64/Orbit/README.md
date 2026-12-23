# The center returns. Does the spread return too?

**R64 · Independent orbit test**  
[Construction](../Return.md) · [Calibration](../Cycle/results.txt) · [Code](check.py) · [Transcript](results.txt)

Keep the three reference paths and their actions exactly as designed. Remove just the adjustment to the material energy's second derivatives. All three centers still return. **Their linearized spreads now differ even at zero winding.** We prove this for the stated profiles, then test the full nonlinear Hamiltonian numerically.

## 1. Three settings

Use [Return §§2–5](../Return.md). Keep $C_j^0,C_j^1$ fixed and vary only the Hessian.

| Setting | Shape Hessian of the flat radicand on the path |
|---|---|
| Full | Equation (4) of Return, including the longitudinal adjustment |
| Isotropic | $A_\epsilon I$, cancelling just the nonuniform part of the winding response |
| None | $`\nabla_x^2 U_\epsilon(V,x_*)`$, with $C_j^2=0$ |

The last two settings coincide at zero strength. The Hessian of the **square-root generator** has another term, a negative outer product of first derivatives. Even an isotropic radicand can give a different response along the direction the memory is moving.

## 2. Proof of unequal spreads without compensation

Set $K=\beta=\epsilon=0$. Use reference time $\tau$, duration $T<0.4$, $D=V(M+LF)\in[1,2]$ and $a_0=3VLF\in[0,3/16]$. Let $L_0$ be the transverse fundamental matrix for $\ddot y+a_0y=0$, starting at identity. The longitudinal fundamental matrix $L_1$ with the adjustment omitted acquires the Hamiltonian Hessian term $-rr^\top/(2D)$ where $r=(-d,v)$, $v=|n_j|\dot z$, $d=\dot v$. Hence

```math
 M_1=L_0^{-1}L_1,\qquad
 \dot M_1=-J_2\ell\ell^\top M_1,\qquad
 J_2=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
 \ell=L_0^\top r/\sqrt{2D}.
```

Here $L_0^{-1}J_2=J_2L_0^\top$. Equal final covariances for these two modes with isotropic input would imply $M_1(T)$ orthogonal. Its determinant is one, so its off-diagonal entries would sum to zero.

Write the columns of $L_0$ as $(f,\dot f)$ and $(g,\dot g)$. Until a first zero, concavity and integration give
$$
 1-b\le f\le1,\quad |\dot f|\le(3/16)T,\quad
 0\le g\le T,\quad 1-b\le\dot g\le1,\qquad b=(3/16)T^2/2.
$$
The positive lower bounds exclude such a zero after launch. Since $v$ vanishes at each end, Cauchy–Schwarz integrated from the nearer endpoint gives $`\|v\|_2\le (T/2)\|d\|_2`$. Put $`I=\int d^2\,d\tau>0`$. Triangle inequalities with $1\le D\le2$ imply

```math
 \tfrac{1-2b}2\sqrt I\le\|\ell_1\|_2\le
 \tfrac{1+b}{\sqrt2}\sqrt I,\qquad
 \|\ell_2\|_2\le\tfrac{3T}{2\sqrt2}\sqrt I.
```

Thus $\int(\ell_1^2-\ell_2^2)>0.055 I$ and $U=\int|\ell|^2<0.70 I$ in measure $d\tau$.

To bound $I$, let $w=s(1-s)$. Then $H_s=w^4$ has $|H_{s,V}|\le1/16$ and $|H_{s,VV}|\le1/8$ since its second derivative is $12w^2(1-4w)-8w^3$ and $w^2(1-4w)\le1/108$. Hence $|z_{VV}|\le1/4$, $|z_V|\le1/16+1/256$. We have $R_0^2=3V^3(M+LF)\le24$ and $`0<(R_0^2)_V\le36`$. With $|n_j|<0.045$ from the calibrated tilt,

```math
 |d|=|n_j|\,|R_0^2 z_{VV}+(R_0^2)_V z_V/2|<0.325,\qquad I<0.043 .
```

Iterating the matrix integral equation gives

```math
 M_1(T)=I_2-J_2\int\ell\ell^\top d\tau+\mathcal E,
 \qquad 2\|\mathcal E\|\le e^U U^2<0.022 I .
```

Indeed the term of order $k$ has operator norm at most $U^k/k!$ by integration over ordered times. The off-diagonal sum exceeds $(0.055-0.022)I>0$. This rules out equal longitudinal and transverse covariances. The branch covariance in the shape sector depends on direction through the projector $n_j n_j^\top/|n_j|^2$ multiplying this nonzero difference. Cyclic permutation rotates those projectors by $120^\circ$ in the trace-free plane, so the branches differ. The scalar mode decouples here. The script checks the margins using fractions.

## 3. Independent evolution

Run **python -B check.py** with NumPy and SciPy. The replay used NumPy 2.3.5 and SciPy 1.17.0. The ODE results are floating-point diagnostics.

Gauss–Legendre quadrature and scalar root finding reproduce the bias center, tilt and gain. Zero tilt would leave the adjacent leading angles unequal by about $`6.51\,10^{-5}`$ radians at this gain. The prescribed path supplies only the material parameters. At each volume the code evaluates the full exponential winding energies, local polynomial material potential and derivatives at the evolving point. We omit distant cutoffs. At the sampled volumes each simulated shape is within $10^{-4}$ of its design.

In the orthonormal basis $(1,-1,0)/\sqrt2$, $(1,1,-2)/\sqrt6$ we evolve the six canonical variables, proper time, action and the full fundamental matrix $F_j$ starting at identity. With $D_j$ the actual radicand and $J$ the canonical symplectic matrix,
$$
 \frac{dF_j}{dV}=\frac{J}{V\sqrt{3D_j}}
 \left[D_j''-\frac{D_j'D_j'^\top}{2D_j}\right]F_j .
$$
Only $dm/dV$ in the material prescription uses a complex step. All phase-space derivatives are explicit. DOP853 uses relative tolerance $`2\,10^{-13}`$ and absolute tolerance $`2\,10^{-15}`$. We check the flat states at 41 volumes, compare elapsed time with quadrature and test equality of actions. The maximum entry residual of $F_j^\top J F_j-J$ stays below $`2\,10^{-12}`$. Centered perturbations of the launch along one six-dimensional direction agree with the integrated derivative to $`2\,10^{-10}`$ at zero and $1/8$ strength. Halving the maximum integration step at $1/8$ changes the matrix differences by less than $`2\,10^{-12}`$.

For isotropic input the linearized spread is proportional to $F_jF_j^\top$. These are Frobenius differences between levels $-1$ and $0$ at $K=\beta=0$.

| Strength | Setting | Map difference | Spread matrix difference |
|---|---|---:|---:|
| 0 | Full | $`<2\,10^{-12}`$ | $`<2\,10^{-12}`$ |
| 0 | Isotropic or none | $`1.191\,10^{-5}`$ | $`1.867\,10^{-5}`$ |
| 1/128 | Full | $`1.354\,10^{-8}`$ | $`1.969\,10^{-8}`$ |
| 1/64 | Full | $`2.707\,10^{-8}`$ | $`3.937\,10^{-8}`$ |
| 1/8 | Full | $`2.111\,10^{-7}`$ | $`3.053\,10^{-7}`$ |

The compensated differences approximately double from $1/128$ to $1/64$, consistent with a first-order correlation.

## 4. Beyond the flat reference

The last block runs $`K,\beta\in\{-1,0,1\}`$. Each classical carrier is evaluated at the reference position $`q_*`$, where $q=(x,\sigma)$. At $\epsilon=1/8$, $K=1$, $\beta=0$, the raw action difference divided by $h$ for levels $1$ and $0$ is about $2.39$ radians. Including the endpoint momentum contribution gives $1.99$ radians.

To limit numerical cancellation set $`\delta q=q-q_*`$ and similarly for momentum. Integrate $`S-S_*-p_*\cdot\delta q`$, where $S$ is classical action. Its volume derivative is

```math
 \delta p\cdot\delta q_V+
 \frac{(\sqrt{D_j}-\sqrt{D_*})^2-N}{R_\epsilon},\quad
 N=D_j-D_*-D_*'\cdot(\delta q,\delta p).
```

Here $`D_*'`$ is the phase-space derivative of the flat unbiased radicand on its trajectory. This follows by Hamilton's equations and rationalizing the square roots. The code evaluates $N$ from quadratic terms, exponential remainders, curvature and bias. It checks the integral against direct action subtraction, then subtracts $\delta p\cdot\delta q$ to evaluate the carrier at $`q_*`$. The largest sampled angle departures from $2\pi K j/3$ shrink by about four each time the strength halves. This diagnostic omits the Gaussian prefactors, packet overlap and exact quantum evolution. It supplies no finite quantum success estimate.
