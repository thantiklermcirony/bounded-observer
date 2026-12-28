# Three memory levels can record the hidden difference in one tick

**Daniel John Murray · Bounded Observer · R323 · Mathematical construction for review**

[Calculation](meter.py) · [Results](meter.txt)

R322 gave two models with identical whole-tick gates at every original binary setting. Give a switch that selects the two orientations of one changed bond a coherent connection to a three-level memory. After exactly one original tick the switch and particle return to their starting states in both models. In A the memory stays blank. In B it becomes orthogonal to the blank. An ideal measurement of the memory alone tells the models apart with certainty.

The result has an exact cost in this architecture. Two memory levels cannot do this, even if the switch and particle need not return. The minimum interaction strength for perfect discrimination **with** return is calculated below. Extracting the answer into an external pointer has a further physical requirement.

## 1. The joint dynamics

Use the active one-particle plane $a,r$ of R322, with spectator and companion empty, unit lapse and no contact term. For an integer $m\ge2$ set

$$
 n=2m^2-1,\quad N=n+1,\quad d=3/n,\quad
 T=2\pi/d,\quad q=2m/n,\quad v_A=0,\quad v_B=d\sqrt N.
$$

Use $\hbar=1$. In order, the factors are a sign switch, the orbital plane and a finite memory. The switch basis states select $(-q,q)$ and $(q,-q)$. Write $Z=\mathrm{diag}(1,-1)$ on this basis and $|+\rangle,|-\rangle$ for its equal sum and difference, normalized. These are the two eigenstates of the flip. On the orbital plane let $X$ exchange $a,r$ and $F=\mathrm{diag}(-1,2)$. Both candidates use the same nonnegative memory operator $G$ and the same time-independent coupling

$$
 K_i=I\otimes F\otimes I+v_i Z\otimes X\otimes I
             +|-\rangle\langle-|\otimes I\otimes G .
$$

Only the original two nonzero orientations occur. The new interaction lets the orientation change coherently while the clock runs. It does not commute with the sign-dependent coupling in B. There are no timed pulses or intermediate measurements.

Start from $|+,a\rangle\otimes b$ with pure blank $b$. Resolve $`b=\sum_j\sqrt{p_j}\,|j\rangle`$ in eigenspaces of $G$ with distinct occupied eigenvalues $g_j$. Choose the normalized projection of $b$ in each occupied eigenspace as $|j\rangle$. Then $p_j>0$ and $\sum p_j=1$. Degeneracy supplies no further distinct responses here. All conclusions on minimum size use this preparation and Hamiltonian family.

In A the input is an eigenvector of energy $-1$. In B each $j$ evolves on the pair $|+,a\rangle,|-,r\rangle$ under

```math
 -I+d\begin{pmatrix}0&\sqrt N\\ \sqrt N&x_j\end{pmatrix},
 \qquad x_j=n+g_j/d,\quad k_j=\sqrt{x_j^2+4N}.
```

Dropping the common phase $e^{iT}$, the returned two-component vector at one tick is

```math
 u(x)=e^{-i\pi x}
 \begin{pmatrix}
 \cos(\pi k)+i(x/k)\sin(\pi k)\\
 -i(2\sqrt N/k)\sin(\pi k)
 \end{pmatrix},\qquad k=\sqrt{x^2+4N}.
```

The probability of a false blank in B is $`\|\sum_j p_j u(x_j)\|^2`$. Since A gives a pure blank, zero false blank is necessary and sufficient for perfect discrimination from the memory alone. Both branches preserve every $G$-population. The information is in the relative phases and coherences. A blank diagonal in this basis would give identical reduced memory states for the two models.

## 2. Minimum strength when the switch and particle must return

For return in B, every occupied branch must have zero second component, by orthogonality of the memory basis. Hence $k_j$ must be an integer. The first component then has phase

$$
 z_j=e^{i\pi\delta_j},\qquad
 \delta_j=k_j-x_j=\frac{4N}{k_j+x_j}.
$$

Thus we need a positive weighted sum of phases equal to zero. As $k$ increases from its minimum $n+2=N+1$, $\delta$ decreases strictly from 2 toward zero. The inverse relation is $k=2N/\delta+\delta/2$. In particular $\delta=1$ would require $k=2N+1/2$, which is impossible for return. Up through $k=2N$ all phases lie strictly below the real axis except the initial $+1$. Their convex hull excludes zero. Therefore

```math
 \boxed{\displaystyle\|G\|\ \ge\
 d\left(\sqrt{(2n+3)^2-4N}-n\right).}
```

**Attainment.** Use $k_0=N+1,\ k_1=2N,\ k_2=2N+1$, with

