# From return errors to a detectable record

**Daniel John Murray · Bounded Observer R440 · Written theorem for review**

[Guide](README.md) · [Repair](Repair.md) · [Exact laboratory](../Draft-R439/Room.md) · [R439 detector](../Draft-R439/Witness.md) · [Examples](repair.py) · [Transcript](repair.txt)

A small average error in the room can matter greatly on a chosen preparation. To transfer a detector bound we need to know which states reach the imperfect gates, what the detector reads and whether the same private device is used on every visit.

## 1 · The error in an event

Use the [repaired sector](Repair.md) $G$ of dimension $dm=N-k$, with projector $P$. Identify it with laboratory times private memory, of dimensions $d$ and $m$. Write $`\|\cdot\|_F`$ for the unnormalized Frobenius norm and $D$ for half the trace norm of the difference of states. Extend ideal gates unitarily on the unused sector, preserving $G$. The ideal run is supported in $G$.

For actual and ideal unitaries $A_j,B_j$ define the error on ideal input columns by $`e_j=\|(A_j-B_j)P\|_F`$. This counts leakage out of $G$. Let $\rho_j$ be the **current ideal marginal** on the register on which the gates act, just before call $j$. For a whole-room gate this includes private memory. For a laboratory-only error tensored with identity one can instead use the laboratory marginal and the smaller laboratory error matrix. A common external reference is allowed.

If the preparation distance is at most $b$ and the final effect differs on the ideal sector by at most $f$ in operator norm after compression, the difference in event probabilities is at most

```math
\Delta=b+f+\sum_j
\sqrt{\mathrm{Tr}[(A_j-B_j)^\dagger(A_j-B_j)\rho_j]}
\ \le\ b+f+\sum_j e_j\sqrt{\|\rho_j\|_\infty}.
```

The bound can always be capped at one. For the first inequality, purify the joint state just before one ideal gate. The norm of the difference of the two output vectors is the corresponding square root. It bounds trace distance even after discarding the purification. Replace one gate at a time with the ideal prefix already in place. The common later operations contract trace distance. Evaluate the effect discrepancy on the ideal final state. The second inequality uses $`\rho_j\preceq\|\rho_j\|_\infty P`$.

This argument permits coherent feedback. Include the control register in a controlled gate, or for blocks $A_{ja}-B_{ja}$ use the sum of their squared errors weighted by the corresponding **subnormalized** diagonal input blocks inside the square root. Coherences need no dephasing for this calculation. Any common interventions must keep ideal inputs inside the specified sectors. Resetting or concentrating a marginal can increase its largest eigenvalue. For closed unitaries on the entire room that eigenvalue is constant. A bound $`\|\rho_j\|_\infty\le\kappa/N`$ converts each whole-room cost to $`\sqrt\kappa\,e_j/\sqrt N`$.

For a launch with outside mass $\lambda=\mathrm{Tr}[(I-P)\rho] <1$, the normalized projected launch is within $\sqrt\lambda$ by projecting a purification. For a block diagonal launch this distance equals $\lambda$. Add the distance from that projected state to the required ideal preparation, including any unwanted correlation with private memory. The dimension fraction $k/N$ alone gives no state-specific promise.

**One exceptional sector.** On $M-1$ qubit blocks take $U=X,Z=Z_{\rm Pauli}$ and on the last take both identity. The normalized anticommutation defect is $2/\sqrt M$. The commutator word $ZUZ^\dagger U^\dagger$ acts as $-I$ on the good blocks and $+I$ on the last. Any exact qubit Weyl pair gives $-I$ everywhere. An equal coherent superposition of one good vector and one exceptional vector produces orthogonal outputs. This gives event error one with a suitable effect. The [numerical examples](repair.txt) also show coherent accumulation over long words.

## 2 · Calibrating the port interaction

Choose $d=2h$ and order the laboratory labels by workspace $a=0,\ldots,h-1$ and port bit $p$. The workspace matrix units on $G$ are
$$
E_{ab}=\sum_{p=0}^1 |2a+p\rangle\langle2b+p|\otimes I_m .
$$
Let $V$ be the same actual unitary on every visit, $`C=PVP|_G`$, and $`L=\|(I-P)VP\|_F`$. Write $`c_{ab}\ge\|[C,E_{ab}]\|_F`$. When $k=0$, $L=0$. Otherwise one may use $L^2\le k$ by row capacity or supply a sharper leakage test.

