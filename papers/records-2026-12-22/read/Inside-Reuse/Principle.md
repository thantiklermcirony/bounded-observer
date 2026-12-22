[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Reuse/Principle.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The fastest repeat pulse at fixed energy spread

[First and second returns](../Inside-Returns/TwoTimes.md) · [Memory criterion](../Inside-Returns/Selection.md) · [Numerical checks](../../collection/Inside-Reuse/principle.py) · [Results](../../collection/Inside-Reuse/principle.txt)

Give an apparatus one task. Produce the measured first amplitude, then be ready to run the same pulse again on its own output. Charge the energy uncertainty of both uses. How quickly can it run?

**For a nonzero positive first matrix, every fastest pulse gives the Chebyshev returns.** This includes the [conditional redraw model](../Inside-Returns/Modes.md), where the first matrix is a mixture of projections and the identity. No minimum memory, reciprocal second reading or rule about projecting stationary states is assumed. For a first matrix with equal and opposite eigenvalues the very same optimization can instead select perfect revival after two steps.

This is an optimization theorem. It gives a reason to choose a return law **if** the spread budget is the limiting resource and the apparatus attains the fastest possible reuse. Merely having finite resources leaves alternatives.

## 1. Charge what the pulse acts on

Let $J$ embed a $d$-dimensional port isometrically into a finite apparatus. A piecewise smooth unitary pulse obeys $U(0)=I$, $i\dot U=H(t)U$, $U(\tau)=W$, in units with $\hbar=1$. Repeat the same pulse without resetting the state. Specify only

$$
F_n=J^\dagger W^nJ,\qquad F_1=A=A^\dagger .
$$

Prepare a uniformly mixed port input. Sample either the first or the second use with equal probability, at the same elapsed time within the pulse. With $P=JJ^\dagger$ this gives

```math
\rho(t)=U(t)\frac{P+WPW^\dagger}{2d}U(t)^\dagger,\qquad
L=\int_0^\tau\sqrt{\mathrm{tr}(\rho H^2)-(\mathrm{tr}\,\rho H)^2}\,dt .
```

This ensemble uses only the first image of the port. Its nonzero initial eigenvalues are the nonzero members of $(1\pm a_j)/(2d)$, where $a_j$ are the eigenvalues of $A$, by the Gram matrix of $[J,WJ]$. Its spectrum is fixed across competitors. The variance is taken **after mixing**. It counts differences between the mean energies of the two uses. Adding a scalar to $H$ leaves the cost invariant.

The cost measures the length of a common purification with an untouched reference. For a purified vector, squared speed after subtracting its parallel phase velocity is exactly this variance. This is the [energy-uncertainty geometry of Anandan and Aharonov](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.65.1697). The cost need not equal the speed of the reduced density matrix. It measures neither dissipated heat nor memory erasure.

## 2. The optimum for every Hermitian first matrix

Define $\phi(x)=\arccos^2 x$ on $[-1,1]$ and $f(c)=d^{-1}\sum_j\phi(ca_j)$. Allow sufficient finite apparatus dimension and unrestricted Hamiltonians. Then

$$
\boxed{\displaystyle \min L^2=\min_{-1\le c\le1}f(c).}
$$

If instantaneous spread is capped at $B>0$, the minimum period is $\sqrt{\min f}/B$ when the minimum is positive. The lower bound follows by $L\le B\tau$. A constant Hamiltonian below attains it. Zero cost allows arbitrarily short periods under this spread constraint.

For **every** optimal pulse, let $`\beta=\int_0^\tau\mathrm{tr}(\rho H)\,dt`$. Then $c=\cos\beta$ minimizes $f$ and

```math
\boxed{\displaystyle
F_{n+1}=2c\,e^{-i\beta} F_n A-e^{-2i\beta}F_{n-1},\qquad
F_2=A^2-e^{-2i\beta}(I-A^2).}
```

* If $A\succeq0$ and $A\ne0$, the strictly decreasing $\phi$ forces $c=1$. Thus $F_n=T_n(A)$ for every $n$, including the zero modes. A nonzero positive mode fixes the common phase.
* If $A=\mathrm{diag}(a,-a)$ with $`0<a<1`$, strict convexity and symmetry force $c=0$. Now $F_2=I$ and the port revives exactly. At $a=0.8$ the minimum squared cost is $2.46740$ versus $3.32728$ for the centered opposite-frequency rotations.
* Unequal signs can select intermediate phases. For $A=\mathrm{diag}(0.95,-0.65)$ the minimizer is $c\simeq0.382336$. The two choices of the sign of $\sin\beta$ give conjugate returns. If $A=0$, every $c$ minimizes the cost and even $F_2$ is ambiguous.

### Lower bound and rigidity

Remove the scalar mean by setting $`V(t)=\exp(i\int_0^t\mathrm{tr}(\rho H)\,ds)U(t)`$ and $V=V(\tau)=e^{i\beta}W$. For an orthonormal eigenbasis $e_j$ of $A$ put $x_j=Je_j$. The integrand of $L$ is the Euclidean norm of all speeds $`\|\dot V(t)x_j\|,\|\dot V(t)Vx_j\|`$ divided by $\sqrt{2d}$. The second input differs from the actual first output only by a constant phase.

For one column write $x=x_j$, $q=ca_j=\Re\langle x,Vx\rangle$ and

```math
b_j=1+\Re\langle x,V^2x\rangle-2q^2
=\tfrac12\|(V+V^\dagger-2q)x\|^2.
```

Replace the two velocity terms by those for $u_\pm=(x\pm Vx)/\sqrt{2(1\pm q)}$ with squared weights $1\pm q$. This preserves the sum of squared speeds by the parallelogram identity. A zero-weight term can be omitted, in which case $b_j=0$. Direct expansion gives

$$
\Re\langle u_\pm,V u_\pm\rangle=q\pm\frac{b_j}{2(1\pm q)}=:q_\pm .
$$

Every unit-vector path has length at least the real spherical angle between endpoints. This follows by differentiating the angle to the start and using Cauchy–Schwarz on the tangent plane. Integrating the norm of the vector of weighted speeds dominates the norm of its componentwise integrals. Therefore

$$
L^2\ge\frac1{2d}\sum_j\big[(1+q)\phi(q_+)+(1-q)\phi(q_-)\big]\ge f(c).
$$

The weighted mean of $q_\pm$ is $q$. For $x=\cos\theta$ in the interior,

$$
\phi''(x)=\frac{2(\sin\theta-\theta\cos\theta)}{\sin^3\theta}\ge\frac23.
$$

Indeed $3(\sin\theta-\theta\cos\theta)-\sin^3\theta$ starts at zero with derivative $3\sin\theta(\theta-\sin\theta\cos\theta)\ge0$. By continuity the strong convexity bound extends to the closed interval.

Equality forces every $b_j=0$. Hence $(V+V^\dagger)J=2cJA$. Multiplying by $J^\dagger V^n$ gives the claimed recurrence after restoring the scalar phase. Also $W^\dagger J=2c e^{i\beta}JA-e^{2i\beta}WJ$. Thus the [minimum active dimension](../Inside-Returns/Selection.md) follows even in the signed cases. This derivation uses the two inputs **in the same pulse**. Their sum and difference are mathematical test vectors, with no extra preparations in the cost.

### Attainment

Choose a minimizing $c=\cos\beta$. For each $a_j$ let $\theta_j=\arccos(ca_j)$ and give $x_j$ squared weights

$$
w_{j,\pm}=\tfrac12\left(1\pm\frac{a_j\sin\beta}{\sin\theta_j}\right)
$$

on separate orthogonal eigenvectors of $V$ with phases $e^{\pm i\theta_j}$. These weights are nonnegative because $|a_j|\le1$. When $\sin\theta_j=0$ use one matching phase. The weighted mean is $e^{i\beta}a_j$, so $W=e^{-i\beta}V$ has the given compression. This uses at most $2d$ dimensions, with coordinates chosen to realize the specified port.

Use a constant generator with $\tau H=\beta I+K$ where $K$ has values $\mp\theta_j$ on these phases. Its variance is the same on either use. Thus $`L^2=\mathrm{Var}_{\rho(0)}K\le\mathrm{tr}(\rho(0)K^2)=f(c)`$. The lower bound proves equality. For the positive case this is just a rotation by $\arccos a_j$ in each active plane. No locality or synthesis cost has been imposed. Restrictions on allowed Hamiltonians can raise the optimum.

## 3. How much error can a near-optimal pulse hide?

Use the normalized return discrepancy of [TwoTimes](../Inside-Returns/TwoTimes.md). Define

```math
\delta_\beta=d^{-1}\|(V+V^\dagger)J-2cJA\|_F^2=\frac2d\sum_j b_j,\qquad
\delta_0=d^{-1}\|(W+W^\dagger)J-2JA\|_F^2 .
```

Strong convexity in the preceding angle inequality gives

$$
L^2-f(c)\ge\frac1{12d}\sum_{|q|<1}\frac{b_j^2}{1-q^2}
\ge \frac{\delta_\beta^2}{48}.
$$

**The choice of equal first and second weights is dispensable.** Take any finite distribution over use numbers, where use $k+1$ starts with $W^kJ$. Split it into equally weighted adjacent pairs and any remaining single uses. Let $w$ be the total mass allocated to the pairs. For a pair starting at $k$, replace $x_j$ by $W^kx_j$ in the argument. Its $q,b_j$ are unchanged. Each singleton contributes its own spherical-angle bound with cosine $q$. Use the common mean-energy phase of the entire mixture in all terms. The same integrated speed inequality gives $L^2-f(c)\ge w\delta_\beta^2/48$. The constant generator attains the same optimum for every distribution. **Any positive mass on two consecutive uses suffices** for the exact selection result. Uniform averaging over an even number of uses keeps $w=1$.

For a **constant Hamiltonian** the stronger bound is $L^2-f(c)\ge\delta_\beta/12$. In fact $Z=\tau H-\beta I$ gives $L^2=d^{-1}\sum_j\langle x_j,Z^2x_j\rangle$. Use $Z^2\ge\phi(\cos Z)$ on each eigenvalue and strong convexity on the spectral weights of each $x_j$. The variance of $\cos Z$ there is $b_j/2$.

For $A\succeq0$, $m=\mathrm{tr}(A)/d>0$, let $h=\mathrm{tr}(I-A^2)/d$ and $\epsilon=L^2-f(1)$. Since $\phi'\le-2$ in the interior, $f(c)-f(1)\ge2m(1-c)$. The two leakage matrices $WJ-JA$ and $W^\dagger J-JA$ each have normalized norm $\sqrt h$. Removing their phase factors costs at most $`2\sqrt h\,|1-e^{i\beta}|`$. Therefore

$$
\sqrt{\delta_0}\le (48\epsilon)^{1/4}+2\sqrt{h\epsilon/m}.
$$

For a constant generator replace the first term by $\sqrt{12\epsilon}$. These bounds combine with the integer forecast bound $`\|F_n-T_n(A)\|_F/\sqrt d\le\binom n2\sqrt{\delta_0}`$. They can be weak for small $m$ or long forecasts.

### Why the fourth root can occur

Take one column $x$ with equal weights on phases $e^{\pm i\arccos(a+s)}$ and $e^{\pm i\arccos(a-s)}$ for fixed $`0<a<1`$ and small $s>0$. This endpoint $W$ has $A=a$, $F_2=2a^2-1+2s^2$, $\delta_0=4s^2$. A driven path can have $\epsilon=O(s^4)$.

To see this, set $X=[x,Wx]$, $Y=WX$, $P_0=X^\dagger X$, $\theta=\arccos a$ and, on $0\le t\le1$, form the two great-circle arcs

$$
G=uX+vY,\qquad u=\sin((1-t)\theta)/\sin\theta,\qquad v=\sin(t\theta)/\sin\theta .
$$

The diagonal of $G^\dagger G$ is one and its off-diagonal is $a+2s^2uv$. Correct the Gram matrix with $M=G(G^\dagger G)^{-1/2}P_0^{1/2}$. The correction $D=M-G$ is $O(s^2)$ together with its derivative, since both Gram matrices diagonalize in the sum and difference basis and stay uniformly positive. It vanishes at both ends. Integration by parts using $G''=-\theta^2 G$ and equal column norms gives

```math
\int_0^1(\|M'\|_F^2-\|G'\|_F^2)dt
=\int_0^1(\|D'\|_F^2-\theta^2\|D\|_F^2)dt=O(s^4).
```

The frame $M$ is realizable by one pulse. For $Q=MP_0^{-1/2}$ the skew-Hermitian matrix $K=Q'Q^\dagger-QQ'^\dagger-Q(Q^\dagger Q')Q^\dagger$ satisfies $KQ=Q'$. Integrate $U'=KU$ from identity. Correct its endpoint by a smooth right factor from identity to $U(1)^\dagger W$ fixing $X$ pointwise, obtained by diagonalizing on the complement. Then $U(t)X=M(t)$ throughout. The squared spread length is at most half the integrated squared frame speed. Hence the fourth-root dependence cannot generally be improved. The [script](../../collection/Inside-Reuse/principle.py) checks that scaling numerically.

## 4. What would break the argument?

**Only charge the first use.** For a positive $A$, start with the optimal rotation path and multiply it on the right by any unitary path fixing the port pointwise. The entire first trajectory stays unchanged. Every rival endpoint with the same first columns is possible this way, including the [unreflected collision](../Inside-Returns/Selection.md) after aligning the first images. A fresh reset before every use loses the constraint. Even without resetting, charging only uses $1,3,5,\ldots$ admits this involutive rival since $W^2=I$.

**Charge a worst-case operator norm instead.** Let one mode rotate by $\theta=\pi/3$. Its endpoint alone requires integrated operator norm at least $\theta$. In a second plane use phases $e^{i\pi/4},e^{-i\pi/6}$ with first weight $\sin(\pi/6)/[\sin(\pi/4)+\sin(\pi/6)]$. Their mean $a\simeq0.800199$ is real. This rival and the canonical rotation by $\arccos a$ both fit the same optimal operator cap and use minimum active dimension. Their second returns on this mode are $0.292893-0.093092i$ and $0.280637$. A bottleneck elsewhere leaves the choice free.

**Use only a finite budget.** The driven family above gives distinct returns arbitrarily close to the best cost. A finite ceiling without evidence of optimality cannot enforce equality. The control assumption to test is whether the device attains the speed limit measured on the first two uses. Its spread and duration can in principle be calibrated separately from its second return. The framework still needs a physical reason for a given observer to run at that limit.