$$
 g_j=d\big(\sqrt{k_j^2-4N}-n\big).
$$

The inverse relation gives $1<\delta_1<3/2$ and $1/2<\delta_2<1$. Put $\alpha=\pi(\delta_1-1)$ and $\beta=\pi(1-\delta_2)$, each strictly between zero and $\pi/2$. The phases are $(1,-e^{i\alpha},-e^{-i\beta})$. Normalize

```math
 (p_0,p_1,p_2)\ \propto\
 \big(\sin(\alpha+\beta),\,\sin\beta,\,\sin\alpha\big).
```

All entries are positive and the sine addition formula gives $\sum_j p_j z_j=0$. At the original tick, A has memory $b$ and B has memory $b'=\sum_j\sqrt{p_j}z_j|j\rangle$ orthogonal to $b$. The particle and switch are exactly $|+,a\rangle$ in each model. For $m=2$ the weights are approximately $(0.498713,0.242326,0.258962)$ and $`\|G\|=3.870523`$ in the chosen units. The minimum norm tends to 3 as $m\to\infty$. It is an interaction scale, not the energy spent per record.

## 3. Why two levels cannot work

Two unit vectors with a vanishing positive weighted average must be antipodal with equal weights. Under return this requires $k_1-k_2-(x_1-x_2)$ to be an odd integer. The $k_j$ are integers, so $x_1-x_2$ is an integer as well. If the two $x_j$ agree their phases agree. Otherwise $x_1+x_2$ is rational, since $(x_1-x_2)(x_1+x_2)=k_1^2-k_2^2$. Each $x_j$ is rational with integer square and hence integral. Now $k_j^2-x_j^2=4N$ forces $k_j,x_j$ to have the same parity. Both phases are $+1$, a contradiction.

Without return, if just one second component vanishes, the vectors cannot be antipodal. When both are nonzero their first-to-second component ratios would have to agree. But

```math
 \mathrm{Re}\!\left(\frac{u_1(x)}{u_2(x)}\right)
 =-\frac{x}{2\sqrt N}
```

determines $x$ uniquely. Identical $x$ gives identical vectors. This proves that three memory levels are necessary even without return.

**A strength bound without return.** Perfect discrimination still requires $`\|G\|>d(2N-1/2-n)`$. To see it, let $1\le\delta=k-x\le2$, which is the range for $n\le x\le2N-1/2$. Set $z=e^{i\pi\delta}$ and $w=e^{-i\pi(k+x)}$. Then

$$
 u_1-u_2/(2\sqrt N)=(1-c)z+cw,\qquad c=(\delta-1)/(2k).
$$

Its imaginary part is strictly negative throughout the interior. For $1<\delta\le3/2$ use $`\mathrm{Im}\,z\le-2(\delta-1)`$ and $k\ge N+1$. For $3/2<\delta<2$, put $h=2-\delta$. Since $k+x=2N+2Nh/\delta$, the imaginary part of $w$ is nonpositive when $2Nh/\delta\le1$. Otherwise $h>3/(4N)$, so $`\mathrm{Im}\,z\le-2h<-3/(2N)`$ dominates $c\le1/[2(N+1)]$. Only the two endpoints can remain in a zero average. At $\delta=2$ the second component vanishes, while at $\delta=1$ it is $2\sqrt N/k>0$. These cannot cancel the full vector. This bound need not be sharp when return is dropped.

## 4. Energy, copying and the limits of readout

Both initial means are $-1$. The energy variances are zero in A and $v_B^2$ in B. These follow by applying $K_i+I$ to the input. With $g_0=0$, the minima of the two Hamiltonians are $-1$ and $-1-d$. Indeed the nonnegative term cannot lower the original minima, and the $g_0$ sector attains them. The common preparation therefore lies $d$ above B's ground energy in mean. There is no free preparation of the unknown ground state.

No external work is applied during this constant-Hamiltonian evolution. The memory interaction has zero expectation at launch and at return. In between its mean is bounded by $`4N\|G\|/(n+2)^2`$ from the second-component population on each branch. Other terms exchange energy with it. An ideal blank projection at $T$ leaves each promised state intact. The record is not permanent. The interaction remains active and subsequent evolution can change it.

**Why a separate pointer matters.** A formal copy uses $P=|b\rangle\langle b|$ on the memory and a degenerate pointer bit starting in 0. The unitary $V=P\otimes I+(I-P)\otimes X$ writes 0 or 1 with certainty, leaving the two promised states untouched. Its mean energy change on those states is zero. Yet for either world

```math
 \|[V,K_i\otimes I]\|=2\|[P,G]\|
 =2\sqrt{\langle b|G^2|b\rangle-\langle b|G|b\rangle^2}>0 .
```

