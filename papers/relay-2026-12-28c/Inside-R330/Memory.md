# A switch that leaves its own evidence

**R330 · Autonomous comparison in a finite quantum model · Written proof for review**

[Overview](README.md) · [Equations in code](compare.py) · [Results](compare.txt) · [Long records](Tape.md)

The earlier clock test asked someone to look halfway between readings and project onto a particular wave. Here a memory bit can be read in its ordinary basis. The interaction that writes it is always present.

## 1. The instrument

Let $A,B$ be finite Hermitian generators for two settings of a source. Take three orthogonal apparatus states $0,r,s$. The first is a starting position. The second leaves the source alone. The third changes it. Both $0$ and $r$ select $A$, and $s$ selects $B$. This is a coherent choice of setting on one system without copying its unknown quantum state.

Write $|\pm\rangle=(|r\rangle\pm |s\rangle)/\sqrt2$. Use

```math
 D=\mathrm{diag}(A,A,B)
   +g(|0\rangle\langle+|+|+\rangle\langle0|)\otimes I,
 \qquad P=|-\rangle\langle-|\otimes I.
```

Start a memory bit in ordinary state 0. With $|-\rangle_m=(|0\rangle_m-|1\rangle_m)/\sqrt2$, take one time-independent Hamiltonian in radians per tick

```math
 \mathcal H=D\otimes I_m+\kappa P\otimes|-\rangle_m\langle-|_m .
```

For a comparison vector $x=|0\rangle v$ the chance of ordinary memory state 1 at time $t$ is

```math
 p(t)=\tfrac14\|(e^{-itD}-e^{-it(D+\kappa P)})x\|^2 .
```

Expand the memory blank as an equal superposition of its two eigenmodes to obtain the formula. Mixed launches follow by purification. The positive couplings $g,\kappa$ are physical inputs. No prior knowledge of the two matrices is required.

## 2. A whole interval in which a difference cannot cancel

Let $\psi(t)=e^{-itD}x$ and $`I(t)=\int_0^t\|P\psi(s)\|^2ds`$. For $0<\kappa t<2$,

```math
 \boxed{p(t)\ge \tfrac14\kappa^2(1-\kappa t/2)^2 I(t)^2.}
```

Indeed, put $\phi(t)=e^{-it(D+\kappa P)}x$. The derivative of their overlap is $-i\kappa\langle\psi,P\phi\rangle$. Replacing $\phi$ by $\psi$ in its time integral gives $-i\kappa I(t)$. The norm distance of the vectors at $s$ is at most $`\kappa\int_0^s\|P\psi(u)\|du`$ by variation of constants. The error in the replacement is therefore at most

```math
 \frac{\kappa^2}2\left(\int_0^t\|P\psi(s)\|ds\right)^2
 \le\frac{\kappa^2t}2 I(t).
```

The change in overlap from 1 is at most the norm distance between the vectors, proving the claim.

If $A=B$ the two destination amplitudes are equal at every instant, $I=0$ and the bit never changes, regardless of time. Conversely, vanishing $I(t)$ implies equality of the two arm amplitudes throughout the interval. The remaining start and symmetric components must be $\cos(gs)e^{-iAs}v$ and $-i\sin(gs)e^{-iAs}v$ because the reference arm obeys the equation for $A$. Subtracting the two destination equations gives $(A-B)e^{-iAs}v=0$ whenever $\sin(gs)\ne0$. Analyticity implies agreement on the entire cyclic subspace. The converse follows by substitution.

**For every time in this open interval, and for a full-rank launch, the bit has positive probability of being set if and only if $A\ne B$.** An observed 1 rules out equality under these ideal assumptions. A single observed 0 is inconclusive. Equal isolated whole ticks are unnecessary for this assertion.

## 3. A size guarantee even for hidden full turns

Assume $e^{-iA}=e^{-iB}$ and use the maximally mixed internal launch. Set $T$ to any positive integer, $L=\pi/2$, $g=L/T$ and $\kappa=2/(3T)$. With $\delta$ from [the transfer test](Switch.md),

```math
 \boxed{T\le t\le 3T/2\quad\Longrightarrow\quad p(t)\ge(\delta/192)^2 .}
```

