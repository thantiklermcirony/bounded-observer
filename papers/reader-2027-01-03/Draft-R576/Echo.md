# From finite return records to a wave law

**R576 · Comparing a reset walk with a coherent instrument**  
[Lean](Echo.lean) · [Compiler record](Echo-log.txt) · [Sharp timing tests](Poles.md) · [Finite realization](Realize.md)

## 1. A two-tick certificate

Let $U$ be any finite unitary, $J$ an isometry from a finite list of launches into the physical system, $P=JJ^\dagger$ and $R=2P-I$. Use $`\mathrm{Re}\,A=(A+A^\dagger)/2`$, $`\mathrm{Im}\,A=(A-A^\dagger)/(2\mathrm i)`$, $A=J^\dagger UJ$ and $`B=\mathrm{Re}\,U`$. Define

$$
 \Delta=\frac{I+\mathrm{Re}(J^\dagger U^2J)}2-\mathrm{Re}(A^2).
$$

The first term is the effect of comparing two ticks against an idle reference. The second requires an independent single-step measurement. Direct multiplication gives

```math
 \Delta=((I-P)BJ)^\dagger((I-P)BJ)+(\mathrm{Im}\,A)^2
       =\tfrac14((URU-I)J)^\dagger((URU-I)J).
```

For the first equality use $`(I+\mathrm{Re}\,U^2)/2=B^2`$ and subtract the square of $`\mathrm{Re}\,A`$. For the second use $U^\dagger U=I$ and $(URU-I)J=U(2JA-2BJ)$. The components in and perpendicular to the range of $J$ are orthogonal.

If $`\mathrm{tr}\,\Delta=0`$, then $A=A^\dagger$ and $BJ=JA$. Multiplying $UJ+U^\dagger J=2JA$ by powers of $U$ and compressing yields

$$
 J^\dagger U^nJ=T_n(A)\quad\text{for all }n\ge0,
 \qquad T_0=I,\quad T_1=A,\quad T_{n+2}=2T_{n+1}A-T_n .
$$

Conversely the $n=2$ matrix relation alone gives $\Delta=0$. Thus a single nonnegative trace test characterizes every compressed amplitude. [Echo.lean](Echo.lean) works with $4\Delta$ and verifies the sum of squares, trace condition, reflection criterion and all-tick equivalence. It does not reconstruct hidden parts of $U$.

