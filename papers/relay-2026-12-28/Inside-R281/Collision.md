# The least interaction compatible with two release times

**Daniel John Murray · The Bounded Observer · R281 · Research draft**

[Overview](README.md) · [Interactive calculation](index.html) · [Other controls](Controls.md) · [Replay](Checks.md)

A bank starts with two particles. Give it two chances to release them through identical contacts. How much interaction must the bank contain if we can see only what comes out? The answer depends on exactly what we promise about the source. Here the same gate acts twice. That promise lets the second contact measure part of the dynamics of the first.

## 1 · A falsifiable source

Take a low and a high fermion mode in the bank, of energies 1 and 3. Both start filled. The four possible bank energies are 0, 1, 3, 4, with one state each. At contact $i=0,1$ add fresh empty modes $A_i,B_i$ at the same two energies. Apply the same unitary to those modes and the bank, preserving particle number and the additive free energy. Departed modes never return. There is no extra memory, controller choosing between pulses at the two times, or unobserved record. The schedule and the supply of modes are external inputs. Use low-before-high order for the two particles and set the vacuum phase to one.

With a full bank write the outgoing amplitudes as $u,v,t,d$ for both leaving, A alone, B alone, neither. Their squared moduli are $x,y,z,w$. With a single remaining low or high particle the transfer amplitudes are $L,H$ and the probabilities are $l,h$. Recording occupations at the end gives this joint law.

| First contact ↓ / second → | Both | A only | B only | Neither |
|---|---:|---:|---:|---:|
| Both | 0 | 0 | 0 | $x$ |
| A only | 0 | 0 | $yh$ | $y(1-h)$ |
| B only | 0 | $zl$ | 0 | $z(1-l)$ |
| Neither | $wx$ | $wy$ | $wz$ | $w^2$ |

This is a necessary **and sufficient** population test. The first row empties the bank. With nothing emitted the bank returns to its initial ray, which forces the entire last row. The other rows determine the two single-particle probabilities wherever the row has positive mass. Conversely each of the specified unit columns is in a distinct number and energy block, so it extends to a single gate. In particular the two empty contacts have probability $w^2$ and a simultaneous late pair has probability $wx$. These can be checked without seeing the bank.

For coherent readout do not measure the first time destructively. In the one-of-each sector at the end, the matrix of amplitudes ordered by emission time of A and B is

```math
 M=\begin{pmatrix} u & v H \\ t L & d u \end{pmatrix},\qquad
 p=\lVert M\rVert_F^2=x+yh+zl+wx .
```

Every successful path ends in the same vacuum. The conditional concurrence for $p>0$ is $C=2|\det M|/p$. The table generally leaves the relative phase in the determinant undetermined. The exact range for fixed populations runs from $2|x\sqrt w-\sqrt{yzhl}|/p$ to $2(x\sqrt w+\sqrt{yzhl})/p$, since the two complex terms have independent relative phase. A detector or environment recording the time can destroy this coherence without changing the table. Use separate copies for the time and interference measurements.

## 2 · Minimum per use

Allow arbitrary passive, energy-preserving one-particle evolutions for free. Charge the quartic part $G(t)$ by its integrated spectral norm on the one-low, one-high sector of a **single contact**, in radians,

```math
 A=\int\lVert G(t)\rVert_{\rm op}\,dt/\hbar .
```

Any Hermitian matrix is allowed on this sector. Indeed the four pair creation operators $P_i$ for one low and one high all have the same energy increment. The operator $\sum G_{ij} P_i P_j^\dagger$ realizes the matrix and vanishes on vacuum and singles. This is a particular resource model. It assigns no cost to a one-particle swap or to scheduling.

Define

$$
 q=(\sqrt x,\sqrt y,\sqrt z,\sqrt w)^T,\qquad
 b(l,h)=(\sqrt l,\sqrt{1-l})^T\otimes(\sqrt h,\sqrt{1-h})^T .
$$

**Theorem.** Among gates reproducing the entire compatible occupation table the least per-use budget is

$$
 A_{\min}=\arccos\max_{l,h} b(l,h)^T q .
$$

Maximize only over probabilities undetermined by zero rows. With one free factor, contract the reshaped $q$ against the fixed vector and normalize the resulting nonnegative vector. If it vanishes every choice ties. With both free, use the top singular value of the reshaped matrix, attained by nonnegative vectors. Here the latter matrix is diagonal.

