# The switch can reveal what the clock hides

**Daniel John Murray · The Bounded Observer · R323 · Mathematical construction for review**

[Calculation](simple.py) · [Results](simple.txt)

Take the two finite systems in R322, *Opposite energy responses behind the same clock readings*. When each choice of setting is frozen during a tick, all the allowed whole-tick operations are identical in the two systems. What if the mechanism choosing the setting can move while the clock runs?

One two-state switch suffices. In the first system the switch turns over. In the second, the coupling between two orbitals inhibits the turn. Read **only the switch**, once, at the end. In the ideal model, with equal priors, one whole tick suffices for at least 98.68% success throughout the R322 family. At two ticks the corresponding guarantee exceeds 99.89%. The mechanism stays coupled the entire time. There is no observation or pulse between ticks.

This example adds an interaction. It does not violate the impossibility result for the earlier restricted experiments. Preparation, elapsed time and final readout are still supplied.

## 1. The experiment

Use units with $\hbar=1$. Let $m\ge2$ be an integer, $n=2m^2-1$, $N=n+1$, $q=2m/n$ and $T=2\pi n/3$. In the single-particle sector write the two active orbitals in order $a,r$. The spectator orbital and the companion stay empty. Put

```math
 H_0=\begin{pmatrix}-1&0\\0&2\end{pmatrix},\quad
 H_A=H_0,\quad H_B=H_0+v X,\qquad
 v=3\sqrt N/n,\quad
 X=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
```

Here $H_0$ is a common zero-squeeze reference, with *both* endpoints at zero. At switch position 1 the endpoints are $(-q,q)$. Reversing them reverses $v$ and leaves all the probabilities below unchanged. The added reference setting alone cannot discriminate these models. With a frozen controller the two complete operations coincide at $T$ on both branches. This follows on the active plane since the two eigenvalues in B shift from those in A by $\pm3/n$, each exactly one full turn at $T$.

In the moving-switch experiment the **time-independent** Hamiltonian in world $i$ is

```math
 K_i=\begin{pmatrix}H_0&gI\\gI&H_i\end{pmatrix},\qquad
 s=gT/\pi\ge0.
```

The same $g$ acts in either world. The full version uses the 16-dimensional R322 blocks and an identity on that entire space. The displayed four-dimensional subspace is invariant. Start in switch position 0 and orbital $a$. Let $P_i$ be the probability that the switch is in position 1 at time $kT$, for an integer $k\ge1$. Report A on 1 and B on 0. For equal priors the success probability is $(1+P_A-P_B)/2$. In A the factors evolve independently and $P_A=\sin^2(\pi k s)$.

In B the switch connects states of unequal energies. It can sense the frequency difference while the clock runs even when a whole tick erases every phase difference in the two frozen settings. Treating the switch as a choice made before the tick would erase this effect from the calculation.

## 2. Readout in closed form

Let $Z=\mathrm{diag}(-1,1)$ and remove a common phase by setting

```math
 L=(K_B-I/2)T/\pi
 =\begin{pmatrix}nZ&sI\\sI&nZ+2\sqrt N X\end{pmatrix}.
```

Write $d=(n^2+N)/N^2=1-1/N+1/N^2$, $\zeta=\sqrt{1+s^2d}$ and $D=s(nZ+\sqrt N X)/N$. Direct multiplication gives

```math
 Q=\frac1\zeta\begin{pmatrix}-I&D\\D&I\end{pmatrix},\qquad
 Q^2=I,\qquad L^2=(N^2+1+s^2)I+2N\zeta Q .
```

The two spectral projectors of $L^2$ are $F_\tau=(I+\tau Q)/2$ for $\tau=\pm1$. Define $r_\tau=\sqrt{N^2+1+s^2+2\tau N\zeta}$. Both are positive since $r_\tau^2=(N+\tau\zeta)^2+s^2(1-d)$. With $J_j$ the isometric insertion at switch position $j$, the answer is

```math
 U=\sum_{\tau=\pm1}
 \left[\cos(\pi k r_\tau) I-i\,\frac{\sin(\pi k r_\tau)}{r_\tau}L\right]F_\tau,\qquad
 P_B=\left\|J_1^\dagger U J_0\,a\right\|^2 .
```

This is a four-dimensional expression in elementary functions, with no eigenvectors to fit. The omitted global phase cancels in $P_B$.

