# How many histories fit through one contact?

**Daniel John Murray · Bounded Observer R454 · Written proof for review**

[Chain and error estimate](Line.md) · [R452 overlap method](../Draft-R452/Marked.md) · [Readout checks](read.py) · [Output](read.txt)

Let $1\le k\le J$ be fixed counts, $N$ Poisson with mean $R>0$ and $q=2M-1$ as in Line. A finite closed simulator has private dimension $m$, initially independent of the laboratory, with private rank $r$. Use the vacuum launch of Line. We study what the laboratory alone can learn, then what the laboratory can check if the source must also report its event times. In both cases the lab generator and the site dimensions are fixed through each individual experiment.

## 1 · How many directions are occupied?

For each count $n\le J$ retain just the sector of $n$ letters with site zero empty. This is a subprojection of the sector controlled in Line. In the comparison state the normalized single-letter factor before projecting is $f(t)\otimes y_\alpha$, with age $t=1-s$ and label probability $\pi_\alpha$. Project the spatial factor away from site zero, writing $f_\perp(t)$. Set

```math
 D=\int_0^1 |f_\perp(t)\rangle\langle f_\perp(t)|\,dt
    \otimes \sum_\alpha\pi_\alpha |y_\alpha\rangle\langle y_\alpha| .
```

Then $`1-1/M\le\mathrm{tr}\,D\le1`$ and $`\|D\|\le1/M`$ by the two Fourier integrals in Line, since $r^2\le r$. Let $\mathcal A_n$ project onto antisymmetric tensors. The comparison density after averaging over count-$`n`$ histories in the specified sector is
$$
 \sigma_n=e^{-R}R^n\mathcal A_n D^{\otimes n}\mathcal A_n .
$$
Indeed, the rank-one density of an exterior product is permutation invariant in the list of packets. The $n!$ from the squared exterior normalization cancels the $1/n!$ from replacing ordered times by the cube. A fixed reversal of the order adds only a common sign. Reserve factors, when used, have the fixed value $J-n$ on this sector.

The largest eigenvalue is at most $e^{-R}(R/M)^n$. The trace is at least
$$
 \Pr(N=n)\left[1-\frac{n+\binom n2}{M}\right].
$$
To check this, sample the eigenvalues of $D$ as probabilities with one additional missing outcome. The probability of $n$ real, distinct draws is $n!$ times their elementary symmetric polynomial of degree $n$. A missing draw costs at most $1/M$ and a repeated pair at most $`\mathrm{tr}\,D^2\le1/M`$.

## 2 · Laboratory alone

Project the simulator's reduced laboratory support onto each retained sector and take its complement there. The reduced rank is at most $mr$. Use the sum of the orthogonal complements as the final binary question. It never fires for that simulator. Each true history contributes a nonnegative probability and the test is block diagonal in number. For a given count retain just the matching sector. Applying Line and summing the geometric upper bound on the lost eigenvalues gives, for $M>R$,

```math
 \boxed{
 mr\ \ge\ e^R(M/R)^k(1-R/M)
 \left[\Pr(k\le N\le J)-\epsilon-\Delta_M-(R+R^2/2)/M\right]_+.}
```

For $T_{k-1}(R)>\epsilon$ choose a finite $J$ so that the count probability is strictly above $\epsilon$. Keep it fixed as $M$ grows. The detector costs $O(M)$ at the contact. Its terminal question can depend on the simulator and can act on the entire laboratory. Calling this a single-site measurement would be incorrect.

## 3 · A fixed measurement when the source also reports

The marked test admits a stronger, concrete procedure. We ignore all source labels and use only the count and approximate ages of the centered jumps. The device must answer through one fixed measurement on its own degrees of freedom, independently of the laboratory result. The two outcomes may be compared by classical processing. We will only demand $q$ equal time bins and their associated count. These bins refine as $M$ increases.

First test that site zero is empty. The reserve can be left untouched or omitted. After the site-zero test its value is fixed by the remaining number, and the readout commutes with that number. Embed the zero site in the full occupation space. Apply a one-particle basis change on the entire chain, separately for each flavour. In the energy basis choose the eigenvectors so their overlaps with site zero are positive. Measure occupations in the discrete Fourier basis conjugate to the energies. For an unprojected packet of age $t$ the amplitude in clock cell $l$ has modulus

```math
 \frac1{\sqrt q}\left|\sum_{j=0}^{q-1}\sqrt{p_j}\ e^{-2\pi i j(t-l/q)}\right|,\quad 0\le l<q .
```

