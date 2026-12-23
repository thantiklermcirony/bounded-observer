Earlier programme note · Inside-Collisions/Clock.md · Links to omitted assets shown as archive paths.

# A closed clock for a finite sequence of collisions

Source and arms (archive file `../Inside-Comparison/Carrier.md`) · Pair law (archive file `../Inside-Comparison/Gap.md`) · Earlier transfer clock (archive file `../Internal-Paths/Transport.md`) · Calculation (archive file `clock.py`) · Transcript (archive file `clock.txt`)

**One static Hamiltonian can write the entire history of a prescribed finite run.** Its source couplings can be linear in the same two neutral probes that make the comparison. No matrix element has to contain the desired transition probabilities. The price in that version is a set of interactions that can span earlier records. A second version gives a genuine sequential program at each clock position, at the price of more elaborate couplings inside one step.

## 1. What goes in

Take two separately neutral four-mode sources of dimensions $n,m\ge2$. On their neutral spaces the probe identity (archive file `../Inside-Cycles/Probe.md`) reads $G_n=I/n$, $G_m=I/m$ for $G=S(P+Q-I)$. The two probes commute. Their sources stay unchanged, including correlations with spectators. Use the **oriented blank** version of the carrier construction (archive file `../Inside-Comparison/Carrier.md`). Let $L,R$ exchange the blank with the left and right arms respectively, annihilating the third vector in each case. In units $\hbar=1$ put

$$
A=G_n L+G_m R,\qquad u=1/n,\quad v=1/m,\quad \rho=\sqrt{u^2+v^2}.
$$

Conjugate $A$ by the real sum/difference rotation $W$ (Hadamard on the arms, identity on the blank), writing $A'=WAW^\dagger$. Since $W^\dagger$ fixes the blank, this incorporates the final read rotation into the interaction itself. The three output symbols are blank $b$, sum $0$ and difference $1$. The amplitude after dimensionless exposure $\tau$ is

