# How long can an autonomous answer remain readable?

**Daniel John Murray · The Bounded Observer · R323 · Mathematical construction for review**

[Study guide](README.md) · [Formal algebra](Record.lean) · [Numerical reconstruction](record.py) · [Results](record.txt)

Two candidate bonds in R322 give the same evolution over a whole tick. Can one fixed apparatus make their difference readable for many successive ticks and then reset itself?

**Yes, if the apparatus can interfere coherently with the unknown coupling.** With a genuine one-dimensional blank and no leakage into the wrong answer even between ticks, exactly **200 states** suffice and are necessary for 99 consecutive perfect readings followed by a return to the blank on tick 100. The same example works with arbitrarily long prescribed finite runs at bounded energy width for fixed bond parameters. The number of internal states increases with the duration.

The device is a hypothetical one-particle network. Every tick has the original duration. No externally timed change takes place after launch. The design uses a substantial resource, a common static interaction that modifies the bond itself. The result concerns the difference of the two candidate Hamiltonians. It does not preserve the isolated bond's calibrated energy shifts under the extra interaction.

## 1. Requirements and a general cost

Set $\hbar=1$. Start from the same unit vector $a$ in two models. Let $P_A,P_B$ be fixed orthogonal record projections, both killing $a$. Write $U_i=\exp(-iK_iT)$ for one tick under the finite time-independent Hamiltonian in model $i$. For $M\ge1$ demand

$$
 P_i U_i^j a=U_i^j a,\qquad 1\le j\le M .
$$

An ideal projective inspection at any of those ticks leaves the state unchanged. One may read once or repeatedly. There is no external output tape in this count. Write $D=M+1$.

In either model $a,U_i a,\ldots,U_i^{D-1}a$ are orthonormal. Their inner products at unequal times reduce to a return amplitude to the blank at one of the required reading times. Since the two answer sectors are orthogonal, the total dimension is at least

$$
 d\ge 2M+1.
$$

The half-width $\Omega_i$ of the energies occupied by $a$ satisfies

$$
 \Omega_i T\ge \pi(1-1/D).
$$

To see this, center the occupied energy interval and write $x$ for centered energy times $T$. The spectral probability measure of $a$ has zero Fourier moments at $1,\ldots,M$. For

$$
 Q(z)=\sum_{j=0}^{M-1}(-1)^j\sin((j+1)\pi/D)z^j
$$

the average of $\cos x$ weighted by $|Q(e^{ix})|^2$ is $-\cos(\pi/D)$. Indeed the denominator is the sum of squared coefficients. The numerator sums adjacent products by the vanishing moments. The coefficient vector is an eigenvector of the tridiagonal matrix with off-diagonal entries $1/2$, by the sine addition identity. This proves the bound since $\cos x$ would be strictly larger throughout a narrower interval.

