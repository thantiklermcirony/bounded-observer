# One counter for a projected displacement

**R465 · Upper bound, part 1 · [Theorem](Main.md) · [Readout](Readout.md)**

## From a marked boundary to a second moment

Work one direction at a time. Take $p$ from $e_i$ or $e_i+e_j$ for $`i<j`$. Add one register $w$ modulo $m$, with $L=Nm$. On vertices and edge origins define
$$
 y(x,w)=p\cdot x+Nw \pmod L,\qquad
 r(x,w)=\mathrm{dist}(y(x,w),L\mathbb Z).
$$
Use representatives $`0\le x_i<N`$. On the enlarged room the shift $T_v$ in the incidence evaluates the field at
$$
 ((x+v)\bmod N,\ w+p\cdot\lfloor(x+v)/N\rfloor\bmod m).
$$
It adds $p\cdot v$ to $y$ modulo $L$. These are commuting permutations and $T_{-v}=T_v^{-1}$. Fourier transforming the extra register gives precisely boundary phases, and each sector is a twisted translation problem on the original room. Thus the band promise applies by the Fourier decomposition. The update is a physical assumption about coupling to a crossing, including multiple crossings within one bond. Adding a counter after the endpoints have been identified would not suffice.

Write $D$ for the generator on this enlarged space. Launch $\psi$ at vertex $(0,0)$ with a unit real internal vector $u$. Let $Y$ multiply the edge sector by $r^2$ and be zero on vertices. Then
$$
 E_L=\langle D\psi,YD\psi\rangle
    =\sum_a \mathrm{dist}(p\cdot v_a,L\mathbb Z)^2 u^\mathsf T A_a u.
$$
For each port the self term at the origin has zero weight. The shifted amplitude is at the unique inverse translate of the origin. If the two coincide the weight is again zero. Different ports are orthogonal. No port needs to be read individually.

The target is $u^\mathsf T Q(p)u$. Folding can only decrease the answer. It changes a term only when $|p\cdot v|>L/2$, so

```math
 0\le u^\mathsf T Q(p)u-E_L
 \le (2/L)^\delta\sum_a |p\cdot v_a|^{2+\delta}t_a
 \le (2/L)^\delta\|p\|^{2+\delta}B .
```

The least multiple of $N$ large enough to give bias below a fixed fraction of the tolerance is $O(\epsilon^{-1/\delta})$. This deduction already identifies the required modulus without recovering individual couplings. The experiment has access to $e^{-iD}$ and must still realize the weighted reading.

## A fourth-moment estimate at every tick

Put $\gamma=\max(0,1-\delta/2)$. The essential estimate, uniform in the number of ports and in $L$, is

```math
 \big\|Y U^n\psi\big\|\le C (1+|n|)^2 L^\gamma
 \qquad(n\in\mathbb Z),\qquad U=e^{-iD}.
```

Here the squared norm weights the fourth power of the measured displacement. Only a folded fourth moment is needed. We prove this estimate on the finite system.

Let $h=2\pi/L$, $Z$ be multiplication by $e^{ihy}$ on both sectors, and $D_\pm=Z^{\pm1} D Z^{\mp1}$. Each shift picks up $e^{\mp ih p\cdot v_a}$ in the lower block under conjugation. In a vertical stack of blocks, the squared operator norm is at most the sum of squared block norms. A self-adjoint off-diagonal block matrix has the norm of its lower block. Hence with $r_a=\mathrm{dist}(p\cdot v_a,L\mathbb Z)$,

```math
 \|D_\pm-D\|\le h\sqrt{\sum_a r_a^2 t_a}\le h\sqrt{2B},
 \quad
 \|D_++D_--2D\|\le h^2\sqrt{\sum_a r_a^4 t_a}\le h^2 C_1 L^\gamma .
```

The first bound uses $`\|p\|^2\le2`$ and nonzero integer steps of norm at least one. For the second use $r_a\le L/2$ on the excess power above $2+\delta$ and $`r_a\le\sqrt2\|v_a\|`$ otherwise. One may take $C_1=2\sqrt B$.

For $F(A)=e^{-inA}$ on Hermitian matrices the first perturbation term in direction $E$ is linear with norm at most $`|n|\|E\|`$. The remainder has norm at most $`n^2\|E\|^2/2`$. This follows by inserting the propagator difference integral twice, keeping the final perturbed factor unitary. Adding the expansions at $D$ for the two directions gives

```math
 \|F(D_+)+F(D_-)-2F(D)\|
 \le h^2(|n|C_1 L^\gamma+2n^2B).
```

Since $Z\psi=\psi$, applying the left side to $\psi$ gives $(Z+Z^{-1}-2I)U^n\psi$. At distance $r$ the magnitude of its multiplier is $4\sin^2(\pi r/L)\ge16r^2/L^2$. Thus the asserted estimate follows with $C=\pi^2(C_1+2B)/4$. It requires no bound on the largest winding. This second difference is a proof device. The measurement needs only the counter and the accessible edge origin.
