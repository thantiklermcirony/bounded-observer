# The passive scale for a costly return

**Daniel John Murray · The Bounded Observer · R222 · Analytical draft for independent review**

[Guide](README.md) · [Energy along the path](Work.md) · [Feedback](Feedback.md) · [Unrestricted example](Echo.md)

The high energies in the reflection example allow a large decision advantage at a passive probability of order $1/(DN^5)$. What happens if the mean free energy must stay bounded **throughout the experiment**?

For fixed positive energy budgets and unrestricted hidden frequencies the threshold for an advantage bounded away from zero is

$$
 \boxed{P\ \text{of order}\ \frac{1}{DN^3}.}
$$

Below that scale every allowed advantage vanishes. At that scale there are examples with a nonvanishing advantage, even when the trajectory ceiling equals the port ceiling. The new example reads a phase while keeping the occupation of a high band small.

## 1 · Precisely what is bounded

Use the model and comparator of [Feedback](Feedback.md) with time measured in units of $T$. The shifted free Hamiltonian $H\ge0$ below is dimensionless. The port isometry $V$ gives $K(t)=V^\dagger e^{-itH}V$. Write $K_1=K$, $K_0=\Pi K$ for its average over the $d\ge2$ internal labels, $D=ad$ for the original port dimension, and $R=K_1-K_0$. The passive bound is

```math
 \int_{-2}^{2}\|R(t)\|_{\rm HS}^2\,dt\le4DP .
```

The reader has one excitation, a finite auxiliary memory, optional zero-energy bypass modes and at most $N$ free intervals on any fixed grid $0=t_0\le\cdots\le t_N\le1$. It controls the accessible component coherently between intervals. Use the interaction picture of Feedback section 2 for common memory operations. A final event can score the accessible component and also read the memory in the absent branch. As in [Work](Work.md), assume the mean energy on all unit port inputs is at most $B$, and the mean energy on the actual trajectory of the chosen reader in each world is at most $A\ge B$, including just before and after every control.

Set $X=N^3DP$. With universal implicit constants we obtain, for every $0<\delta\le1$,

$$
 |\Delta\Pr|\ \lesssim\
 \sqrt{A\delta}
 +\sqrt{X\left(B+\frac{1+\log\min(N,1/\delta)}{\delta}\right)} .
 \tag{C1}
$$

This can be intersected with the upper bounds of Work. It has no finite-frequency assumption. In particular for bounded $A,B$ choose $\delta=\sqrt X$ when $`0<X\le1`$. Then the right side tends to zero as $X\to0$, uniformly in the grid, hidden dimension and port dimension. The zero case follows by letting $\delta$ decrease to zero.

Conversely for $N\ge512$ and $B>0$, readers and worlds exist with a difference at least a universal constant times

$$
 \min(1,B,\sqrt X).
 \tag{C2}
$$

They meet the trajectory constraint even at $A=B$. This lower bound also holds against any common-label world for the same event, with the energy checks made for the actual and specified comparison worlds. Equations (C1) and (C2) settle the scale for a nonvanishing advantage at fixed positive budgets. The sharp size of a **vanishing** advantage remains open.

## 2 · One filter per separation, with a bound on the total loss

Work in either world, suppressing its subscript. The following auxiliary evolution is a proof device. Put $L=\lfloor\log_2 N\rfloor$, and for $0\le l\le L$ define

```math
 h_l=\delta\,2^l/N,\qquad
 k_l(\lambda)=\mathrm{sinc}^2(h_l\lambda/2),\qquad k_{-1}=1,
 \qquad \mathrm{sinc}(x)=\sin(x)/x
```

with value one at zero. The identity $\mathrm{sinc}(2x)=\cos(x)\mathrm{sinc}(x)$ gives $1\ge k_0\ge\cdots\ge k_L\ge0$ pointwise. Embed the whole physical space isometrically in $L+2$ orthogonal copies by the map $J$ whose components are

```math
 (J\psi)_l=(k_{l-1}(H)-k_l(H))^{1/2}\psi\quad(0\le l\le L),
 \qquad (J\psi)_{L+1}=k_L(H)^{1/2}\psi.
```

Free propagation acts identically on the copies and commutes with this embedding. The new accessible isometry is $\widehat V=JV$. Controls act via this port and as the identity on its orthogonal complement. Without any further operation the embedded experiment reproduces the original exactly. Suppress memory identities throughout. A zero-energy bypass lives entirely in the last copy.

Choose an integer shift $z$ uniformly in $`\{0,\ldots,2^L-1\}`$. Immediately following interval $j$ and before the control or readout at $t_j$, set

```math
 m_j=\max\{l\in\{0,\ldots,L\}:2^l\text{ divides }j+z\}.
```