**Proof.** The one-particle actions are fixed by the singles up to phases and unobserved columns. With the two-body term removed, the full column has moduli $b$. In the interaction picture the norm of the generator is unchanged by passive conjugation. The angle between the passive and actual output rays cannot exceed the integrated norm, since their projective path length is the integrated energy standard deviation divided by $\hbar$. The largest possible overlap is at most $b^T q$ by the triangle inequality. This uses the usual [projective geometry of quantum evolution](https://doi.org/10.1103/PhysRevLett.65.1697).

For equality, choose passive columns real and nonnegative. In units $\hbar=1$ follow them with a unit-duration two-body pulse of matrix

$$
 G=i\theta(qb^T-bq^T)/\sin\theta,\qquad \theta=\arccos(b^Tq).
$$

Use zero at $\theta=0$. It rotates $b$ to $q$ and has norm $\theta$. The singles are unchanged. Apply this composite gate twice. This proves attainability even at the boundary. This minimization fixes the table alone. A measured complex amplitude matrix may cost more.

**Rare rows matter.** With $x=z=0$, $y=10^{-14}$, $w=1-y$, all of the A-only row transferring its high particle forces $h=1$. Every passive reference is then orthogonal to $q$, giving $\pi/2$. If that entire first row of A-only events were actually absent and $w=1$, zero would suffice. This is a discontinuity in exact population inference. Finite samples require minimizing over a joint confidence region. Never silently replace a small positive row by zero.

A less demanding bound uses only $x$, the split probabilities $p_1=yh,p_2=zl$ and $\epsilon=1-p$. Since

$$
 \epsilon=y(1-h)+z(1-l)+w(1-x)\ge w^2,
$$

we have $h\ge p_1/(p_1+\epsilon)$ and the analogous bound for $l$. Use zero for an indeterminate fraction. The triangle inequality through the both-out ray gives

```math
 A\ge\left[\arccos\sqrt{x}-
 \arccos\sqrt{\frac{p_1}{p_1+\epsilon}\frac{p_2}{p_2+\epsilon}}\right]_+ .
```

## 3 · Certain release forces a swap

If $p=1$, the loss identity forces $w=0$. There can be no simultaneous late pair. Entanglement requires $yz>0$, hence both single-particle transfers must be certain. Even without knowing the phases, this coherent model then gives

$$
 C=2\sqrt{yz}\le 1-x,\qquad A_{\min}=\arccos\sqrt{x}\ge\arcsin\sqrt C .
$$

Equality in the concurrence bound means $y=z$. A Bell pair requires exactly two equally probable split paths. The cost formula involving $x$ here assumes both split paths occur. When a split path is absent use the general formula.

For every target $0\le C\le1$ the inequality in terms of $C$ is sharp. First swap both orbitals into the outlets. In the four-dimensional contact basis use 0 for out and 1 for still inside on each arm. Couple $|00\rangle$ to $|s\rangle=(|01\rangle+|10\rangle)/\sqrt2$ with generator $\theta(|s\rangle\langle00|+|00\rangle\langle s|)$ for unit time. Apply that same swap and coupling at both contacts. The final matrix is

```math
 M=\begin{pmatrix}
 \cos\theta & -i\sin\theta/\sqrt2\\
 -i\sin\theta/\sqrt2 & 0
 \end{pmatrix}.
```

Thus $p=1$ and $C=\sin^2\theta$ for $0\le\theta\le\pi/2$. At $\pi/2$ the first contact releases exactly one particle in a coherent superposition of the two alternatives. The very same device must release whichever particle remains next time. No degeneracy of the residual energy was needed.

[Six-mode Fock calculation](collision.py) checks the signs, unitarity and energy conservation in 64 dimensions. [Table reconstruction](twice.py) exercises 1,220 compatible tables. [Other control models](Controls.md) show how changing the allowed interaction changes the price.

## 4 · Scope

These relations can disprove this repeated-contact source. Agreement does not establish that a natural emitter uses it. The two species, their energies, coherence, two opportunities, supply of fresh modes and access to time-bin interference have all been granted. In particular, a bank with no state degeneracy still remembers which energy it holds. Inferring a second hidden memory from the outgoing pair alone would overstate what the observation establishes.