The signal can be small. The significance of this bound is that it is uniform over arbitrary dimension and energy magnitude once the spectral mismatch $\delta$ is specified.

### The integrated difference before attaching the memory

Use time $u=gt$. Write the physical components under $D$ as

```math
 e^{-itA}a(u),\qquad e^{-itA}b(u)/\sqrt2,\qquad e^{-itB}c(u)/\sqrt2 .
```

For $C(u)=e^{itB}e^{-itA}$ put $d(u)=(b-C^\dagger c)/2$. Then $`\|P\psi(t)\|=\|d(u)\|`$ and

```math
 ia'=b-d,\qquad ib'=a,\qquad ic'=Ca .
```

Use $v$ equal to a purification of the uniform state, with idle auxiliary factors implicit. If the term $d$ is suppressed in the first equation, the comparison solutions are

```math
 a_0=\cos u\,v,\quad b_0=-i\sin u\,v,\quad
 c_0=-i\int_0^u\cos s\, C(s)v\,ds .
```

Write $`\|h\|_2`$ for root mean square on $[0,L]$. Variation of constants gives
$a-a_0=i\int_0^u\cos(u-s)d(s)ds$.
It follows that each of $`\|b-b_0\|`$ and $`\|c-c_0\|`$ pointwise is bounded by $`\int_0^u \sin(u-s)\|d(s)\|ds`$, since cosine is nonnegative here. The latter has root mean square at most $`\|d\|_2`$ by Cauchy–Schwarz with weight $\sin(u-s)$ and integration in the opposite order. Hence

```math
 \|Cb_0-c_0\|_2\le2\|d\|_2+\|b-b_0\|_2+\|c-c_0\|_2
 \le4\|d\|_2 .
```

### Why no unobserved fast oscillation escapes

On a maximally entangled purification the vectors $(Q_E P_F\otimes I)v$ for distinct pairs of energies are orthogonal. This follows by cyclicity of trace and orthogonality within each spectral family. Their squared norms are $\mathrm{tr}(Q_E P_F)/\dim A$, using $\dim A$ for the internal matrix size. Only gaps $E-F=2\pi k$ can occur by equality of ticks. For gap zero the contribution vanishes. For a nonzero gap put $h=(E-F)/g=4kT$. Up to an overall phase the scalar residual is

```math
 R_h(u)=\sin u\,e^{ihu}-\int_0^u\cos s\,e^{ihs}ds
 =\frac{(h^2\sin u+ih\cos u)e^{ihu}-ih}{h^2-1}.
```

On this interval $\int\cos u\cos(hu)du=1/(1-h^2)$ and $\int\sin u\sin(hu)du=h/(1-h^2)$, both integrals taken from 0 to $L$. Thus

```math
 \|R_h\|_2^2=
 \frac{h^4/2+3h^2/2+2h^2(1+h^2)/(L(h^2-1))}{(h^2-1)^2}\ge\tfrac12 .
```

Summing gives $`\|Cb_0-c_0\|_2^2\ge\delta/2`$. Hence $`I(T)/T=\|d\|_2^2\ge\delta/32`$. Throughout the specified window $I(t)\ge I(T)$ and $1-\kappa t/2\ge1/2$, yielding the stated memory bound.

## 4. How the setting changes in the source example

For the paired source and private copy in R329, take the physical matched state with $X=Y$ as the start. Add a path label. The reference path keeps $X$ unchanged while the other flips $X$. Both are correlated with the path. Within each fixed $Y$ sector these three vectors give exactly the coordinates above. The $P$ coupling must be able to mix the two path states, including reversing the flip. This requires coherent physical access to the switch. A device restricted to watching $Y$ cannot perform it. No intervention on the internal three-position clock is required.

The [lower-frequency shift example](compare.txt) fires the bit with probability about 0.00314 at the first whole tick and 0.00754 at time 1.5. The simple transfer experiment has higher contrast at its prescribed time. The memory design instead offers a null signal that vanishes for **all** times. Calibration errors or an unwanted interaction that breaks the symmetry can also cause a signal. [A larger memory](Tape.md) addresses how often the record can be read long after launch.
