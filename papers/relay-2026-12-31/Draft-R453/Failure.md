# Why the obvious cutoff fails

**Daniel John Murray · Bounded Observer R453 · Worked counterexamples**

[Repair](Cap.md) · [Implementation](cap.py) · [Checks](cap.txt)

A Poisson bound on the number of jumps does not automatically bound the probability error made by turning off the dissipative generator at the last stored jump. The no-jump branch can continue changing the direction of the state. Here are two ways to see the problem.

## One marked event

In the basis $|0\rangle,|1\rangle$ let the active Hamiltonian be $B=(\pi/2)Y$, where $Y$ is the Pauli matrix, and take $S=2\pi |1\rangle\langle1|$ from the lowering jump $\sqrt{2\pi}|0\rangle\langle1|$. Start in $\psi=(1,1)/\sqrt2$. Then
$$
 (-iB-S/2)\psi=-(\pi/2)\psi,\qquad
 \langle\psi,e^{-iB}\psi\rangle=0.
$$
Ask for no mark and the final ray $e^{-iB}\psi$. The true probability is zero. The model that drops dissipation immediately at cap zero predicts one. This exceeds the allowed tail $1-e^{-2\pi}$.

## A laboratory-only final projection

Here even the source report is unnecessary. For $k=1$ or $2$ take $k$ initial stage states, an active two-level sector and an absorbing sink. Each stage jumps to the next at rate $R=10$, with the last stage jumping to $\psi=(1,3)/\sqrt{10}$ in the active sector. The second active basis state jumps to the sink at rate 10. All jumps use separate labels and are $\sqrt{10}$ times the indicated rank-one transitions. The first stage maximizes the departure slope since every jump has zero expectation there and $S\le10 I$. Take the centered drift to vanish.

The fixed laboratory Hamiltonian runs a $d=16$ level clock in the stages, with energies $2j\omega$, $`0\le j<d`$, $\omega=1.5$. It freezes that clock in the active sector and acts there as $B=\omega Y$. The clock starts with normalized amplitudes $e^{2ij\omega}/\sqrt d$. If the last stage jumps at $1-s$, its clock amplitudes then equal $e^{2ij\omega s}/\sqrt d$. In the active sector
$$
 (-iB-S/2)\psi=-4.5\psi.
$$
The true no-further-jump state retains its direction. The free state rotates.

Rephase the two $Y$ eigenvectors so $\psi$ has equal positive components in that basis. Accept only in the active sector. Project onto the two endpoints $(0,+)$ and $(d-1,-)$ and onto the normalized sums of $(j,-)$ and $(j+1,+)$ for $`0\le j<d-1`$. The equal amplitudes of each pair in the free motion make its acceptance one for every $s$. On the true branch the acceptance including survival is
$$
 e^{-9s}\left[d^{-1}+(1-d^{-1})\cos^2(\omega s)\right].
$$
The sink never passes. The density for the $k$-th jump in the delay variable is $10^k(1-s)^{k-1}e^{-10(1-s)}/(k-1)!$. Integration gives the following values rounded for display.

| Cutoff | True | Free after cutoff | Difference | Tail limit |
|---|---:|---:|---:|---:|
| 1 | 0.00036037 | 0.99995460 | 0.99959423 | 0.99950060 |
| 2 | 0.00219698 | 0.99950060 | 0.99730362 | 0.99723060 |

The comparison can also be decided without relying on floating-point quadrature. Divide the true probability by $e^{-10}10^k/k!$. The ratio is

```math
 \frac{17}{32}I_k(1)+\frac{15}{32}\mathrm{Re}\, I_k(1+3i),
 \qquad
 I_1(z)=\frac{e^z-1}{z},\quad I_2(z)=\frac{2(e^z-1-z)}{z^2}.
```

The tail bound fails precisely when this ratio is below one. The [rational check](ratio.py) bounds it using the exponential series and a geometric majorant for the omitted terms. [Transcript](ratio.txt). The large rates in these examples make the excess small. The sign is the issue. The repaired channel mixture in Cap gives a common positive subchannel and avoids this inference.
