# How much hidden motion does the switch detect?

**R330 · Finite mathematical model · Proof for review**

[Calculation](weak.py) · [Saved output](weak.txt)

Two clocks agree at every whole tick. A permanent coupling lets a switch move between them during the tick. How much can it learn? In this model **the curvature of the transfer probability at zero coupling measures the time-averaged disagreement exactly**, even at one tick. Two nonzero strengths give an estimate with a controlled error. A different limit, keeping the total coupling fixed over many ticks, reveals more than that average.

## 1. One fixed Hamiltonian per run

Use dimensionless energies in units of $\hbar/\tau$ for a tick of length $\tau$. Let $A,B$ be finite Hermitian matrices of size $d$ with the same sampled unitary $e^{-iA}=e^{-iB}=U$. For an integer $n\ge1$ and $0<\kappa\le\pi/2$ set

```math
 H_0=\mathrm{diag}(A,B),\qquad X=\begin{pmatrix}0&I\\I&0\end{pmatrix},
 \qquad K=H_0+gX,\quad g=\kappa/n.
```

Start in switch arm 0 with internal state $I/d$. After $n$ ticks read arm 1. Denote its probability by $p_n(\kappa)$. The identity in the transfer fixes a correspondence between the two internal spaces and the model specifies relative arm energy offsets. A scalar on just one arm becomes physically observable when the arms communicate. A common offset remains irrelevant.

In the interaction picture the perturbation $V(s)=e^{iH_0s}Xe^{-iH_0s}$ has unit norm and period one. Indeed $e^{-iH_0}=I_2\otimes U$ commutes with both terms in $K$. The one-tick interaction unitary $T(g)=e^{iH_0}e^{-iK}$ therefore composes exactly to $T(g)^n$.

Write $P_E,Q_E$ for the spectral projectors of $A,B$, using zero for absent levels. Then

```math
 M=\int_0^1 V(s)\,ds=\begin{pmatrix}0&C^\dagger\\ C&0\end{pmatrix},
 \qquad C=\int_0^1 e^{iBs}e^{-iAs}\,ds=\sum_E Q_E P_E.
```

To see this, $Q_F P_E$ vanishes unless the two levels have the same sampled phase, since their ranges lie in eigenspaces of the same $U$. The remaining differences $F-E$ are integer multiples of $2\pi$. Integration leaves precisely zero differences. This argument permits degenerate energy levels and noncommuting generators inside a common sampled phase.

## 2. The measurable overlap

Define the deficit $D$ by the following equal expressions. The norm here is the Hilbert–Schmidt norm.

```math
 D=1-\frac{\mathrm{tr}(C^\dagger C)}d
  =1-\frac{\mathrm{tr} C}d
  =\frac1{2d}\sum_E\|P_E-Q_E\|_{\rm HS}^2
  =\frac1{2d}\int_0^1\|e^{-iAs}-e^{-iBs}\|_{\rm HS}^2\,ds .
```

Indeed $C^\dagger C=\sum_E P_E Q_E P_E$, so its trace equals the real trace of $C$. Expanding the squares gives the other identities. In particular $0\le D\le1$ and $D=0$ exactly when $A=B$. Merely agreeing on traces of powers of the separate Hamiltonians does not suffice.

### Two strengths at any fixed duration

For every integer $n$,

```math
 \frac12p_n''(0)=1-D,\qquad
 \left|\frac{16p_n(\kappa/2)-p_n(\kappa)}{3\kappa^2}-(1-D)\right|
 \le \frac{\kappa^4}{90}.
```

Here differentiation is with respect to the coupling area $\kappa$. At zero the arm-1 amplitude vanishes. Its interaction-picture derivative is $-iC$ since $n$ identical integrals cancel the factor $1/n$. Squaring and averaging over the launch proves the curvature claim.

For the error bound, let $Z=\mathrm{diag}(I,-I)$. Negating the coupling conjugates evolution by $Z$, so $p_n$ is even. Each order-$`j`$ derivative of the final unitary with respect to $\kappa$ has operator norm at most one. Differentiating inserts $j$ factors of $X/n$ between unitary segments in time order. The factor $j!$ cancels the ordered volume $n^j/j!$ after scaling. Since the probability is half of one minus the expected final $Z$, the product rule gives $|p_n^{(j)}|\le2^{j-1}$ for $j\ge1$.