## 3. Sharp performance bound

Put $t=\sqrt{1+s^2}$. For $0\le s\le1$ and $k(t-1)\le1/2$,

```math
 \boxed{\displaystyle
 \sup_{m\ge2}P_B=
 \frac{s^2}{1+s^2}\sin^2\!\big(\pi k(t-1)\big).}
```

The supremum is a limit at large $m$. The upper bound holds for every unit vector in the active plane.

**Proof.** First,

$$
 N-t\le r_-\le N-1,\qquad N+1\le r_+\le N+t .
$$

The outer bounds use $\zeta\le t$. The inner one for $r_+$ follows from $\zeta\ge1$. For $r_-$ it suffices that $2N(\zeta-1)\ge s^2$, which follows from $2Nd\ge\zeta+1$ for $N\ge8$ and $s\le1$.

Because $N$ is even, every eigenvalue of $U$ lies within angle $\theta=\pi k(t-1)\le\pi/2$ of $(-1)^k$. For $c=(-1)^k\cos\theta$, each such eigenvalue is within distance $\sin\theta$ of $c$. Thus $`\|U-cI\|\le\sin\theta`$. Subtracting $cI$ leaves the transfer block unchanged. The projectors commute with $U$ and

```math
 \|F_\tau J_0\|^2=(1-\tau/\zeta)/2,\qquad
 \|F_\tau J_1\|^2=(1+\tau/\zeta)/2.
```

Insert the two projectors on each side of $U-cI$ and use orthogonality to eliminate the cross terms. The triangle inequality gives

```math
 \|J_1^\dagger U J_0\|
 \le\sum_\tau \|F_\tau J_1\|\sin\theta\,\|F_\tau J_0\|
 =\frac{s\sqrt d}{\zeta}\sin\theta
 \le\frac{s}{t}\sin\theta .
```

For sharpness take $m\to\infty$ at fixed $k,s$. Then $r_\tau-N\to\tau t$, $L/r_\tau\to\mathrm{diag}(Z,Z)$ and $J_1^\dagger F_\tau J_0\to\tau sZ/(2t)$. Since $N$ is even, the cosines in the transfer block cancel in the limit and

```math
 J_1^\dagger U J_0\longrightarrow
 -i\,\frac{s}{t}\sin(\pi k t) I.
```

This last limit holds for every fixed finite $s\ge0$ and $k$, even outside the angle range used in the bound. Its squared norm proves sharpness.

## 4. Wait longer with a weaker switch

Choose $s=1/(2k)$, so $g=3/(4kn)$ and $P_A=1$. Since $t-1=s^2/(1+t)<1/(8k^2)$, the angle condition holds. Therefore

$$
 \sup_m P_B=\frac{\sin^2[\pi k(\sqrt{1+1/(4k^2)}-1)]}{4k^2+1}
 <\frac{\pi^2}{256k^4},\qquad
 \sup_m \Pr(\mathrm{error})<\frac{\pi^2}{512k^4}.
$$

The error inequality uses equal priors. In each case only the switch position is read out once. Each row specifies a different constant coupling.

| Whole ticks | $gT/\pi$ | Largest B flip probability (supremum) | Success guarantee (rounded) |
|---:|---:|---:|---:|
| 1 | 0.500 | 0.02626311 | 98.6868% |
| 2 | 0.250 | 0.00217233 | 99.8914% |
| 4 | 0.125 | 0.00014667 | 99.9927% |
| 10 | 0.050 | 0.00000384 | 99.9998% |

If false negatives in A are allowed, a slight change improves the first row. At $s=0.488$ and $k=1$ the worst-case success is approximately $`98.7726\%`$. This follows from the same sharp bound with $P_A=\sin^2(0.488\pi)$. No optimality over all possible measurements is claimed.

## 5. Optimality when A must flip

For a fixed positive integer $k$, require $P_A=1$ and one common dimensionless setting $s$ across the family. Among all such nonnegative settings, $s=1/(2k)$ uniquely minimizes the worst-case false-positive probability for this switch-bit decision. This comparison even allows couplings much larger than those in the table.

**Proof.** The allowed strengths are $s=p/(2k)$ with $p$ a positive odd integer. Write $R=\sqrt{4k^2+p^2}$ and $\delta=\mathrm{dist}(R/2,\mathbb Z)$. For $p\ge3$ the limiting B transfer amplitude in absolute value is

