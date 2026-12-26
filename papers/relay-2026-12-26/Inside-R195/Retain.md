# Can a second reader still find the result?

**Daniel John Murray · R195 · A reversible memory with an explicit retention interval**

[Guide](README.md) · [Original four-site device](Readout.md) · [Finite matrices](retain.py) · [Results](retain.txt)

A pair of outputs can give an exact probability ratio while spending most of the time empty. Here two equal storage paths make an output highly likely, preserve the ratio and let a second reader check the first. All steps run under one fixed Hamiltonian. The rigorous bound uses very large paths. The small simulations illustrate behavior at selected times only.

## 1 · The apparatus

Use the identical specimens and common background of the [twin measurement](Readout.md). Replace each output by a path of $L$ sites, with its first site connected to the junction as before. Give every further link hopping energy $g>0$. Degenerate memory positions carry no additional bare energy. The physical reading asks **which path**, without resolving a location within it. The two paths have the same free dynamics. Start with both empty.

Work in units where $g=1$ and time is measured in $\hbar/g$. For a fixed reference label $j$, change coordinates at the launch site by $U$. Since the background commutes with the links, it contributes only a common phase in the occupied block. Each resolved outgoing mode $i$ now starts its own chain with amplitude $U_{ij}$. All probabilities below for that mode are conditional on resolving it and assume nonzero support. In a permutation exchange there is exactly one such output for each input.

Set $z=(a_i-a_j)/g$, $d=z^2$ and $a=\sqrt{1+d}$. The junction couples to the two paths along the unit vector $b=(1,z)/a$. The orthogonal combination never receives the launch, and both paths propagate identically. Thus the occupied combination follows a single chain with sites $0,1,\ldots,L+1$ and links

$$
 1,\quad a,\quad 1,\quad 1,\quad\ldots
$$

The first two sites are the launch and junction. The last $L$ sites are the stored signal. A measurement at any time with nonzero yield gives path probabilities conditional on storage equal to $1/(1+d)$ and $d/(1+d)$. This remains exact with arbitrary common timing uncertainty, conditional on an identified pair and equal detection efficiencies. It takes no nonlinear couplings to the energy labels.

Suppose all $|z|\le 1/2$. The hopping norm is at most $1+\sqrt{5/4}<2.2$ by the maximum absolute row sum in the reduced blocks. Adding $2.2g I$ to the interaction suffices to put it above zero including empty combinations. This shift is common to every program. The bare energy of both specimens is conserved. There are $2+2L$ marker positions per joint mode. The launch needs a fresh localized state. No bath, irreversible erase or feedback is assumed.

## 2 · Bounds for the finite apparatus

Write $`\eta=4\,2^{-L}`$. For $`0<s\le t\le L/12`$, let

$$
 h_s=53/s+\eta,\qquad r_s=75/\sqrt{s}+2\eta .
$$

If $h_s<1$, the probability of finding the result stored at time $s$ is at least $1-h_s^2$. Perform an ideal projective read of the path at $s$. Conditional on either nonzero path outcome, the probability that another such read at $t$ fails to return the same answer, **including disappearance**, is at most

$$
 \frac{(2h_s+r_s)^2}{1-h_s^2}.
$$

For example $L=24{,}000{,}000$ guarantees storage probability above 0.99999999 and conditional change below 0.0057 throughout $10^6\le s\le t\le2\cdot10^6$. This is a conservative sufficient size. The [simulation](retain.txt) uses 96 sites per path and samples particular times. It checks every changed state by explicit second evolution after the first projection.

## 3 · How long the first two sites remain nearly empty

First let the chain extend indefinitely. This is a calculation aid. The uniform tail's endpoint resolvent solves $m=1/(\zeta-m)$, with $m\sim1/\zeta$ at infinity. Eliminate the tail then the junction by block inversion. The launch resolvent is

$$
 G_{00}(\zeta)=\frac{\zeta-a^2m}{\zeta(\zeta-a^2m)-1},\qquad
 \zeta=m+1/m .
$$

Multiplying the denominator by $m^2$ gives $D=1-d(m^2+m^4)$. On the physical sheet $|m|\le1$ so $|D|\ge1-2d\ge1/2$. In particular there are no external poles. On the upper rim of the band write $E=2\cos\theta$ and $m=e^{-i\theta}$. The discontinuity gives the launch probability density

```math
 \rho(E)=-\frac{\mathrm{Im}\,G_{00}(E+i0)}{\pi}
 =\frac{(1+d)\sin\theta}{\pi |D|^2},\quad -2<E<2 .
```