Fit the even quartic through $0,\pm\kappa/2,\pm\kappa$. Its quadratic coefficient is the displayed estimate. Subtract this interpolant from $p_n$ and subtract a multiple of $x^2(x^2-\kappa^2/4)(x^2-\kappa^2)$ chosen to cancel the quadratic term. There are now at least seven zeros counting multiplicity, including at least three at zero. Repeated Rolle gives that multiplier as $p_n^{(6)}(\xi)/6!$. The quadratic coefficient error is at most $32\kappa^4/(4\cdot6!)$. Identical arms give $\sin^2\kappa$ and attain the leading constant as $\kappa$ tends to zero. Using only one strength gives error at most $\kappa^2/3$ for $p_n(\kappa)/\kappa^2$ by the fourth derivative bound.

These are bounds for exact probabilities. Simultaneous absolute sampling errors $u,v$ at half and full strength add at most $(16u+v)/(3\kappa^2)$ to the two-strength uncertainty. Decreasing the coupling without increasing the number of trials can lose precision.

### A check that survives imperfect agreement of the two ticks

The curvature calculation and its two-strength error bound still hold for arbitrary finite $A,B$ if the target $1-D$ is replaced by

```math
 L_n=\frac1d\sum_{E,F}\mathrm{tr}(Q_F P_E)
     \left[\frac{\sin((F-E)n/2)}{(F-E)n/2}\right]^2.
```

Use one at zero argument. The derivative now involves the average of $e^{iBs}e^{-iAs}$ over the full interval $[0,n]$. Its contributions $Q_F P_E$ for distinct ordered pairs are Hilbert–Schmidt orthogonal by cyclicity and orthogonality of spectral projectors. Integrating each phase proves the formula. The weights sum to one after division by $d$. Every unequal energy pair has a factor strictly less than one, so $L_n=1$ still requires $A=B$.

Without identical ticks use $D=\sum_{E\ne F}\mathrm{tr}(Q_F P_E)/d$ for the unmatched mass. For any known lower bound $\Delta>0$ on nonzero contributing energy separations,

```math
 0\le L_n-(1-D)\le D\min(1,4/(n\Delta)^2).
```

No such separation assumption is needed for the finite-time curvature. Exact aliases have all nonzero differences equal to whole turns on contributing pairs, so $L_n=1-D$ immediately. A very small detuning between otherwise coincident levels can instead keep $L_n$ close to one for many ticks. The uniform many-tick estimate below returns to the exact common tick premise.

## 3. The weak switch over many ticks

Let $s_j$ be the singular values of $C$. They lie in $[0,1]$ because $C$ averages unitaries. Then

```math
 p_\infty(\kappa)=\frac1d\sum_{j=1}^d\sin^2(\kappa s_j),
 \qquad
 |p_n-p_\infty|
 \le \frac{\kappa^3}{3n^2}+\frac{\kappa^4(2n-1)}{8n^3}.
```

This bound has no dependence on dimension, energy range or spectral gaps. The second-order rate uses the uniform internal launch.

**Proof.** The two endpoint unitaries $T_+=T(g)$ and $T_-=ZT(g)^\dagger Z$ give the same transfer probability after $n$ repetitions. For any unitary the squared Hilbert–Schmidt norms of opposite off-diagonal blocks agree, by comparing the norm of block row 0 with block column 0. Put $Y=(T_++T_-)/2$, $R=(T_+-T_-)/2$ and $E=e^{-igM}$. In operator norm,

```math
 \|R\|\le g^2/2,\qquad \|Y-E\|\le g^3/3 .
```

Both endpoints begin with $I-igM$. Their quadratic terms are the negatives of $g^2$ times the ordered and reverse-ordered integrals of $V(t)V(s)$ over one period, since $ZVZ=-V$. The average quadratic term is $-g^2M^2/2$. Taylor remainders after degrees one and two are bounded by $g^2/2$ and $g^3/6$ respectively for each endpoint and for $E$, by the unitary derivative argument above.

