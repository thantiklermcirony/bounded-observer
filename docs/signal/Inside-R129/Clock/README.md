[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R129/Clock/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Audit the lights using finite clock shifts

**Daniel John Murray · R129 · 25 December 2026**

[Four lights](../Meter/README.md) · [Countermodel for a finite menu](../Rival/README.md) · [Replay](../../../../papers/signal-2026-12-25/Inside-R129/Clock/check.py) · [Output](../../../../papers/signal-2026-12-25/Inside-R129/Clock/check.txt) · [Lean](../../../../papers/signal-2026-12-25/Inside-R129/Clock/Clock.lean) · [Dependencies](../../../../papers/signal-2026-12-25/Inside-R129/Clock/Clock-log.txt)

If both indicators in a region go dark together, the observer can mistake a frequent region for an infrequent one. A different source of evidence is the model's own spectrum. It gives a second way of measuring the residence ratio, independent of the four output channels. This test requires resolved spectral ranks and repeatable scalar perturbations. It is not free.

## A second prediction with different failure modes

Use the same [meter Hamiltonian](../Meter/README.md) and define $D=W-6$. On region $j=X,Y$ with left end $l_j$, set $B_j=64z^3(1-z)^3 I$ for $z=(a-l_j)/D$ in the unit interval and zero elsewhere. Its integral is $16D/35$ times identity. Add $t B_j$ to the Hamiltonian, one region at a time, with $0\le t\le8$. This adds a small scalar energy. It neither reads nor rotates a bit directly.

Order energies from the top, counting multiplicity. Take any rank $k$ starting with $|E_k(0)|\le1016$. For $`0<t_j\le8`$, define the **finite** rise $s_j=E_k(t_j)-E_k(0)$ for the indicated perturbation. Clock labels are the negatives of energies, so this is the fall in the corresponding clock label. Then

```math
 s_j=t_j\frac{16D}{35N\sqrt{v_j}}\,(1+e_j),
 \qquad v_X=U,\quad v_Y=1,\qquad |e_j|\le20/W .
```

The bound is uniform in rank. Distinct tracked ranks are allowed for the two shifts. No derivative is required as a measurement. Even the two strengths need not agree. They must be repeatable between source settings, or have a repeatable ratio.

With reference setting 0 and another setting $S$, form
$$
 Z_S=\frac{s_X(0)s_Y(S)}{s_Y(0)s_X(S)}.
$$
It agrees with $\sqrt{U_S}$ up to a multiplicative factor between $1/F$ and $F$, where $F=((1+20/W)/(1-20/W))^2$. This is the same normalized reciprocal as in the [light test](../Readout/README.md). A disagreement would challenge at least one calibration, reading mechanism or dynamical assumption. Both methods could share a mistaken source law.

## Why rank crossings are allowed

Min-max bounds give $0\le E_k(t+h)-E_k(t)\le h$ for $h>0$. Thus the chosen rank stays in band. The rank function is Lipschitz, hence absolutely continuous. At a fixed parameter let $E$ be that rank and $P_E$ its full spectral projection. For a unit eigenvector $v_h$ at the displaced rank,

```math
 \|(H_t-E)v_h\|\le2|h|,\qquad
 \frac{E_k(t+h)-E}{h}P_Ev_h=P_E B_j v_h .
```

The gap to the rest of the spectrum at **that point** is positive by compact resolvent. Consequently $`\|(I-P_E)v_h\|\to0`$. Along a subsequence the projected unit vectors converge to a unit vector in the eigenspace. Every limiting slope is therefore an expectation of $B_j$ in that eigenspace. This argument uses no uniform lower bound on the gap. It is the projection version of the [degenerate Hellmann–Feynman relation](https://arxiv.org/abs/1912.04876). It suffices to bound the expectation in every mode at every parameter and integrate where the derivative exists.

## Uniform expectation without a prepared direction

Use the [two-direction estimate](../Meter/Proof.md) for the actual incoming unit direction. The added bump changes $m$ by at most $4/P$, with variation at most $8/P$ and no overlap with other gates. Its integrated coupling costs at most $8/(4\cdot0.99P)$. The total transfer defect remains below $250/P$ on every prefix. Its scalar phase can be large and is kept exactly. The bump's logarithmic derivatives are bounded in magnitude by $12(9W/D)4/P$ and $[12(9W/D)+120(9W/D)^2]4/P$. The material inequalities are unaffected at the stated precision.

The two ideal directional norms are one for **any** incoming vector. On X, Y and the ramp the discrepancy in half-mass density from transfer is at most $(4\cdot250/P+2(250/P)^2)/\sqrt{0.99}$. Replacing $m^{-1/2}$ by $g_0^{-1/2}$ costs at most $600/P$. The sum is below $2000/P$. The interference integral on the ramp is bounded by $1/P$. On each plateau, split into its two monotone halves and integrate the phase by parts as in the meter calculation. With or without the bump as a weight, the ratio of amplitude to phase derivative is monotone on each half and at most $1/(4\sqrt2\cdot0.99P)$. With the bump weight this uses monotonicity of $z/(c+t z/(2P))$ for $c>0$. The interference cost per plateau is at most $2/P$.

It follows that the actual half mass differs from $N$ by at most $9W\cdot2000/P+40$, including the twelve short units. The weighted half mass differs from $16D/(35\sqrt{v_j})$ by at most $2000W/P+2/P$. Divide using $N\ge4.5W$ and $16D/(35\sqrt{v_j})>0.2W$ to obtain the relative bound $20/W$. This step needs no selection by tag or coherent control of the return. The [arithmetic](../../../../papers/signal-2026-12-25/Inside-R129/Clock/check.py) checks all budget inequalities.

## Cost and a limit that survives the audit

For $W=2^{30}$ and strengths from 1 to 8 every shift exceeds 0.02. An absolute error of $10^{-5}$ per endpoint energy gives at most 0.001 relative error per shift. Even with that error, the [computed intervals](../../../../papers/signal-2026-12-25/Inside-R129/Clock/check.txt) separate the original synthetic square root from an additive reciprocal **residence** law. The test uses ideal centres with allowance for both measurement and rival fit. It is conditional on correct identification of ranks. In a large room level spacings can be far smaller than that energy tolerance. Nothing here proves the required resolving power, preparation access, observation time or cost of locating all ranks. The frequency method is an independent consistency check under its stated physical access assumptions.

A rival can allow the ratio $t_X/t_Y$ to vary by setting or change how scalar energy couples to the source. More strongly, the [finite-menu construction](../Rival/README.md) applies even if these particular challenges are known in advance. A new bump after that rival is fixed tests a different logical claim.