Indeed $`\mathrm{Im}\,G_{00}=a^2\mathrm{Im}\,m/|\zeta(\zeta-a^2m)-1|^2`$ on this rim. The resolvent is analytic off the band and bounded at its ends, so integrating around the cut recovers the whole measure. These are standard methods for Jacobi operators with a finite perturbation. For related spectral theory see [Iantchenko and Korotyaev](https://arxiv.org/abs/1004.2664). Here the calculation is specific to the two changed sites.

The total variation of $\rho$ is at most

$$
 C=\frac{1+d}{\pi}\left(\frac{2}{(1-2d)^2}
       +\frac{24d}{(1-2d)^3}\right)<23 .
$$

Differentiate in $\theta$ and use $|D'|\le6d$, with both sine and absolute cosine integrating to 2 on $[0,\pi]$. The launch amplitude is the Fourier transform of $\rho$. Since the first link has strength one, the junction amplitude is the transform of $E\rho$. Integration by parts bounds these two amplitudes by $C/t$ and $(1+2C)/t$. Their joint norm is below $53/t$.

Write $y(t)$ for the occupied tail vector alone and $W$ for the propagator of the tail detached from the junction. From $s$ onward, the difference $y(t)-W(t-s)y(s)$ is the time integral of the junction amplitude driving the first site with strength $a$. The endpoint density of the detached tail is $\sin\theta/\pi\le1/\pi$, from the same function $m$. Thus the squared norm of that difference is bounded, by the spectral measure and the Fourier integral identity of Plancherel, by

```math
 2a^2\int_s^t|\psi_1(r)|^2 dr
 \le 2a^2\,47^2/s < 75^2/s .
```

This controls all later times on the infinite chain. Taking the absolute integral of $1/r$ alone would give a much weaker estimate.

## 4 · End of the path and disturbance by the first reader

Embed the finite path into the infinite one with zero entries beyond its end. Any product of less than $L$ nearest-neighbor hops from the launch agrees on the two paths. This still holds with an intervening projection to the storage sites and a later evolution with the tail detached. Expand the two evolutions in power series, group by total number $k$ of hops and use the binomial formula. For total time $t$ the omitted norm in comparing the two paths is at most

```math
 2\sum_{k\ge L}\frac{(2.2t)^k}{k!}\le4\,2^{-L}
```

since $k!\ge(k/e)^k$ and $2.2e/12<1/2$. The first-two-site norm is therefore bounded by $h_s$ at both times. The finite tail difference is bounded by $r_s$, using one such error for each term.

Now project onto one of the physical paths with projector $P$. Write $\psi=e+b\otimes y$, with $e$ the launch and junction part, and $`P b=f b+\sqrt{f(1-f)}\,b_\perp`$ on the two-path factor for an appropriate orthogonal unit vector. Here $f$ is the conditional probability of that path. The orthogonal combination propagates with the detached tail Hamiltonian. Let $V$ be the full propagator in the resolved block. Comparing the projected and unprojected histories gives

```math
 \|V(t-s)P\psi(s)-P\psi(t)\|
 \le f(\|e(s)\|+\|e(t)\|)+\sqrt{f(1-f)}\,r_s .
```

The part parallel to $b$ follows by subtracting $f e(s)$ before evolving and adding $f e(t)$ afterwards. The other part is exactly the detached tail difference. Squaring this bound and dividing by $`\|P\psi(s)\|^2=f(1-\|e(s)\|^2)`$ proves the stated conditional error, since $P\psi(t)$ has no component outside the chosen path. No lower bound on $f>0$ was needed. Rare outcomes can still cost many launches.

## 5 · Write two separate registers

A reader need not gather a whole path. Add two degenerate three-state registers, each initially blank. On the link entering path 1 translate both register values by one modulo three. On the entrance to path 2 translate both by two. Use the inverse translation on each return link. There are no other register couplings. These are fixed matrix elements in the Hamiltonian, with a simultaneous coupling to the two registers at the junction.

Let $J$ append $|00\rangle$ at the launch and junction, $|11\rangle$ on the first path and $|22\rangle$ on the second. The enlarged hopping matrix $K'$ satisfies $K'J=JK$ and is unitarily equivalent to $K\otimes I_9$ by site-controlled translations. The shift in section 1 is sufficient in the full space. On the prepared subspace an ideal measurement on either register alone acts exactly as the corresponding path projector, and its conditioned state stays within that subspace. The first reader can use the first register and the later reader the second. They agree exactly if read together. This copies an outcome label in one specified basis. It does not copy an arbitrary unknown quantum state.

The registers use fresh low-entropy states, and the links can unwrite them. Their bare energy is constant. Reading the labels need not commute with the entrance hopping. The calculation models the two projective questions, leaving any further measuring instruments and erasure outside its scope. The [replay](retain.py) includes the entire register tensor product and the conditioned evolution.

## 6 · Why this condition matters

A strong coupling can trap part of the signal near the input. At $d=1$, $D=1-m^2-m^4$ has real zeros with $|m|<1$. Two bound states then carry about 0.10557 of the launch weight altogether. The replay compares the missing continuum weight to the two outlying eigenstates of a long finite chain.

The interval result assumes equal path dynamics, a localized launch, a known coupling range, and a read of the path label or one of its two register copies. A detector that resolves individual sites may disturb subsequent propagation much more. The proof uses ideal projections as the read model. The energetic cost of implementing those projections, the synchronization needed to be in the broad window, a durable record outside the device, spatial locality of the coupling to the specimen and the reset of the marker remain physical requirements. This finite construction eventually allows returns.