For $-1\le u\le1$ put $F(u)=(Y+uR)^n$. Each factor is a contraction by convexity. Thus $`\|F'\|\le n\|R\|`$ and $`\|F''\|\le n(n-1)\|R\|^2`$. For launch state $\rho$ use the scalar function

```math
 f(u)=\tfrac12\left(1-\mathrm{tr}(\rho F(u)^\dagger ZF(u))\right).
```

Only the endpoint values need represent physical probabilities. Both equal $p_n$. The product rule gives $`|f''|\le n(2n-1)\|R\|^2`$, so averaging the endpoint Taylor estimates costs at most half this bound relative to $f(0)$. Replacing $Y^n$ by $E^n$ costs at most $`n\|Y-E\|`$ by telescoping and contraction. The stated error follows. Finally $E^n=e^{-i\kappa M}$ splits in singular-vector bases into two-level rotations of angles $\kappa s_j$. This gives the formula for $p_\infty$.

### Cancelling the leading error with two durations

Keeping $\kappa$ fixed requires halving the coupling when doubling the duration. For $r=2\kappa/n<1$, define $R_0=1/(2\kappa)$ and $m=-\ln(2-e^{1/2})$. Then

```math
 \left|\frac{4p_{2n}-p_n}{3}-p_\infty\right|
 \le\frac{\exp(2m/R_0)\,r^4}{8(1-r^2)(1-r^2/4)} .
```

The prefactor can be large. This estimate is most useful at long durations.

For complex $|z|\le R_0$ the time-ordered series gives $`\|T(\kappa z)-I\|\le e^{1/2}-1<1`$. The logarithm series has norm at most $m$. Set $F(z)=\exp(\log T(\kappa z)/z)$, using the removable value $e^{-i\kappa M}$ at zero. On the boundary both $F$ and its inverse have norm at most $e^{m/R_0}$. Since $F(-z)=ZF(z)^{-1}Z$, the analytic function $\tfrac12(1-\mathrm{tr}(\rho F(z)^{-1}ZF(z)))$ is even. Indeed the transfer trace is unchanged by inverting $F$ by cyclicity and complementary block projections. At $1/n$ the function equals $p_n$. The function minus $1/2$ has modulus at most $e^{2m/R_0}/2$ on the boundary. Cauchy's coefficient bound and summing the surviving even terms with factors $(1-4^{1-j})/3$ for powers $2j\ge4$ give the inequality.

## 4. What the limit retains

The function $x\mapsto\sin^2(\kappa\sqrt{x})$ is increasing and concave on $[0,1]$. Its derivative is $\kappa^2\sin y/y$ for $y=2\kappa\sqrt{x}\le\pi$, decreasing by differentiation. The chord and Jensen bounds give

```math
 (1-D)\sin^2\kappa\ \le\ p_\infty\ \le\
 \sin^2\!\left(\kappa\sqrt{1-D}\right).
```

Commuting generators have only zero and unit singular values, attaining the left bound. A common singular value attains the right. For any $D>0$ the limit is strictly below identical-arm transfer. At $\kappa=\pi/2$ the upper bound approaches one with a quadratic shortfall in small $D$. At an interior area the shortfall is linear to first order.

**Composition through a third arm.** Write $C_{BA}=C$ and use $D_{BA}$ for the corresponding deficit. The isometry $J_Ax=\sum_E |E\rangle\otimes P_E x$ uses a common label space for the union of the spectra. Then $C_{BA}=J_B^\dagger J_A$. For a third generator $F$ with the same sampled tick,

```math
 C_{FA}-C_{FB} C_{BA}=J_F^\dagger(I-J_BJ_B^\dagger)J_A,
 \qquad
 \frac1d\|C_{FA}-C_{FB} C_{BA}\|_1\le\sqrt{D_{FB}D_{BA}} .
```

Here the norm is the sum of singular values. Split the middle projector into its square and use the Hilbert–Schmidt product bound. Each squared residual norm is $d$ times its deficit. Equality holds for $F=A$. In particular the direct overlap can be identity even when the two successive overlaps multiply to $C^\dagger C\ne I$. These products describe overlap maps. Coherently evolving several switches also requires their joint Hamiltonian.

