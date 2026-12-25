# A stationary background can make one transfer block arbitrarily large

**[F] Proposed extension.** Replace the normalized trace in the layer decomposition by any full-rank density matrix stationary for both Hamiltonians. Does the raising block of the commutator still have norm at most $2J$ when the crossing interaction has norm at most $J$? The answer is no, even for a local projector and just two layers.

## Six dimensions suffice

Use a qubit and a qutrit. In units $J=1$ let $M\ge3$, and take

$$
H_0=I\otimes M(|1\rangle\langle2|+|2\rangle\langle1|)+V,\qquad
V=-(|12\rangle\langle00|+|00\rangle\langle12|),\qquad
H_1=H_0+I\otimes |2\rangle\langle2|.
$$

The crossing term squares to the projection onto the span of $|00\rangle,|12\rangle$. Its operator norm is exactly one. The within-layer term can be large as permitted by the model. For $0<\epsilon<1$ set

$$
|\psi\rangle=\frac{M|00\rangle+|11\rangle}{\sqrt{M^2+1}},\qquad
\sigma=(1-\epsilon)|\psi\rangle\langle\psi|+\epsilon I/6.
$$

The onsite and crossing terms acting on the numerator give $M|12\rangle$ and $-M|12\rangle$. Both Hamiltonians therefore annihilate the pure vector and commute with the full-rank state. The crossing term by itself does not commute with the state.

Give operators the inner product $\langle X,Y\rangle_\sigma=\mathrm{Tr}(\sigma X^\dagger Y)$. Let $P$ project orthogonally in this inner product onto all operators on the qubit tensored with identity. The commutator map $\mathcal L_i=[H_i,\cdot]$ is self-adjoint in this inner product by stationarity. Choose the local projector $A=|1\rangle\langle1|\otimes I$. For either Hamiltonian,

$$
\mathcal L_i A=Y=|12\rangle\langle00|-|00\rangle\langle12|.
$$

Here $PY=0$. The pure-state part of the inner product vanishes since $Y|\psi\rangle$ has qutrit index 2 and a qubit operator alone acting on $|\psi\rangle$ gives only indices 0 and 1. The tracial part vanishes since both qutrit factors in $Y$ are off diagonal.

Consequently the squared norm of $(I-P)\mathcal L_iP$ is at least

```math
\frac{\|Y\|_\sigma^2}{\|A\|_\sigma^2}=
\frac{(1-\epsilon)M^2/(M^2+1)+\epsilon/3}
     {(1-\epsilon)/(M^2+1)+\epsilon/2}.
```

At $M=10$ and $\epsilon=1/100$ the squared ratio is $59602/897$, so the ratio exceeds 8.15. Taking $\epsilon=M^{-4}$ makes the ratio grow asymptotically like $M$.

## What failed

The weighted norm of a local projector is small when its event is rare. Right multiplication by the bond can take that event to one carrying substantial weight. The stationarity of the total dynamics preserves the weighted inner product while leaving this effect possible for a single bond. If every crossing term separately commutes with the weight, left and right multiplication each have norm at most the bond norm and this obstruction disappears.

The example refutes a proposed transfer bound. It supplies no high-speed communication protocol. Normalizing the rare projector to unit weighted norm would require an operator norm growing like $M$. A bound proved by retaining the tracial transfer estimate and pricing the state separately is unaffected.

Run **python -B check.py** with assertions enabled. The [calculation](check.py) uses rational arithmetic for both Hamiltonians, all four prefix matrix units and five full-rank states. Floating point is used only to display ratios.
