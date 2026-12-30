# How many clock rates keep the detector ready?

**Daniel John Murray · Bounded Observer R434 · 30 December 2026 · Written proof for review**

[Guide](README.md) · [Detector](Gate.md) · [When to stop](Count.md) · [Exact calculation](menu.py) · [Transcript](menu.txt)

A detector inspected at the same unknown time on every trial can repeatedly miss its chance. Randomly changing the rate between trials helps. **Thirty-two settings suffice for a green probability above one in sixteen throughout a window spanning a factor of 65,535 in time.** There is a cost in calibration, and every finite list eventually has poor times.

## 1. The readiness question

Fix a scale $\tau>0$ and assume every shared inspection time is in $[\tau,L\tau]$ with $L\ge1$. Set $s=t/\tau$ and $x=g\tau$. Use a finite list of dimensionless rates $1\le x_j\le2$ with fixed probabilities $w_j$. Choose the index afresh **independently of the current wait given the past**. Previous trials can influence the wait. Keep the chosen rate constant and matched between the detector and its references within the trial. For the [local spin version](Local.md), also respect its independence requirement for the axis.

The conditional green probability at scaled time $s$ is
$$
 R(s)=\sum_{j=1}^m w_j f(x_j,s),\qquad f(x,s)=\sin^4(2xs).
$$
The wait needs no recorded timestamp. Its range and independence are supplied. If an inspection can depend on the setting, it can target a zero of each selected rate separately. For example $s=\pi/x_j$ always lies in $[1,\pi]$ and gives zero.

**Theorem.** The fewest distinct rates for $R(s)\ge1/16$ on $[1,L]$ is $\Theta(\log(2+L))$. The lower bound allows arbitrary weights. The upper bound admits a uniform draw from a table with repeated entries. The rate band stays fixed as the window grows. The order is sharp for the number of rates. No claim is made that the displayed constants or the example size are optimal.

## 2. Sufficiency by sampling a table once

First average a rate $x$ uniformly on $[1,2]$. The fourth-power identity gives

```math
 \int_1^2 f(x,s)\,dx
 =\frac38-\frac{\sin(8s)-\sin(4s)}{8s}
        +\frac{\sin(16s)-\sin(8s)}{64s}
 \ \ge\ \frac3{32}\qquad(s\ge1).
```

Since $|\sin^3 u\cos u|\le3\sqrt3/16$, we have $|\partial_s f|\le6$ and $|\partial_x f|\le3s$ in the rate band.

Take $N=1+\lceil384(L-1)\rceil$ equally spaced grid points including the endpoints, or just $1$ if $L=1$. Choose $m$ independent uniform rates. At a fixed grid point the probability that the table mean falls below its expectation by more than $1/64$ is at most $\exp(-m/2048)$. Indeed a centered variable of range length one has log moment generating function at most $z^2/8$, since its second derivative is the variance under exponential tilting and is at most $1/4$. Apply the exponential bound to the sum and optimize $z$. A union bound gives simultaneous success with probability at least $1-\eta$ for
$$
 m\ge2048\log(N/\eta),\qquad 0<\eta<1.
$$
Every $s$ lies within $1/768$ of a grid point. The extension to the whole interval loses at most $1/128$. Rounding each rate to the nearest multiple of $2^{-b}$ for $2^b\ge192L$ costs another $`3L\,2^{-b-1}\le1/128`$. Consequently the rounded table has
$$
 R(s)\ge 3/32-1/64-1/128-1/128=1/16 .
$$
Equal rounded entries may be combined by adding their probabilities. This argument proves existence of a fixed table. Its design probability $\eta$ is separate from the error budget in a later detector experiment. Section 4 verifies a particular table deterministically.

## 3. Necessity, precision and recurrence

Use simultaneous approximation in its elementary pigeonhole form. For any integer $Q\ge2$, place the $Q^m+1$ vectors

```math
 \big(\{2 k x_j/\pi\}\big)_{j=1}^m,\qquad k=0,\ldots,Q^m
```

into $Q^m$ equal half-open boxes in the unit cube. Subtract two indices in one box. Their positive difference $q\le Q^m$ makes every $2q x_j$ strictly closer than $\pi/Q$ to a multiple of $\pi$. Thus $R(q)<\sin^4(\pi/Q)$. At $Q=6$ this is strictly below $1/16$. A successful table must have $L<6^m$, proving the lower bound along with $m\ge1$. The same reasoning works for any fixed positive threshold by increasing $Q$.

Replace $x_j$ in the argument by $M x_j$ for an arbitrary positive integer $M$. Some $s\in[M,M Q^m]$ then has the same small upper bound. Taking $M$ and $Q$ arbitrarily large shows that every fixed finite table has arbitrarily late near-blind inspections. Exact commensurability is unnecessary.