$$
 \frac pR\sin(\pi\delta).
$$

If $3\le p\le2k^2-1$, take $j$ nearest $R/2$. Then $|R^2-4j^2|$ is a nonzero odd integer. Factoring gives $\delta\ge1/[4(R+1/2)]$. The latter lower bound is at most $1/6$, and $\sin(\pi x)\ge3x$ for $0\le x\le1/6$ by concavity. By monotonicity up to $1/2$,

$$
 \frac pR\sin(\pi\delta)\ge\frac{3p}{4R(R+1/2)}\ge\frac1{5k^2}.
$$

For the last step, $k\ge2$ gives $R+1/2\le9R/8$ and $R^2/p=4k^2/p+p\le10k^2/3$.

If $p\ge2k^2+1$, then $0<(R-p)/2=2k^2/(R+p)\le k^2/p<1/2$. Since $p/2$ is a half-integer, $\delta\ge1/2-k^2/p\ge1/(4k^2+2)$. Here $p/R\ge1/\sqrt2$ and $\sin(\pi\delta)\ge2\delta$. Thus the amplitude is at least $1/[\sqrt2(2k^2+1)]>1/(5k^2)$.

Every higher odd rotation therefore has worst-case B probability at least $1/(25k^4)$, already larger than $\pi^2/(256k^4)$ for $p=1$. This proves the claim. Nothing here optimizes a controller that changes its dimensionless setting separately for each $m$.

**Can a specially tuned finite example be exact?** No single position readout from this preparation perfectly identifies the world for any finite $s,m,k$. First, the projector bound of section 3 with $c=0$ and $`\|U\|=1`$ gives $P_B\le s^2d/(1+s^2d)<1$ for all strengths, without an angle restriction. This rules out perfect classification with B always turning the switch.

For the other direction suppose $P_A=1$, so $s=p/(2k)$ for an odd integer $p$. If $P_B=0$, the vector $`J_1^\dagger U J_0\,a`$ must vanish. Its imaginary part, up to a factor $-1/2$, is

```math
 s(b_++b_-)a+(b_+-b_-)J_1^\dagger LQJ_0\,a,\qquad
 b_\tau=\sin(\pi k r_\tau)/r_\tau.
```

The second vector $`J_1^\dagger LQJ_0\,a`$ has $r$ component $-sn/(\sqrt N\zeta)\ne0$ by multiplication. Vanishing forces $b_+=b_-$ and then $b_+=b_-=0$. Both $kr_\pm$ would be integers. But

$$
 (kr_+)^2+(kr_-)^2=2k^2(N^2+1)+p^2/2
$$

is a half-integer. This obstruction concerns the single position bit, with no claim about joint measurements of the orbital and the switch.

## 6. Energy and remaining assumptions

The prepared state has mean energy $-1$ and energy variance $g^2$ under either total Hamiltonian. Indeed, applying $K_i+I$ to the input gives $g$ times the same orbital in switch position 1. Both moments are conserved throughout the run. The initial state is not a ground state of the coupled apparatus for $g>0$.

The final switch measurement need not conserve energy. For a premeasurement vector $(u,w)$ in the two switch sectors, discarding the outcome of an ideal position measurement changes the mean total energy by $`-2g\mathrm{Re}\,\langle u,w\rangle`$. Its magnitude is at most $2g\sqrt{P_i(1-P_i)}$. With $s=1/(2k)$ this vanishes in A and is below $g\pi/(8k^2)$ in B. This is the change in the measured system's mean energy. It gives no bound on the entire cost of the measurement apparatus, reset or storing a permanent record.

The switch is a degree of freedom of the calculated dynamics. The model assumes the two conditional Hamiltonians, their relative energy offset, the off-diagonal matrix element, a prepared initial state and the tick schedule. An autonomous clock, construction of the actuator out of the measured material, robustness to uncertain offsets and a durable memory require additional work. The discrimination concerns two specified model Hamiltonians. It is not a measurement of gravity in nature.

## 7. Reproduction

Run `python simple.py` with NumPy installed and assertions enabled. The script checks the closed transfer formula against full 32-state dynamics, including the spectator modes, both edge orientations and the final dephasing energy. It also samples the operator bound, limiting values and competing odd rotations. The uniform statements and optimality are the paper proofs above.