The row $\sqrt{p_j}$ extended by zeros is unimodal with total variation $2/\sqrt M$. Summation by parts and $`|\sin(\pi x)|\ge2\,\mathrm{dist}(x,\mathbb Z)`$ bound the squared amplitude by $q/(4M z^2)\le1/(2z^2)$ at circular distance $z>0$ in cell units from $qt$. For integer $h\ge2$, the probability outside distance $h$ is at most $1/(h-1)$, using at most two cells per unit shell.

The readout is fixed before the trial. Each flavour rotation is a unitary on $q$ modes and can be factored into adjacent two-mode rotations and phases by successive elimination. Applied to exterior powers these gates act on neighbouring occupation sites, with the usual ordering signs. The terminal decoding, collection of results, and any gates needed for the embedding are supplied resources. This is a distributed measurement with a later comparison. It does not give instantaneous access to remote sites.

## 4 · Agreement with finite bins

Use the nearest-cell bin of each reported age, with circular rounding. For a count $k\le n\le J$, give each bin a window of radius $h+1$ cells. Require disjoint windows and exactly one measured occupation inside each window with none elsewhere. Call the corresponding laboratory effect $E_\xi$ for report $\xi$, and set it to zero outside those conditions. All questions use the same raw laboratory measurement.

Use the Poisson times and independent labels of the comparison as an auxiliary distribution $\nu$. For a count $n$, disjointness fails with probability at most $\binom n2(4h+5)/q$ because the unsorted times are uniform and independent. When the windows are disjoint, truncating each full single-particle packet to its assigned window gives a wedge of mutually orthogonal factors, with squared norm at least $1-n/(h-1)$. It passes the window test. The actual comparison wedge after restricting site zero to vacuum differs from this truncated wedge in norm at most
$$
 \sum_{i=1}^n r(t_i)+n/\sqrt{h-1}.
$$
This follows by replacing one factor at a time, with $t_i$ the corresponding ages. The first term handles projection away from site zero, before the Fourier read. The second uses the tail bound. Both wedges have norm at most one. Therefore the accepted comparison measure $b$, which includes the squared amplitude of this branch, has $b\le\nu$ and
$$
 b(\mathrm{all})\ge
 \Pr(k\le N\le J)-\binom J2(4h+5)/q
 -J/(h-1)-2J/\sqrt{h-1}-2J/M .
$$
For a fixed raw measurement outcome with $n$ occupied modes, at most $n!$ assignments of packets to windows are possible. Each age has at most $2h+3$ compatible report bins for an assigned mode. Averaging over the reports under $\nu$ therefore gives
$$
 \sum_\xi \nu(\xi)E_\xi\le \beta I,\qquad
 \beta=e^{-R}\left(\frac{R(2h+3)}q\right)^k,\qquad q>R(2h+3).
$$
The $n!$ cancels the Poisson denominator. Here the sum is over the finite binned alphabet with a catch-all for untested counts.

For the simulator, let $M_\xi$ be its reporting effects, $\rho_L$ its marginal and $a$ its accepted measure. Positivity implies $a_\xi\le\mathrm{tr}(M_\xi)\mathrm{tr}(\rho_LE_\xi)$, independent of initial mixing. Thus by Cauchy-Schwarz the overlap $\sum\min(a_\xi,b_\xi)$ is at most $\sqrt{m\beta}$. On the subset $b_\xi>a_\xi$, the true target response differs from the comparison by at most $\Delta_M$ by Line. Indeed the terminal test requires exactly $n$ occupations and the count on that branch is $n$. If the joint distribution passes all binary tests to error $\epsilon$, then

```math
 \boxed{m\ge [b(\mathrm{all})-\Delta_M-\epsilon]_+^2/\beta .}
```

First choose $J$ for slack, then $h$ sufficiently large at fixed $J$, and finally increase $M$. The lower bound is $\Omega(M^k)$ even for mixed launches. The procedure asks for a fixed finite measurement at each resolution. Choosing a subset of its outcomes in the proof may still require knowing the simulator. It does not establish the same growth for a single permanently coarse clock or for an observer denied all remote readouts.

## 5 · What the numerical comparison fixes

The [example](read.txt) uses two events of a single flip type and $h=2$. On the same 105-site model, the calculated conditional probability of passing the matching test was 0.850112 with 105 bins and 0.129957 with 15. The coarse test groups neighbouring modes, and keeps the acceptance radius in **bin units**. Its physical windows are wider. Two independent uniform bin centers on the 15-bin circle avoid window overlap only at separations 7 and 8, putting an upper bound of $2/15$ on this particular acceptance probability. These figures compare two specified rules. They are not bounds on every decoder, nor observed frequencies from a device.