There are separate precision limits.

* **Common dyadic grid.** If $x_j=k_j2^{-b}$ with integers $k_j$ and $b\ge0$, every setting vanishes at $s=\pi 2^{b-1}\ge1$. Necessarily $2^b>2L/\pi$. Together with Section 2 this gives $\log_2 L+O(1)$ fractional bits on this grid.
* **Adversarial rate errors.** A common bound $|\Delta x_j|\le e$ on individual setting errors costs at most $3Le$ in readiness. Conversely for $L\ge\pi/2$, the zero lattice at $s=L$ has spacing $\pi/(2L)\le1$ in $x$. Every nominal setting can be moved to one of these zeros within this spacing while staying in $[1,2]$. Thus a guarantee robust to arbitrary separate errors requires $e<\pi/(2L)$. The lower bound needs independent uncertainty intervals. A single common scale error has a different effect.

The physical rate error equals $e/\tau$ in rate units. These estimates treat the actual setting as shared across the instrument. If the detector and the references are detuned from each other, readiness alone does not justify the red comparison.

## 4. A deterministic certificate on a long window

Use $P=65536$, $L=P-1$ and $x_j=\pi k_j/(2P)$. The 32 integers $k_j$ are fixed in [the calculation](menu.py). Choose uniformly, for example with five independent fair bits. The list was selected after exploring several candidates. The certificate checks the list directly and uses no statistical inference about its selection.

The phase in units of $\pi$ equals $k_j s/P$. Split the closed interval into $1{,}048{,}544$ cells $[\ell/16,(\ell+1)/16]$. For a fixed setting write $M=16P$ and $r=(\ell k_j)\bmod M$. The phase increases from residue $r/M$ by $k_j/M$. Its smallest distance to an integer anywhere in the cell is
$$
 d=\frac{\max(0,\min(r,M-r-k_j))}{M}.
$$
If the phase crosses an integer this gives zero. Otherwise the minimum occurs at an endpoint. The response throughout the cell is at least $\sin^4(\pi d)$ since $0\le d\le1/2$.

Round $d$ down to $j'/2048$. Put $`z=3.14\,j'/2048`$. On $[0,\pi/2]$ sine is increasing and its alternating Taylor series gives
$$
 0\le z-z^3/6+z^5/120-z^7/5040\le\sin z\le\sin(\pi d).
$$
The program raises the rational lower polynomial to the fourth power, multiplies by $100000$ and rounds down. All table entries use exact fractions. Integer cell arithmetic uses signed 64-bit arrays with bounds checked before multiplication. Thus the reported minimum is a lower bound on **every point** of the continuum, including cell boundaries.

The smallest sum divided by $32\cdot100000$ is $290253/3200000=0.0907040625$. The true minimum can exceed this certified floor. All 32 exact rates vanish together at $s=65536$, just outside the window.

For an implementable numerical specification the [transcript](menu.txt) also lists the 32 nearest rates on the grid of step $2^{-22}$. The code encloses $\pi$ by alternating sums for $16\arctan(1/5)-4\arctan(1/239)$. The identity follows by applying the tangent double-angle formula twice, giving $\tan(4\arctan(1/5))=120/119$, then subtracting $\arctan(1/239)$ to obtain an angle in $(0,\pi/2)$ with tangent one. Both enclosure endpoints give the same rounding for each entry. The resulting dyadic table satisfies
$$
 R(s)\ge\frac{290253}{3200000}-\frac{3\cdot65535}{2^{23}}
       =\frac{1763361951}{26214400000}>\frac1{16}.
$$
This gives a numerical specification with an explicit margin. It does not demonstrate analogue calibration at that precision.

## 5. What the reader can now count

Use the [stopping rule](Count.md) with the worst prediction constant over the actual rate band. A uniform conditional green probability lower bound $\gamma$ guarantees expected trial count at most $`m_*/\gamma`$ until the first red or the $`m_*`$th green, under the ideal rule. Indeed, truncate the stop at $N$ trials. Each trial still needed contributes at least $\gamma$ in conditional expected greens and there can be at most $`m_*`$ greens. Hence $`\gamma\,\mathbb E\min(N,\mathrm{stop})\le m_*`$. Increase $N$ without bound. This calculation does not need independence between red and green.

For the swap test at $T_0=\tau/4$, every allowed rate has $2gT_0\le1$. The example in Count with tolerance $0.1$ and risk $0.05$ may therefore use $95{,}865$ green readings. The dyadic menu gives the conservative expected bound $1{,}533{,}840$ trials. This is a design calculation. The uniform opportunity guarantee depends on the inspection window, rate selection, calibrated common controls and fresh preparations. A finite selector does not guarantee readiness for unrestricted waits.
