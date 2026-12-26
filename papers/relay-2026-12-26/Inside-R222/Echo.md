# A weak signal that becomes a large decision

**R222 · Matching lower bound and a work requirement**

[Guide](README.md) · [Upper bound](Feedback.md) · [Continuous energy restriction](Work.md)

## 1 · A family hidden in plain sight

Let $\tau=T/N$, use one port mode with red and blue labels, and fix $s\ge1$, $`0<w<1`$. Give each label its own orthogonal spectral sector. Its launched unit vector has squared weight $1-w$ at energy zero and weights $w/s$ at $s$ positive energies. For $j=s,\ldots,2s-1$ use

$$
 E_{rj}=(2j+1)\pi/\tau,\qquad E_{bj}=2j\pi/\tau .
$$

These specifications define an ordinary finite positive Hamiltonian and a two-dimensional port. Equivalently fix the port and rotate the Hamiltonian into that basis. The largest mean launch energy is $3\pi s w/\tau$. There are $2s+1$ distinct energies including zero. Write $k_r,k_b$ for the two return amplitudes. By (1) and orthogonality of the exponentials on $[0,2T]$,

$$
 p(t)=|k_r(t)-k_b(t)|^2/4,\qquad
 \bar p=\frac{w^2}{2s}. \tag{4}
$$

Use one exceptional spatial-mode and label combination in dimension $D=ad$ and let every other diagonal component follow the blue law. The traceless projection of the exceptional rank-one matrix has squared Hilbert–Schmidt norm $1-1/d$. Hence $\bar p=2(1-1/d)w^2/(Ds)$. The reader uses two labels on the exceptional spatial mode.

## 2 · Reflections

After each free interval $\tau$ apply the unitary $I-2VV^\dagger$, a sign reversal on the port alone. A final sign is immaterial to presence. For blue, the free step is identity. For red it is a reflection, with eigenvalues $+1$ at zero and $-1$ on the high band. In the plane of the zero-energy vector and the normalized high component the port direction is $(\cos\theta,\sin\theta)$ with $\sin^2\theta=w$. Multiplication of the two reflection matrices gives rotation by $2\theta$ up to a common sign. After $N$ steps the absence probabilities are

$$
 \Pr_r(\text{absent})=\sin^2(2N\arcsin\sqrt w),\qquad
 \Pr_b(\text{absent})=0 . \tag{5}
$$

The mechanism is the familiar rotation by a pair of reflections. [Brassard, Høyer, Mosca and Tapp](https://arxiv.org/abs/quant-ph/0005055) Here the reflection in the spectral sector is supplied by free evolution. Any common-label world must give one and the same absence probability for the two launches with this script. Choose between the two labels by a fair coin and retain that record. Score one for red and absent or blue and present. This single event has probability $1/2$ for **every** label-independent world and $1/2$ plus half (5)'s contrast here.

## 3 · The lower bound in all regimes

For $B,P>0$ put

```math
 v=\min\left\{N^{-2},\, B/N,\, \sqrt{rDP},\, (BDP/N)^{1/3}\right\},\quad
 s=\max(1,\lfloor v^2/(4DP)\rfloor),\qquad w=v/100 .
```

Omit the term with $r$ if unbounded. When $r\ge3$ the choice gives $2s+1\le r$ for a finite integer bound. Since $s\ge v^2/(8DP)$, the general-dimensional mean is at most $16P/10000$. Also $s v\le v+v^3/(4DP)\le5B/(4N)$, so $3\pi s N w\le B$. For $r=2$ use only zero energy for the blue sector and put the positive red energy at $\pi/\tau$. Then $s=1$ and (4) still holds because the difference has two orthogonal harmonics of weights $\pm w$.

Since $\sqrt w\le1/(10N)$, the sine in (5) has argument between $2N\sqrt w$ and $4N\sqrt w\le0.4$. The contrast is bounded below by a fixed positive multiple of $N^2 v$. This proves the lower order of (2) for any common-label comparator. All Hamiltonians here are fixed during each run. Optimizing over worlds for each $N$ is essential. The growing bands in this example are not the spectrum of a single fixed finite instrument as $N$ grows.

### A particularly clear regime

Set $s=N$ and $w=\sin^2(\pi/(4N))$. Then (5) gives perfect red versus blue contrast. The mean launch energy times $T$ tends to $3\pi^3/16$. Yet in dimension two (4) is asymptotic to $\pi^4/(512 N^5)$. The simple passive test needs order $N^5$ independent uniform-age launches for fixed probability of at least one flag. This concerns that specific test. Other spectroscopic protocols could have different costs.

## 4 · Where does the energy come from?

Use the original bands of section 1 and put $\Lambda=2\pi s N/T$. The positive energies lie between $\Lambda$ and $2\Lambda$. An exactly resolved red-versus-blue event by the prescribed sequence with $w=\sin^2(\pi/(4N))$ places the red particle in the direction orthogonal to launch in its two-plane. Its final energy expectation is $3\pi s N(1-w)/T$. The increase over launch is $3\pi sN(1-2w)/T$. For $s=N$ this is of order $N^2/T$ despite the original launch cost of order $1/T$. Any energy-conserving implementation needs an adequate source of work.

In fact other port controls cannot simply avoid that scale for this family. Suppose the whole trajectory has mean free energy at most $W$ and let $q=\min(1,W/\Lambda)$. The positive-energy sector has probability at most $q$. The port's overlap norm with that sector is $\sqrt w$. For any free interval, the change of the visible amplitude is at most $2\sqrt{wq}$ since the zero-energy part is fixed. This remains true with memory and bypass modes. By summing before the norm-preserving visible controls, the final visible state differs from identity propagation by at most $2N\sqrt{wq}$. Since the identity path remains fully visible, the probability of absence is at most twice this vector error. Thus even allowing access to the auxiliary memory, any outcome differs from the identity comparator by at most $8N\sqrt{wq}$. In particular at $w=\sin^2(\pi/(4N))$ a fixed positive advantage over that comparator requires $W$ of order at least $\Lambda$.

[Work](Work.md) treats a general spectrum under a mean-energy limit throughout. A restriction on the number of reflections alone misses this cost. [Ceiling](Ceiling.md) gives the sharp passive threshold at fixed positive trajectory budgets.