The reflection criterion has a close predecessor in [Low and Chuang, qubitization, Lemma 8](https://arxiv.org/abs/1610.06546). Compare also [Choi's Schwarz inequality](https://doi.org/10.1215/ijm/1256051007), [Szegedy's quantized walks](https://arxiv.org/abs/quant-ph/0401053) and [spectral mapping for quantum walks](https://arxiv.org/abs/1401.0154). Our interest is the precise comparison available from an observation record.

## 2. When a classical comparison suffices

Suppose the output projections $Q_j$ sum to identity and $Q_jJ=J|j\rangle\langle j|$. Set $`p_{ij}=\|Q_j UJ e_i\|^2`$. Assume a positive normalized pilot $U J\sqrt\pi=J\sqrt\pi$. For each $i$, change the phase of only that component of the incoming pilot, first to $-1$ and then to $\mathrm i$. Require every output probability to remain the same on both tests.

At each destination write the untagged amplitude as $x+y$, with $x=\sqrt{\pi_i}Q_j UJ e_i$. Comparing its norm with those of $-x+y$ and $\mathrm i x+y$ gives both parts of $\langle x,y\rangle=0$. The untagged output is $\sqrt{\pi_j}Je_j$. Therefore

```math
 \sqrt{\pi_j}A_{ji}=\sqrt{\pi_i}\,p_{ij},\qquad
 (A^2)_{ii}=\sum_j p_{ij}p_{ji}.
```

This calculation does not require pairwise orthogonality of all arrivals. The coherent two-tick reference probability at launch $i$ is at least the probability of returning in two steps when every step resets at the observed port. Equality at every launch forces the whole amplitude recurrence and detailed balance $\pi_i p_{ij}=\pi_j p_{ji}$. Untagged terminal probabilities alone do not give the reference probability.

## 3. Direction from path marks

Now assume calibrated reciprocal path marks. A marked step $e:i\to j$ has probability $p_e$ and additive integer mark $r_e$. Reversed steps have the opposite mark and equal stationary flow. Characters $e^{\mathrm i k\cdot r_e}$ compare accumulated records, where $k$ is a tunable phase, not a supplied distance. Suppose the twist family has Hermitian compression

```math
 D_{ji}(k)=\sum_{e:i\to j}\sqrt{\pi_i/\pi_j}\,p_e e^{\mathrm i k\cdot r_e}.
```

This is an additional calibration. Tests at $k=0$ cannot establish it for all characters. First return to a type $o$ gives duration $T$, net mark $Z$ and transform $F_o(q,k)=\mathbb E[q^T e^{\mathrm i k\cdot Z}]$. For $`0<r<1`$ choose a bilateral geometric tick $N$ with probability $(1-r)r^{|N|}/(1+r)$ and put $q=2r/(1+r^2)$. Average the real return amplitude at $|N|$. The geometric series, the inverse compression inequality and first-return renewal give

$$
 C_o=(1-q)\langle Je_o,(I-q B(k))^{-1}Je_o\rangle
 \ge (1-q)\langle e_o,(I-q D(k))^{-1}e_o\rangle
 =\frac{1-q}{1-F_o(q,k)} .
$$

In fact the excess is $(1-q)q^2\langle l,(I-qB)^{-1}l\rangle$ with $l=(I-P)BJ(I-qD)^{-1}e_o$. Equality at one scale on every port suffices to kill the spill. For a single port take as many distinct scales as there are eigenvalues of $D$ with support at that port. The corresponding resolvent vectors span its cyclic space by the Cauchy determinant. A dark subspace can be missed.

## 4. Which part is needed at long wavelengths?

Assume a finite irreducible reciprocal base, an analytic unitary family, and $k=\epsilon u$. The [return calculation](Clock.md) gives the leading eigenvalue $1-\epsilon^2 u^\top H u+O(\epsilon^4)$ near zero, with $H=\mathbb E[ZZ^\top]/(2\mathbb E T)$. On the quotient by zero-variance directions, $2H$ is a positive form determined by return records. The mark group itself is supplied.

Let $P_0$ project onto the 1-eigenspace of $U(0)$, $g=J\sqrt\pi$ and $L(u)=-\mathrm i P_0 \partial_u U(0) P_0$ on this space. This pencil is Hermitian. With $(1-r)^2/(r\epsilon^2)=s$ fixed, the limit of $C_o$ is

$$
 \langle P_0Je_o,(I+L(u)^2/s)^{-1}P_0Je_o\rangle .
$$

The [resolvent proof](Poles.md) controls finite errors without smooth eigenvector choices inside the slow space. Check the zero-direction limit $\pi_o$. Then $P_0Je_o=\sqrt{\pi_o}g$ by the known overlap. Projection of $(U(\epsilon u)-I)Jf_\epsilon$ for the leading normalized eigenvector of $D$ gives $`\|L(u)g\|^2\le 2u^\top H u`$. The leading eigenvector tends to $\sqrt\pi$, and the derivative of the launch is killed by $P_0(U(0)-I)$. Hermiticity of $D(k)$ gives $\langle g,L(u)g\rangle=0$.

Write $m=2u^\top H u>0$. Strict convexity and monotonic decrease of $s/(s+x)$ show that the limiting reading attains $\pi_o s/(s+m)$ precisely when

$$
 L(u)^2g=m g .
$$

Check a basis and its pair sums, $d(d+1)/2$ directions, to obtain the identity everywhere by polarization. This is the straight-response input in the [dimension theorem](Direction.md). The limiting cosine response of the pilot follows. No global Lorentz symmetry, locality of a continuum quantum field, or universality across all forms of matter is established.

## 5. A false shortcut

A small two-tick defect near zero does not guarantee a single speed. Let two persistent unmixed branches have equal launch weights and scalar symbols $1-\beta(1-\cos k)$ with $\beta=1/4,3/4$. Each branch can be a two-dimensional rotation with that cosine. Choose the sine analytically near zero with the sign of $k$. Equivalently take two separate flip-flop lifts of a lazy symmetric walk, with the same launch weights. The one-step compression averages to the symbol with $\beta=1/2$. The compressed excess is the variance of the two cosines, of order $k^4$. Yet the limiting speeds differ. [Two randomly timed comparisons](Poles.md) stay separated by at least 0.01416182 from any single-speed fit with unit visible weight, in the worst of those two readings. They cost longer coherent runs as $k$ decreases.