Apply the projection $P_{m_j}$ keeping precisely the copies indexed strictly above $m_j$. In the full isometric evolution move the discarded components to a fresh orthogonal space, called a sink, and subsequently leave them there. They are scored as absent, with the ordinary memory effect. The surviving vector in the copies is unnormalized. For any consecutive intervals the product of their projections is the projection indexed by the **largest** crossed level. In particular $J^\dagger P_lJ=k_l(H)$. This construction prevents convolution widths from adding up across all the interventions.

Compare the surviving vector to the original embedded path. Between projections their difference preserves its norm. At a projection $P$, if the original vector is $\psi$ and the incoming difference is $e$, the new difference is $Pe-(I-P)\psi$. Its squared norm is at most $`\|e\|^2+\|(I-P)\psi\|^2`$ by orthogonality. Thus for world $b$ the final error norm is at most $\sqrt{Z_b}$, with

$$
 Z_b=\sum_{j=1}^N
 \langle\psi_{b,j},(1-k_{m_j}(H_b))\psi_{b,j}\rangle,
$$

where $\psi_{b,j}$ are the **original**, unembedded physical states at those instants. The total probability sent to sinks is bounded by $2\sqrt{Z_b}$ by comparing the final surviving norm to one. Consequently the binary outcome changes by at most $4\sqrt{Z_b}$, including the sink contribution.

For each $j$, $\Pr(m_j=l)\le2^{-l}$. Uniformly in $\lambda\ge0$,

```math
 \mathbb E_z[1-k_{m_j}(\lambda)]
 \lesssim \sum_{l=0}^L2^{-l}\min\{1,(2^l\delta\lambda/N)^2\}
 \lesssim\delta\lambda/N .
```

The last sum splits at $2^l\delta\lambda/N=1$, with a geometric sum on each side. The spectral theorem gives $\mathbb E_z(Z_0+Z_1)\lesssim A\delta$. Fix one shift achieving at most that bound in the two worlds jointly. It costs $O(\sqrt{A\delta})$ to compare their original outcomes via the projected experiments. No energy hypothesis on the altered trajectories is required.

## 3 · Which return kernels enter the comparison?

For $`i<j`$ put $`l(i,j)=\max_{i<q\le j}m_q`$. An injection at $t_i$ reaches the accessible component at $t_j$ through

$$
 K_{b,l}(t_j-t_i)=V_b^\dagger e^{-i(t_j-t_i)H_b} k_l(H_b)V_b,
 \qquad l=l(i,j).
$$

Define $R_l=K_{1,l}-K_{0,l}$. Fourier transformation of the triangular density gives

```math
 R_l(t)=(g_l*R)(t),\qquad
 g_l(s)=h_l^{-1}\max(0,1-|s|/h_l).
```

For the projected comparison experiment let $x_0$ be its launched vector and $x_i=(C_i-I)y_i$ its later injections, with $y_i$ the incoming accessible vector after projection and $C_i$ the control there. Its row errors are

```math
 e_j=\sum_{i<j} R_{l(i,j)}(t_j-t_i)x_i .
```

The outcome difference between the two projected experiments is at most $`18\sum_j\|e_j\|`$ as in Feedback section 2. To see why that argument still applies, force the same injections in world 1. The update error at $j$ is bounded by $`2\|e_j\|`$, and the intervening free maps including sinks are isometries. For two propagated injections the whole-space inner product with a memory effect reduces to the instant of the later injection since these same free maps commute with memory. The earlier sink components are then orthogonal to the fresh injection. This gives exactly the intervening kernel just displayed. Diagonal terms with identical injection index use $\widehat V^\dagger\widehat V=I$ and cancel. Distinct indices at tied times still use the intervening projections. The accessible block and the memory-on-absence estimates are therefore unchanged. Bypass blocks have zero defect, and a memory identity preserves operator norms.

## 4 · Summing a row with irregular contacts

Fix $j$. As $i$ runs backwards from $j-1$, the level $l(i,j)$ never decreases. The injections in each nonempty level form a consecutive group of size $n_{jl}\le2^{l+1}$. For $`l<L`$ this follows because every $2^{l+1}$ successive intervals contain a higher cut. For $l=L$ use $N<2^{L+1}$. The group lag ranges have disjoint interiors, allowing ties.

Within a group partition its lags in $[0,1]$ into cells of width $h_l$, clipping the last at one and assigning each endpoint to a single cell. Denote the number of occupied cells by $c_{jl}$. For one occupied cell $I$ containing $n$ injections, every consecutive partial sum of those injections has norm at most

$$
 2+C_0\sqrt{nBh_l}
 \tag{C3}
$$

for a universal $C_0$. Indeed telescope outgoing minus incoming accessible vectors, as in Feedback. Endpoints contribute at most two. Across a free interval of length $s$ the accessible change is at most $\sqrt{2Bs}$ by the adjoint port estimate, which holds for $\widehat V$ as well. The intervening lengths sum to at most $h_l$. At an intervening projection $P_m$ with incoming surviving state $\phi$, the additional change is bounded by