## 5. Three examples and a limit of detection

**The 001 clocks.** In the energy basis take $A=\mathrm{diag}(-2\pi/3,0,2\pi/3)$ and $B=-2A$. These have the same sampled unitary and $C=\mathrm{diag}(0,1,0)$. Their transfer tends to $1/3$ at area $\pi/2$. At one, four and sixteen ticks the [computed probabilities](weak.txt) are 0.350842, 0.333431 and 0.333334. This uses the uniform launch specified here.

For a commuting sector with energy difference $2\pi l$, $l$ a nonzero integer, exponentiating the two-by-two matrix gives

```math
 p_{n,l}
 =\frac{\kappa^2\sin^2\sqrt{\pi^2 n^2 l^2+\kappa^2}}{\pi^2 n^2 l^2+\kappa^2}
 \ \le\ \frac{\kappa^6}{4\pi^4 n^4 l^4}.
```

The sine is bounded in modulus by the distance to $\pi n|l|$. Commuting lifts can therefore converge faster than the general estimate.

**Equal spectra with rotated eigenspaces.** On a two-level system use Pauli matrices and take

```math
 A=\pi(c\sigma_z+\sqrt{1-c^2}\,\sigma_x),\qquad
 B=\pi(c\sigma_z-\sqrt{1-c^2}\,\sigma_x),\qquad 0<c<1 .
```

Both arms have eigenvalues $\pm\pi$ and tick $-I$. Each matched pair of rank-one projectors has trace overlap $c^2$ by the Pauli product rule. Thus $C^\dagger C=c^2I$. At $c=1/2$ and $\kappa=\pi/2$ the limiting transfer is $1/2$, despite identical spectra and vanishing trace difference.

For a check on the rate, let $\omega_\pm=\sqrt{\pi^2+g^2\pm2\pi cg}$. The joint generator commutes with $\sigma_x\otimes\sigma_z$, and its square on the two sectors is $\omega_\pm^2 I$. On each sector $K(g)$ has trace zero and $K(-g)K(g)$ has trace $2(\pi^2-g^2)$. Expanding the two exponentials in $\mathrm{tr}(e^{inK(-g)}e^{-inK(g)})$ and using the equal opposite transfer traces yields

```math
 p_n=\frac12\left(1-\cos(n\omega_+)\cos(n\omega_-)
 -\frac{\pi^2-g^2}{\omega_+\omega_-}
   \sin(n\omega_+)\sin(n\omega_-)\right).
```

Expanding the square roots at $g=\kappa/n$ gives

```math
 \lim_{n\to\infty}n^2(p_n-p_\infty)
 =-\frac{(1-c^2)\kappa^2}{\pi^2}
 \left(\sin^2(\kappa c)+\frac{\kappa c}{2}\sin(2\kappa c)\right).
```

This is strictly negative. A general bound of smaller order than $1/n^2$ on the uncorrected probability is therefore impossible. At the values above the coefficient is about $-0.167381$. At 16 ticks the direct probability is 0.499347 and the two-duration estimate is 0.49999984.

**A rare change.** Take $A=0$ and give $B$ entries $2\pi,-2\pi$ on two directions and zero elsewhere. The trace difference is zero and the limiting transfer shortfall at $\kappa=\pi/2$ is $2/d$. Arbitrarily large opposite whole lifts on just those directions have the same limiting shortfall. The limit identifies disagreement without assigning its magnitude in energy units. It gives no uniform detection threshold for an arbitrarily rare change.

## Reproduction and scope

Run **python -B weak.py** with NumPy. The [replay](weak.txt) includes 432 probability checks across 24 triples of generators with degenerate sampled phases. It compares the overlap integrals, composition bound, two strengths and two durations, and tests the examples above. Its rounded spectral labels are only for the deliberately separated synthetic energies. A measured phase uncertain near a degeneracy cannot be assigned an exact energy label by that procedure.

These are written proofs and synthetic examples. They assume a calibrated coherent coupling and a maximally mixed internal launch. The main limit requires equal complete sampled unitaries. A lab must justify those premises and the reproducibility of the preparations. The controlled biases here exclude sampling and calibration error.