The last equality follows by decomposing $Gb$ parallel and perpendicular to $b$. Zero mean change here does not implement an energy-conserving copy.

In fact **no single copying unitary commuting with both bare total energies can export this distinction** to an initially independent external apparatus. Allow an arbitrary finite apparatus R including a pointer and work reservoir, in any common initial state, with Hamiltonian $H_R$. Suppose one and the same $V$ commutes with both $K_i\otimes I_R+I\otimes H_R$. Subtracting shows that $V$ commutes with $C=Z\otimes X\otimes I$ extended by the identity, since $v_B\ne0$. It must then commute with

$$
 S\otimes I_R=(K_A-C K_A C)\otimes I_R ,
$$

obtained by subtracting the conjugated A total energy. The reservoir term cancels since $C^2=I$. On $|+,a,j\rangle$, $S$ has eigenvalue $-3-g_j$. Distinct occupied levels lie in distinct sectors. The two returned states differ only by phases across these sectors. Any measurement solely on R after $V$ pulls back to an operator commuting with $S\otimes I_R$, so its statistics cannot depend on those phases.

This obstruction assumes an identical copying unitary and exact commutation with both bare total energies. It does not rule out a readout whose evolution depends on the unknown drift, an intervening change to the couplings, or directly treating the memory as the record. A construction of that next observer must specify which resource makes the readout possible.

**Timing.** In B the blank projection kills both the returned state and its image under $K_B+I$, since both have memory $b'$. Expanding the extra evolution for a time offset $\epsilon$ with the integral second-order remainder gives

$$
 \Pr_B(\text{blank at }T+\epsilon)\le
 \frac{\epsilon^4 v_B^2}{4}\left(v_B^2+\sum_j p_j(3+g_j)^2\right).
$$

Indeed the bracket times $v_B^2$ is the squared norm after applying $(K_B+I)^2$ to the returned state. A remains blank at every time. This timing bound assumes the stated preparation and interactions are exact.

## 5. A weak meter with a long wait

Relax the return and one-tick requirements. For distinct occupied $g_j$, the two physical energies after removing the common scalar are

$$
 \lambda_\pm(g)=\frac{3+g\pm\sqrt{(3+g)^2+4v_B^2}}2 .
$$

Both are strictly increasing in $g$, one positive and one negative. The amplitude for the blank is a sum of the corresponding complex exponentials times vectors $`p_j\,P_{j,\pm}(1,0)^\top`$, where $P_{j,\pm}$ are the two spectral projectors in each branch. Averaging its squared norm over continuous time kills every cross term at distinct energies. The diagonal terms sum to $\sum_j p_j^2$ because each pair of projectors resolves the identity. Thus the long-time mean probability of a false blank is exactly $\sum_j p_j^2$.

The same limit is attainable using **only whole ticks**. Take $M\ge2$ levels equally spaced in $[J/2,J]$ with any $`0<J<d/2`$. At $g=0$ the energies are integer multiples of $d$. Over the chosen interval their positive shifts stay below $J$. The lower shift is at most $J/(n+2)$ and the upper shift at least $J(n+1)/(2(n+2))$, from their derivatives at zero and monotonicity of those derivatives. Thus all $2M$ phases at a tick are distinct. An arbitrary set of $g_j$ would need a separate check for coincident phases.

For a finite estimate let

$$
 h=\tfrac12\left(1-\frac{3+J}{\sqrt{(3+J)^2+4v_B^2}}\right),\qquad
 \rho=\frac{hJ}{2(M-1)} .
$$

The frequency separation modulo $d$ is at least $\rho$ by the derivative lower bound $h$ within either branch and the preceding gap between branches. A geometric sum averaged over ticks 1 through $L$ bounds each cross factor by $d/(2\rho L)$. The vector coefficients have total norm at most $\sqrt2$ by Cauchy–Schwarz within each pair. Hence the mean false-blank probability differs from $\sum_j p_j^2$ by at most $d/(\rho L)$.

Uniform weights give limiting mean $1/M$ with arbitrarily small positive $J$. This concerns one inspection at a uniformly chosen tick, with no earlier measurement. It is neither a guarantee at every late tick nor a repeatable exact reset. The required waiting scale grows as $J$ shrinks.

## 6. Checks

Run `python meter.py` with NumPy and assertions enabled. It diagonalizes both complete sign-orbital-memory matrices for seven parameter choices, checks the root construction, return, pointer copy, energy and timing estimates, and tests the no-return inequality and whole-tick averages. The dimension, optimal strength and copying results are mathematical arguments on paper. No observation of a physical system is claimed.