```math
 \|\widehat V^\dagger(I-P_m)\|\ \|(I-P_m)\phi\|
 \le \sqrt{C_1 B h_l}\ \|(I-P_m)\phi\| .
```

Here $m\le l$, and the squared operator norm is bounded using $1-k_m(\lambda)\lesssim h_m\lambda$. The squared discarded norms sum to at most one over the whole path. Cauchy–Schwarz proves (C3), also for a partial sum including the initial launch.

Write $I^+$ for the cell enlarged by $h_l$ at each end. Summation by parts and the triangular-kernel estimate in Work section 3 bound the norm contributed by this cell by

```math
 C_2\left(h_l^{-1/2}+\sqrt{n B}\right)
 \left(\int_{I^+}\|R(t)\|_{\rm HS}^2\,dt\right)^{1/2}.
 \tag{C4}
```

In detail the supremum of $`\|R_l\|`$ on the cell plus the integral there of $`\|R_l'\|`$ costs at most $3h_l^{-1/2}$ times the displayed integral's square root, since $g_l$ and its weak derivative are bounded by $1/h_l$ and $1/h_l^2$. This also covers ties. All enlarged cells lie in $[-2,2]$.

Separate out cells whose enlargement exits the closed lag range of their own group. There are at most a constant number per level, even for a single-point range. Bound their integrals separately by $4DP$. Summing (C4) uses the geometric bounds $\sum_l h_l^{-1/2}\lesssim\sqrt{N/\delta}$ and $\sum_l\sqrt{n_{jl}}\lesssim\sqrt N$. All other enlarged cells overlap at most threefold almost everywhere, since those for different groups have disjoint interiors of their enclosing lag ranges. Cauchy–Schwarz and $\sum_l n_{jl}\le N$ now give

```math
 \|e_j\|\lesssim \sqrt{DP}
 \left(\sqrt{N/\delta}+\sqrt{NB}
 +\sqrt{\sum_l c_{jl}/h_l}\right).
```

Counting cells over **all rows** is essential. The lag span of group $l$ in row $j$ is at most $t_j-t_{\max(0,j-2^{l+1})}$. Summing these spans over $j$ costs at most $2^{l+1}$ because each free duration is counted at most that many times. Thus

```math
 \sum_{j=1}^N c_{jl}
 \le\min\{N2^{l+1},\ 2N+2^{l+1}/h_l\},
 \qquad
 \sum_{j,l} c_{jl}/h_l
 \lesssim \frac{N^2}{\delta}
 \big(1+\log\min(N,1/\delta)\big).
```

For the second bound use the first count up through $2^l\le1/\delta$ and a decreasing geometric series afterwards. Sum the row estimates by Cauchy–Schwarz over $j$, then include the projection error of section 2. This proves (C1).

## 5 · An echo that stays below the ceiling

Take $N\ge512$, $B,P>0$. Choose

```math
 \mathcal J=\{\lceil N/8\rceil,\ldots,\lfloor N/6\rfloor\},
 \quad s=|\mathcal J|\ge N/32,\quad
 b=\min\{1/32,\ B/(50\pi),\ \sqrt X/8\},\qquad w=b/N .
```

Use orthogonal sectors for the $D$ port basis vectors. In one exceptional mode and label, called red, the launch vector $v$ has squared weight $1-w$ at zero and $w/s$ at each energy $2\pi j$ for $j\in\mathcal J$. All other components, called blue, replace these positive energies by $2\pi(N-j)$. All weights and energies here refer to dimensionless time. By orthogonality of the distinct high harmonics, as in [Echo](Echo.md),

$$
 \bar p=\frac{2(1-1/d)w^2}{Ds}\le P .
$$

The mean launch energy is at most $2\pi Nw$. The comparison world on the selected spatial mode takes the mixture with weights $1/d$ red and $1-1/d$ blue in each label. It too has a realization with separate sectors of the displayed kind, now with the mixed spectral weights.

Use intervals of length $1/N$, a coherent bypass and the port reflection after each interval. Up to a common sign the step on the selected sector is

$$
 F=(2vv^\dagger-I)U,\qquad U=e^{-iH/N}.
$$

Indeed apply a minus sign on the port and bypass and identity on hidden states. Removing the common minus sign leaves the bypass fixed. The last control can be included in the readout. In the high sector the eigenvalues of $U$ are $e^{-i\theta}$ with $\theta$ in $[\pi/4,\pi/3]$ for red and the negatives for blue. Both ranges are separated from the resonant phase $\pi$ of the earlier example.

For any of these sectors, including the mixed one, write $p_\theta$ for the high weights summing to $w$. There is a root $|\omega|\le2w$ of