At equality the support is contained in the two endpoints and the at most $M-1$ roots of $Q$ on the arc. Orthonormality requires at least $D$ phases. For exactly $D$ phases the matrix of the first $D$ phase powers times the square roots of their weights is square unitary. Its row norms force weights $1/D$. Its distinct rows are orthogonal, so the ratios between phases are nontrivial $`D`$th roots of unity. Thus equality forces a return to the blank, up to phase, at tick $D$. Conversely two copies of the equally spaced centered $D$-level spectrum with one common blank and disjoint answer sectors realize both bounds if the difference between the generators is freely chosen. See the related work on [counting distinct states in physical dynamics](https://arxiv.org/abs/2111.00297).

## 2. Preserve the actual unknown edge

Use the opposite-endpoint, one-particle $a,r$ sector of R322. The two unmodified Hamiltonians have diagonal $(-1,2)$ and differ by the edge $v(|a\rangle\langle r|+|r\rangle\langle a|)$. The auxiliary modes can initially be assigned zero bare energies. The unchanged spectator and unused number sectors are omitted. For integer $m\ge2$,

```math
 n=2m^2-1,\quad T=2\pi n/3,\quad s=2\pi/T,\quad
 v=s\sqrt{n+1}=s\sqrt2\,m.
```

Add the **same** arbitrary real symmetric static matrix $C$ in both worlds. This permits changes of on-site energies and coherent amplitudes, including the original edge. The resulting $K_i=H_i+C$ still obey

$$
 K_B-K_A=v(|a\rangle\langle r|+|r\rangle\langle a|).
$$

Now restrict to a stronger record architecture. There is one blank $a$ and the two answer sectors. At every real time in the test, the state has support only on the blank and the correct sector. An inspection between ticks might find the blank, never the opposite answer. Restricting to the invariant span reached from the blank in each model gives the same reasoning if unused states are present.

The initial mean energy $\mu$ is common. Let $w_i=(K_i-\mu)a$ and $`\sigma_i=\|w_i\|`$, the initial energy standard deviation, conserved in the undisturbed experiment. Differentiating at zero shows $w_i$ lies in the correct sector. Hence $w_A\perp w_B$ and $w_B-w_A=vr$. In particular

$$
 \boxed{\quad \sigma_A^2+\sigma_B^2=v^2,\qquad
 \langle r|C|a\rangle=-\sigma_A^2/v .\quad}
$$

This is an exact control requirement. If the unknown edge cannot be modified coherently, model A cannot leave the blank under these rules. The conclusion need not hold with a larger unlabelled workspace, or when opposite answers are allowed between the reading times.

The answer projection cannot commute with the autonomous Hamiltonian that writes it. In fact $`\|[K_i,P_i]\|\ge\sigma_i`$ by acting on $a$. In the construction below equality holds. The record persists because the state travels within its answer sector at the specified ticks. It is not an exactly conserved observable.

## 3. When one additional state is compulsory

Suppose the lower dimension $2M+1$ is attained in this stronger architecture. The occupied subspace in each world has dimension exactly $D$. To justify the upper bound, all derivatives at launch lie in the blank plus that answer sector by analyticity. These derivatives span the occupied spectral directions by polynomial interpolation on distinct energies. The lower bound follows from the $D$ orthogonal states already proved.

Consequently there are exactly $D$ distinct occupied energies with uniform weights and equally spaced phases. In units $s$, apart from an additive constant, they are $y_j/D$ with $y_j=j+Dk_j$, $`0\le j<D`$ and integer $k_j$. The variance then satisfies

$$
 D^2\sigma_i^2/s^2
 =\frac1D\sum_j y_j^2-\left(\frac1D\sum_j y_j\right)^2
 \in (D^2-1)/12+\mathbb Z.
$$

Indeed at $k_j=0$ this is the variance of $0,\ldots,D-1$. The first term changes by the integer $\sum_j(2jk_j+Dk_j^2)$, and the squared mean changes by $(D-1)\sum_j k_j+(\sum_j k_j)^2$. Summing over the worlds and using the forced variance gives

$$
 2m^2 D^2-(D^2-1)/6\in\mathbb Z .
$$

This fails whenever $D$ is divisible by 2 or 3. At least $2M+2$ dimensions are then required. The argument needs no assumption about a reset after the last read. Section 4 attains the bound with a reset.

For some other $D$ the extra state can be spared. At $m=2,D=5$, take the two lists $y=(0,1,2,3,4)$ and $(0,21,17,18,-16)$. The variances of $y/D$ are $2/25$ and $198/25$, which sum to 8. Both have the required residues. Section 4 therefore gives a nine-state device. No classification of all remaining $D$ is claimed.

## 4. At most one extra state for every duration

First choose two spectral measures in units of $s$. For A use the $D$ equally weighted values

$$
 x_j=(j-(D-1)/2)/D,\qquad c=\mathrm{Var}(x_j)=(D^2-1)/(12D^2).
$$

For B start with the same list. Move each nonzero $x_j$ to $`x_j+2m\,\mathrm{sign}(x_j)`$, one at a time. Each move transfers probability mass continuously from the old to the new line. Since the shift is an integer, the total weight at each tick phase never changes. The target variance is $2m^2-c$. Initially the variance is smaller. At the end the distribution is symmetric and at least half the weight has magnitude greater than $2m$, so the variance exceeds the target. Stop at the first crossing. At most one spectral line is split. This construction has at most $D+1$ occupied energies for B. The occupied energy half-widths satisfy

$$
 \Omega_i T\le(4m+1)\pi
$$

independently of the requested number of reads. Subtract each distribution's mean, multiply energies by $s$ and set the common mean to $-1$. Centering rotates all phases together in each world and leaves the vanishing return amplitudes unchanged.

For each distribution with energies $E_j$ and probabilities $p_j$, take the diagonal Hamiltonian in its energy basis. Use $\sqrt{p_j}$ as the launch vector components. The first answer direction $u_i$ has components $(E_j+1)\sqrt{p_j}/\sigma_i$. Complete these two real orthonormal vectors to a basis. In this basis the blank couples only to $u_i$, with strength $\sigma_i$. Call the remaining principal block on the full answer sector $G_i$.

Identify the two blanks and retain two orthogonal answer sectors. Put both $G_A,G_B$ in **both** Hamiltonians. World $i$ couples the common blank only to its own first answer direction, so the wrong answer is never populated. The two operators differ exactly on the edge from $a$ to

$$
 r=(\sigma_B u_B-\sigma_A u_A)/v .
$$

This vector is unit by the variance choice. Fix the basis once so that it is the original orbital $r$. The common network is $C=K_A-H_A=K_B-H_B$. This gives an explicit implementation from the pair of candidates without conditioning on which one is present. The answer measurement is a fixed coherent mode measurement. It need not be local in the bare orbital basis.

At each tick from 1 through $D-1$ the return amplitude to the blank vanishes by the equal weights on the $D$ phases. At tick $D$ every phase agrees, including any split line. The launch state returns up to phase. The cycle then repeats. This is a reversible reset of the modeled detector. No permanent internal copy survives the reset. Fresh records exported by an external reader would need their own physical resources.

## 5. Timing errors and actual repeated measurements

If read $j$ occurs at $jT+\delta_j$, the failure probability in the absence of earlier inspections is at most $\sigma_i^2\delta_j^2$. Subtract the mean phase and integrate the Schrödinger equation from the ideal reading time. The norm of the velocity is $\sigma_i$. For any chosen sequence of ideal projective inspections at increasing times, the probability of even one failure is bounded by

$$
 \Pr(\text{at least one failure})\le
 4\sigma_i^2\sum_j\delta_j^2 .
$$

One can include a final projection onto the blank at the reset time. For a common error window $|\delta_j|\le\delta$ at $M$ reads and an exact reset time, $\delta\le\sqrt{\epsilon}/(2v\sqrt M)$ suffices for joint success at least $1-\epsilon$. This is a sufficient tolerance with no optimality claim.

For completeness, pull the success projections back to launch time as $F_j$. Put $z_0=a$, $z_j=F_jz_{j-1}$ and $e_j=z_{j-1}-z_j$. Then $`L=1-\|z_{\rm end}\|^2=\sum_j\|e_j\|^2`$. Since $e_j$ is orthogonal to the range of $F_j$,

```math
 L/2\le\mathrm{Re}\,\langle a,a-z_{\rm end}\rangle
 \le\sqrt{L\sum_j\|(I-F_j)a\|^2}.
```

This gives the stated factor four, the [quantum union bound](https://arxiv.org/abs/1410.5688). A perturbed inspection can disturb the system and exchange energy with it. Exact autonomous energy conservation here refers to evolution without interventions and to the ideal tick inspections that leave the state unchanged.

## 6. Limits and checks

The experiment prescribes candidate-dependent design information, an initial state, a measurement basis and a tick duration. It supplies neither an autonomous reader of the record nor a free preparation of the launch state. The common network can change the physical response being investigated. Matching the unknown term is weaker than deriving an apparatus from the underlying law or preserving the entire passive bond. Without the common network the two original tick operations still agree.

A perfectly written answer on an open continuous interval is impossible in a finite autonomous system starting from this blank. Its blank amplitude is analytic and equals one at launch. A perfectly written answer at every positive integer tick would require infinitely many orthogonal states. With error below one a finite isolated system still has arbitrarily late returns near its launch, by simultaneous recurrence of finitely many phases. R304's *Latch* treats a different objective, an approximately correct answer throughout a continuous window under a single inspection. The present calculation allows multiple readings and fixes the difference of the two generators.

The [formal statements](Record.lean) prove the tangent identities for real inner product spaces and the integer obstruction from the two lists of lifted energies. In the code, `scatter` equals $D^4$ times the variance of $y_j/D$. The argument placing the spectrum on those lists and the network synthesis remain on paper.

The [script](record.py) constructs the matrices in the original edge basis for 128 lifted examples and the nine-state pair. It checks the common interaction, the variance identity, both record sectors at every required tick, selected intermediate times, alternating timing errors with repeated projections and the reset. These floating-point checks supplement the general argument on paper. They are not experimental evidence.