These commutator bounds follow from returns. Form $F_{ab}$ by replacing each matrix unit $|i\rangle\langle j|$ in the sum by
$$
U^i\left(d^{-1}\sum_{b'=0}^{d-1}Z^{b'}\right)(U^\dagger)^j.
$$
With repaired letters this polynomial preserves $G$ and restricts to $E_{ab}$. If $u,z'$ bound the whole-room Frobenius corrections to $U,Z$, telescoping powers gives the admissible choice

```math
c_{ab}=\|[V,F_{ab}]\|_F+
2\sum_{p=0}^1\big[(2a+2b+2p)u+(d-1)z'/2\big].
```

Indeed the repaired commutator compressed to $G$ equals $[C,E_{ab}]$, and commuting a correction with a unitary costs at most twice its norm. A proposed laboratory gate can likewise be checked against its own matrix-unit expansion, weighting the replacement costs by absolute coefficients. These calculations require the extra word returns. The Weyl residuals alone do not certify these gates.

The Frobenius orthogonal projection onto the workspace commutant is

```math
C_0=I_h\otimes\mathrm{Tr}_{\rm work}(C)/h.
```

It is a contraction since the second factor averages diagonal blocks of $C$. Expanding the squared commutators gives

```math
\|C-C_0\|_F^2=\frac1{2h}\sum_{a,b}\|[C,E_{ab}]\|_F^2.
```

In fact $\sum E_{ab}^\dagger E_{ab}=\sum E_{ab}E_{ab}^\dagger=hI$ and $\sum E_{ab}^\dagger C E_{ab}=hC_0$. Replace the singular values of the second factor by one, extending its polar part through any kernel. This gives a single unitary $V_0=I_h\otimes W$ on $G$ acting only on port and memory. The extra squared cost is at most $`dm-\|C_0\|_F^2=L^2+\|C-C_0\|_F^2`$ since $(1-s)^2\le1-s^2$. Projection error, polar correction and leakage are orthogonal. Hence

```math
\boxed{\ \|(V-V_0)P\|_F\le
\left(2L^2+h^{-1}\sum_{a,b} c_{ab}^2\right)^{1/2}.\ }
```

Here $V_0$ is extended arbitrarily on $G^\perp$. This identifies a nearby repeated port interaction. Selecting a particular noise law requires a further comparison.

## 3 · What the detector can rule out

Use the [R439 ring](../Draft-R439/Witness.md) with $\ell$ laboratory qubits, $d=2^\ell$, initially $|+\rangle^{\otimes\ell}$. Rotate by one before each of $n\ge\ell$ visits. Independent fair $I,Z$ on the port give the uniform state $I_d/d$ because distinct sites read parities of disjoint nonempty sets of independent signs. In the repaired alternative start with the same pure ring and independent private state $\sigma$ of rank $r$. The final ring state has rank at most $mr$ by decomposing the joint state into $r$ pure vectors and tracing over $m$ dimensions.

Let $S$ project onto this final ring support. The repaired probability of $S$ is one. The fair reference gives at most $mr/d$. Suppose the rotation and port bounds per use are $e_{\rm rot},e_{\rm port}$ in whole-room input-column norm and the readout on $G$ approximates $S\otimes I_m$ within $f$. Closed evolution gives $`\|\rho_j\|_\infty=\|\sigma\|_\infty`$. With the preparation allowance above, an actual event therefore differs from the ideal fair prediction by at least

```math
\boxed{\ \left[1-\frac{mr}{d}-b-f-
n\sqrt{\|\sigma\|_\infty}(e_{\rm rot}+e_{\rm port})\right]_+.\ }
```

For eight sites and $m=r=4$ the starting separation is $15/16$. For $r=1$ it is $63/64$. The effect may depend on the proposed device. Access to that effect or a uniform guarantee over all final effects is essential. If the reference experiment itself has a calibration error, subtract that too.

For this rank test alone there is a useful simplification. With $k=0$, a pure ring times $\sigma$ and unrestricted final ring effects, **any** closed whole-room unitary sequence leaves ring rank at most $mr$. One can test its actual support and omit both gate terms. With $k>0$ one can test the complement of the compressed support extended by zero outside $G$, provided the entire effect including that zero extension is calibrated. The stronger gate checks are needed to transfer a specified experiment and to justify the interpretation of a fixed port interacting with a separate memory.