$$
 (1-w)\tan(\omega/2)+
 \sum_{\theta}p_\theta\tan((\omega-\theta)/2)=0 .
$$

On $[-2w,2w]$ the left side has derivative between $1/2$ and $1$ and its value at zero has magnitude at most $w/\sqrt3$. In the red sector that value is at most $-w\tan(\pi/8)$, so $\omega\ge w/3$. The blue root is its negative.

Put $z=e^{-i\omega}$. A normalized multiple $a$ of $(z+U)^{-1}v$ is an eigenvector of $F$ at $z$. Indeed the tangent equation is precisely $2\langle v,U(z+U)^{-1}v\rangle=1$, which gives the eigenvector identity directly. Every denominator has modulus at least one, and $`\|(z+U)^{-1}v\|\ge1/2`$. Thus the high projection $P_+$ satisfies $`\|P_+a\|\le2\sqrt w`$. Choose one zero-energy direction in each sector. Then

```math
 \|(I-aa^\dagger)v\|\le3\sqrt w,\qquad
 \|P_+F^k v\|\le5\sqrt w,\qquad
 |\langle v,F^k v\rangle-z^k|\le18w
```

for every integer $k\ge0$. The first inequality follows by splitting $v$ into its zero and high parts and using the angle of $a$ to the zero direction. The second propagates the orthogonal remainder unitarily. In the third, only the **squared** remainder weight enters the scalar return, since the eigenspace and its orthogonal complement are invariant.

The high probability therefore never exceeds $25w$ at the contacts. It is constant during each free interval. All high energies are at most $2\pi N$, so both actual and comparison trajectories have mean energy at most $50\pi Nw\le B$. Putting half the launch amplitude squared in a zero-energy bypass only reduces this cost.

Start in $(v+v_{\rm bypass})/\sqrt2$ and measure the projector onto $(v+i v_{\rm bypass})/\sqrt2$ after $N$ steps. Its probability is $|a_N-i|^2/4$ with $a_N=\langle v,F^N v\rangle$. The blue amplitude is the complex conjugate of the red one by using real initial components in their spectral bases. The red-minus-blue probability is therefore at least

$$
 \sin(N\omega)-18w
 \ \ge\ Nw/6-18w
 \ \ge\ Nw/12 .
$$

Here $\omega$ is the red root and $`0<N\omega\le2b\le1/16`$. Finally choose red or a blue label on that same spatial mode with equal probabilities, retain the choice and score a click for red or a non-click for blue. Every common-label world gives exactly $1/2$ for this event. The constructed world exceeds it by at least $b/24$. This proves (C2).

## 6 · A numerical check

For $d=2$, $A=B=5$, $b=1/32$ and the actual passive probability, the following direct iteration includes both pure sectors and the equal mixture. The energy column gives the largest sampled mean for a full signal launch, before dividing by two for the bypass. The advantage is the excess event probability over $1/2$.

| Intervals | $N^3D\bar p$ | Peak mean | Advantage |
| ---: | ---: | ---: | ---: |
| 512 | 0.022727 | 0.430855 | 0.015397 |
| 999 | 0.023228 | 0.430237 | 0.015413 |
| 2048 | 0.023256 | 0.431519 | 0.015426 |

```python
import numpy as np
for N in (512, 999, 2048):
    j = np.arange((N + 7)//8, N//6 + 1)
    s, b = len(j), 1/32
    w = b/N
    H = 2*np.pi*np.r_[0, j, N-j]
    U = np.exp(-1j*H/N)
    peak, click = 0, []
    for a in (1, 0, 0.5):
        p = np.r_[1-w, np.full(s, a*w/s), np.full(s, (1-a)*w/s)]
        v = np.sqrt(p)
        psi = v.copy()
        peak = max(peak, H @ p)
        for _ in range(N):
            r = psi*U
            psi = 2*v*(v @ r)-r
            peak = max(peak, H @ (abs(psi)**2))
        click.append(abs(v @ psi-1j)**2/4)
    advantage = (click[0]-click[1])/2
    assert peak <= 50*np.pi*b <= 5 and advantage >= b/24
    print(N, N**3*w**2/s, peak, advantage)
```

## 7 · Interpretation

The two mechanisms differ in what the reader accumulates. The original echo accumulates occupation in a resonant high band. Under a fixed mean-energy ceiling, the example here instead accumulates a relative phase from a band that remains weakly occupied. The hierarchical estimate establishes how small the passive signal can be while this or any other eligible reader still obtains a fixed advantage.

The result bounds the free excitation's mean energy in the two trajectories. It leaves the time, precision and apparatus energy needed for the reflections and phase reference as additional physical questions. It assumes neither a fixed common instrument as $N$ grows nor a finite cutoff uniform in $N$.