$$
e^{-i\tau A'}|b\rangle
=\cos(\tau\rho)|b\rangle-i\sin(\tau\rho)
\frac{(u+v)|0\rangle+(u-v)|1\rangle}{\sqrt2\rho}.
$$

The blank couples to a single normalized direction with matrix element $\rho$, which proves the formula by two-state rotation. All physical coefficients before restriction to neutrality are independent of $n,m$. Equal strength and a calibrated relative phase of the two couplings matter. Unequal gains replace $(u,v)$ by the corresponding scaled pair and can imitate a different ratio.

For $M\ge1$ attempts allocate $2M$ fresh blank comparators. Their ready probability is $r=\sin^2(\tau\rho)$ and their difference probability given ready is $D=(u-v)^2/(2\rho^2)$. Any fixed $0<\tau<\pi\sqrt2$ avoids zeros for all finite $n,m\ge2$. There is no uniform lower bound on readiness at arbitrarily large dimensions. The example takes $\tau=2$.

## 2. A reversible attempt, successful or otherwise

Prepare $k$ target bits and a fixed set $\mathcal E$ of addresses, each designating a pair of target bits. An address can include a leg label. At each attempt supply independent registers for an address drawn from the chosen law and a fair coin. These may be classical mixtures or coherent square-root amplitudes in orthogonal retained labels. Supply two more blank qutrits per attempt as an archive. Define the work permutation $U_j$ in this order.

1. Encode the incoming comparator pair by digits $b,0,1\mapsto 0,1,2$ in base three. Add its integer label to archive $j$ modulo nine. Initially zero, this archive now distinguishes every failed and successful input.
2. If the pair is $00$ or $11$ in **bit** notation, inspect the target pair. For an even target exchange the two pairs, leaving the old target in the outgoing comparators. For an odd target transpose its two bits exactly when the coin is one, leaving the comparators intact. For every other comparator input leave the target and comparators alone.

Step 2 is an involution. An even exchange preserves eligibility and an odd transposition preserves oddness. To undo $U_j$, undo step 2 first, then subtract the **restored** incoming label. Subtracting the outgoing label would generally fail to clear the archive. No scratch for the predicates is required in the permutation definition. A reversible implementation can clear predicate flags by recomputing the preserved predicates after step 2.

For basis records this map is injective on the whole space. Keeping the archives and controls makes distinct incoming histories orthogonal. Tracing these registers, or reading the final basis distribution, gives the classical history law for an initially classical target. The acceptance probability and the conditional probability of writing $11$ into an even target follow directly,

$$
a=r^2[(1-D)^2+D^2],\qquad
\Pr(11\mid\text{accepted, even target})=\frac{D^2}{(1-D)^2+D^2}.
$$

An odd target swaps with conditional probability $1/2$. This is the pair update (archive file `../Inside-Comparison/Gap.md`), slowed by the probability of acceptance. Even at $n=m$ the construction is regular, with $D=0$. The choices of collision rule, coin and address distribution are supplied. The comparison sets the relative even weights.

## 3. A static device with linear source couplings

Use the engineered path from Transport, section 3 (archive file `../Internal-Paths/Transport.md`), a form of [perfect state transfer](https://arxiv.org/abs/quant-ph/0309131), and a [Hamiltonian history clock](https://arxiv.org/abs/0908.4219). Set

```math
\begin{aligned}
K&=\omega\sum_{j=1}^M\sqrt{j(M+1-j)}
 (|j\rangle\langle j-1|+|j-1\rangle\langle j|),\\
F&=g\sum_{\ell=1}^{2M} A'_\ell,\quad
V_0=I,\quad V_j=U_j\cdots U_1,\quad
B=\sum_{j=0}^M |j\rangle\langle j|\otimes V_j,\\
H&=B(K\otimes I+I\otimes F)B^\dagger .
\end{aligned}
```

Here $g,\omega>0$. This gives explicit constant matrix blocks. The forward link from $j-1$ to $j$ is $`\omega\sqrt{j(M+1-j)}\,U_j`$, the reverse is its adjoint, and the block at $j$ is $V_j F V_j^\dagger$. The last block is essential. It still depends only linearly on the two physical probe operators since $V_j$ just permutes work labels. $B$ defines the matrix once and requires no switched application during the run.

**Proof.** Launch the clock at zero with work state $|\psi\rangle$. The two terms inside the conjugation commute. The path $K$ is $\omega\sum_i X_i$ on the symmetric states of $M$ bits grouped by Hamming weight. Flipping a bit between normalized adjacent weight classes gives precisely the displayed square roots. Independent rotations of those bits therefore give

$$
e^{-itH}|0,\psi\rangle =
\sum_{j=0}^{M}\sqrt{\binom Mj}(-i\sin\omega t)^j(\cos\omega t)^{M-j}
|j\rangle V_j e^{-itF}|\psi\rangle .
$$

The exposures commute because the comparators are distinct and share only commuting sources. At $T=\pi/(2\omega)$ the sole clock label is $M$. Set $g/\omega=2\tau/\pi$. Up to a common phase the output is precisely $M$ ordered collisions after all $2M$ exposures. This works even for overlapping target addresses.

The order here is logical. In the frame before conjugation all comparators evolve simultaneously. At intermediate times the transported interaction can change previously written records and can involve a growing number of earlier registers. The few-factor bound on a single physical comparator does not extend to this Hamiltonian. At $2T$ the clock has returned to zero with the collisions undone and the comparators exposed for $2\tau$. A completed record needs a read or further storage. No permanent latch follows from the clock.

## 4. An alternative with exact sequential prefixes

If the hardware admits a unitary as the matrix on a hopping link, use zero diagonal blocks and forward links

```math
\omega\sqrt{j(M+1-j)}\, J_j,\qquad
J_j=U_j\exp[-i\tau(A'_{2j-1}+A'_{2j})].
```

Use the adjoint on the reverse link. The same proof with $F=0$ and $J_j$ in place of $U_j$ gives the exact first $j$ attempts conditioned on **any** occupied clock label $j$. Later registers are fresh. Each prefix has the intended exposure even away from $T$. A backward hop uncomputes a whole attempt, including any rejection. This construction localizes the work on each link to the sources, current registers and addressed target, subject to the physical cost of address control.

This assumes a more complicated interaction than linear source exchange. It can be approximated uniformly without knowing either dimension. Since $0\le P+Q\le2I$, $`\|G\|\le1`$. The blank-to-two-arm block then gives $`\|A'\|\le\sqrt2`$ on the full three-state apparatus with unrestricted sources. Truncating each exponential at degree $d$ incurs operator error bounded by

$$
\epsilon_d=\frac{(2\sqrt2|\tau|)^{d+1}}{(d+1)!}
$$

by Taylor's integral remainder along a unitary evolution. Keep the reverse link the exact adjoint of the approximation. The block row norm sum bounds the Hamiltonian error by $\omega(M+1)\epsilon_d$, so integration of the difference of the two evolutions gives a state-vector error at $T$ of at most $\pi(M+1)\epsilon_d/2$. This also bounds total variation for the joint readout including clock failure. At $\tau=2$, degree 32 suffices for $\epsilon_d<10^{-12}$. Products of operators within the link still have to be engineered. The approximation gives a finite algebraic prescription and no microscopic mechanism for those interactions.

## 5. Time, energy and memory

The final clock probability in either exact version is $\sin^{2M}(\omega t)$. A time offset $\Delta=t-T$ costs at most $M(\omega\Delta)^2$ in failure probability. In the linear version the exposure also changes. The overlap per blank between the two exposed states is $\cos(\rho g\Delta)$. By the product overlap and unitary invariance, the conditional trace distance at the final clock position is bounded by

```math
\sqrt{1-\cos^{4M}(\rho g\Delta)}\le\sqrt{2M}\rho\,|g\Delta|.
```

Add the clock failure bound for a joint readout. A common random read time can correlate the readiness events after averaging. In the sequential version the exact completed output is independent of that time. Even a uniform, unobserved time over a clock period gives a heralded completion probability $\binom{2M}{M}/4^M$ by integrating the clock law.

The logical dimension including coherent controls, excluding the sources and their physical embeddings, is $(M+1)2^k(162|\mathcal E|)^M$. Each attempt costs a nine-state bath, a nine-state archive, a coin and an address. The four-pair implementation needs $2M$ successfully prepared oriented blanks. If prepared by the independent heralding protocol in Carrier (archive file `../Inside-Comparison/Carrier.md`), each has yield $3(1-d_{\rm app}^{-2})/4$ at apparatus dimension $d_{\rm app}$. Supply and storage of the preparation flags cost extra. There is no reset in this accounting.

The largest bare link is bounded by $\omega(M+1)/2$. The linear device has $`\|H\|\le M\omega+2M\sqrt2 g`$ and launch energy variance $M\omega^2+2Mg^2\rho^2$ on the neutral blank inputs by the two commuting terms. The sequential device has norm $M\omega$. Keeping the total norm bounded at fixed exposure permits $g,\omega$ of order $1/M$ with transfer time of order $M$. The static total energy is conserved. Additional bare target splittings, work reservoirs, protection of the archived records and a physical observer that reads them need separate models. The prepared blanks, matched gains, fresh controls and specific reversible rule are explicit resources.

## 6. Numerical check

Run `python clock.py` with NumPy and SciPy. The script (archive file `clock.py`) uses $n=2,m=4$, two attempts on a three-bit target $110$, and independent uniform choices of adjacent edge and coin. Here $D=0.1$. It builds the full sparse linear clock in all 16 control sectors with the sources restricted analytically to neutrality. It compares the evolved amplitudes, including every archive, with a separate enumeration of branch amplitudes. The logical dimension across sectors is 2,519,424. The transcript (archive file `clock.txt`) gives final target probabilities $0.422288929,0.018834719,0.178689962,0.380186390$ on $000,011,101,110$ respectively, with all odd outcomes absent. Both constructions also pass an intermediate time check in one sector. These tests verify the finite models and the retained failures. They do not establish that nature selects this clock or collision rule.
