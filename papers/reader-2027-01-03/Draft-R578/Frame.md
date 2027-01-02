# How many internal states can the launch actually reach?

**R578 · An independent test with an unknown ambient space**  
[Walk definition](Locality.md) · [Small audit](seedframe.py) · [Transcript](seedframe.txt)

Can a machine with unknown memory reproduce every test of this eight-state walk by borrowing hidden states? A short coherent test answers this for a single pure launch and stable controlled unitary gates. The instrument needs a reference setting that preserves the launch in a fixed phase convention. It needs neither a known internal dimension nor a separately certified passive qubit. It does need more comparisons than the [speed test](Transport.md), and it tests a specified target directly.

## A basis made from five settings

Let $g$ be a unit vector in a Hilbert space of any dimension, $V(k)$ a fixed unitary for every setting, and $V(0)g=g$. A common phase per tick can be removed. Compare histories of the same length using the programme readout in [Locality](Locality.md). The reference is $U_8(k)=U(k)\otimes I_2$ with the plus Bell launch $`g_*`$.

For each of the eight labels $i=(u,P)$ use $u=0,Q$ and $r_P=0,\pi e_x/2,\pi e_y/2,\pi e_z/2$. Prepare

```math
 w_i=V(u)V(r_P)g,\qquad b_i=U_8(u)U_8(r_P)g_* .
```

The reference columns $b_i$ are orthonormal. Indeed they are the plus Bell columns for $m_P$ and the minus Bell columns for $h m_P$ from the two pulse calculations in [Locality](Locality.md). Orthogonality follows from $\mathrm{tr}(m_P^\dagger m_R)/2=\delta_{PR}$. Write $B=[b_i]$, $W=[w_i]$. Their first columns are $`g_*,g`$.

1. Compare two-call histories to measure $G=W^\dagger W$.
2. Measure $C(k)=W^\dagger V(k)W$ with three calls by prepending the zero setting on the shorter arm. The reference matrix $A(k)=B^\dagger U_8(k)B$ is computed on paper.

If $G=I$, take $J=W$. More generally, if $G$ is positive definite take $J=WG^{-1/2}$. This is an isometry and $M(k)=J^\dagger V(k)J=G^{-1/2}C(k)G^{-1/2}$ is determined by the readings. No laboratory inverse gate appears.

## A scalar that pays for all missing amplitude

For normalized uniform measure $dk$ on the twist torus put

```math
 d=\int \left(1-\frac18\mathrm{Re}\,\mathrm{tr}\,[A(k)^\dagger M(k)]\right)dk.
```

Because $V(k)J$ and $JA(k)$ are isometries, expansion of their squared Hilbert–Schmidt distance gives

```math
 \int \|V(k)J-JA(k)\|_{\rm HS}^2 dk=16 d .
```

The integrand splits orthogonally into the squared error $`\|M(k)-A(k)\|_{\rm HS}^2`$ and the squared leakage $`\|(I-JJ^\dagger)V(k)J\|_{\rm HS}^2`$. Thus leakage averaged over an orthonormal input basis is at most $2d$. Parseval also bounds the integrated power of all displacements outside the reference support by $16d$ on the eight columns, since the reference has zero coefficients there. This claim assumes the torus settings have the physical meaning of translation phases.

With $G=I$ and $d=0$ the isometry $JB^\dagger$ sends the reference launch to $g$ and intertwines all gates almost everywhere. Strong continuity extends this to every setting, making the span of the eight prepared words the entire reachable linear space. Surjectivity of $A(k)$ onto its eight-dimensional space also excludes incoming leakage. The exact reachable action, including its passive record, then follows. Disconnected sectors remain unrestricted. If $`\|G-I\|_{\rm op}\le\eta<1`$, the initial state discrepancy after orthonormalizing is at most $`\|G^{1/2}-I\|_{\rm op}\le\eta/(1+\sqrt{1-\eta})`$.

The displayed identities use true overlaps. Sampling random settings probes the mean. Imperfect estimation of $G$ and $C$ needs separate error bars, especially near singular $G$. A small mean alone cannot bound the largest displacement, the worst angle, or a derivative. Any fixed finite list of settings can miss an additional continuous phase supported away from the list.

## Why the idle condition matters

Attach a clock with a unitary shift $S$ and start it in basis state $|0\rangle$. Use $\widetilde V(k)=U_8(k)\otimes S$ at every tick. All equal-length comparisons exactly reproduce the reference, since both histories carry the same clock state. Yet the zero setting advances the launch. Even a two-state clock makes the zero-tick and one-tick launches orthogonal. Equal-length overlaps alone cannot certify an idle launch, and using them to infer the entire ambient dynamics would fail. Either supply a stationary reference or restrict the conclusion to the tested comparisons.
