# Can a local observer hear the cost of roughness?

**R332 · Finite model for review · [Calculation](flip.py) · [Synthetic results](flip.txt)**

Turn an edge in a triangular net by removing the diagonal of two neighboring triangles and joining their opposite corners. The counts of vertices, edges and faces stay fixed. The number of neighbors of each of four vertices changes by one. Can a detector tell whether uneven degree has an energy cost?

**Two turns sharing just one vertex give a signed test. Eight independent contrasts recover the cost at that vertex for every degree from 3 through 12 up to a straight line**, assuming a sum of vertex costs and the calibrated comparisons below. A zero answer to one test does not establish indifference to all shapes.

## The four arrangements

Write $q_v=6-\deg(v)$ and $Q=\sum_v q_v^2$. On any closed triangulated surface $\sum_v q_v=6\chi$ by counting incidences and using Euler's formula. All the tests here stay on one torus. Its topology and vertex count are fixed. A torus can have individual degree defects even though their sum is zero.

Let $a,b$ indicate two commuting legal turns with affected vertices shared only at $o$. Each adds a fixed vector to the deficits. Its component at $o$ is $s$ or $t$, equal to $+1$ for a removed endpoint and $-1$ for a new endpoint. Set

$$
D E=E_{11}-E_{10}-E_{01}+E_{00}.
$$

Any sum of separate control charges vanishes under $D$. So do arbitrary fixed additive prices per present edge and fixed affine functions of the deficits at each vertex. The two turns replace distinct edges independently. If the remaining energy is $\beta Q$, the cross term gives **$DE=2st\beta$**. Disjoint supports give zero. A positive $\beta$ means positive Hamiltonian cost for the square in this convention.

More generally suppose the remaining energy is $\sum_v f_v(q_v)$, with an arbitrary fixed function at each site. Everyone except $o$ sees at most one turn. For starting deficit $q$ at $o$ and $f=f_o$,

$$
DE=f(q+s+t)-f(q+s)-f(q+t)+f(q).
$$

In particular, with $S(q)=f(q-1)-2f(q)+f(q+1)$ the three responses for $++,+-,--$ are $S(q+1),-S(q),S(q-1)$. At $q=0$ the three sign-corrected readings agree precisely when the five values on $-2,\ldots,2$ fit a quadratic including its affine part. This follows by subtracting $\beta q^2$ and observing that zero second differences make the successive slopes equal.

## Explicit net

Use pairs of integers modulo ten. Divide every unit square by its lower-left to upper-right diagonal and start with degree six throughout. Coordinates are labels for the edges. Choose $o=(0,0)$ and one removed edge from each column.

| Sign at $o$ | Left turn | Right turn |
|---|---|---|
| + | $(0,0)$ to $(-1,-1)$ | $(0,0)$ to $(1,1)$ |
| − | $(-1,0)$ to $(-1,-1)$ | $(1,0)$ to $(1,1)$ |

For a far control use the left positive turn and the edge from $(4,4)$ to $(5,5)$. Their affected vertices are at least four graph steps apart. The script checks legality, order independence, the coefficients of every edge indicator and the response to degree indicators at individual sites.

| Pair | $Q_{00}$ | $Q_{10}$ | $Q_{01}$ | $Q_{11}$ | $D Q$ | $DE$ for illustrative $\beta=+0.34$ |
|---|---:|---:|---:|---:|---:|---:|
| ++ | 0 | 4 | 4 | 10 | 2 | +0.68 |
| +− | 0 | 4 | 4 | 6 | −2 | −0.68 |
| −+ | 0 | 4 | 4 | 6 | −2 | −0.68 |
| −− | 0 | 4 | 4 | 10 | 2 | +0.68 |
| Far | 0 | 4 | 4 | 8 | 0 | 0 |

This number is an input for a prospective test. There is no measurement here of an energy coefficient in nature. A weight in a sum over histories, a thermal mean and a Hamiltonian eigenvalue are distinct quantities. Identifying any two needs a physical argument. If a larger system contains many copies of a sheet, a per-sheet coefficient also needs an independently justified normalization.

## Read the sign

Assume four identifiable reference states with energies $E_{ab}$ and no mixing during a hold. A reversible switch can prepare and recombine the two alternatives of $a$ without leaving an uncontrolled record. At fixed $b$ start the first switch in $(|0\rangle+|1\rangle)/\sqrt2$ and evolve for a known common duration $\tau$ in units $\hbar=1$. Measure the two Pauli quadratures on separate trials, in the same calibrated phase convention for both values of $b$. The means give

$$
z_b=\langle X\rangle_b+i\langle Y\rangle_b=e^{-i\tau(E_{1b}-E_{0b})},\qquad
z_0\overline{z_1}=e^{i\tau DE}.
$$

Thus $\arg(z_0\overline{z_1})/(2st\tau)$ reads the signed quadratic coefficient if $|\tau DE|<\pi$ and the model holds. A prior bound or a separate timing check is essential. Large individual offsets cancel even if their own phases wrap. A control-dependent reference phase or an unknown joint energy can imitate the signal. A phase reference, a clock and access to coherent turns are supplied resources in this design.

**A finite precision example.** For the five rows, let $\tau=1$, $|\beta|\le1$, and assume the quadratic model and independent identically prepared trials per measurement. Estimating each of the 20 real means to within 0.05 gives a complex error at most $\sqrt2(0.05)$ for each unit phasor. By tangency to the error disk the angle error is at most $\arcsin(\sqrt2(0.05))$. The two errors add before division by two. There is room before the phase cut, so each overlapping estimate has absolute error below 0.071. With 6,636 trials per mean, the chance of any mean missing this tolerance is at most $40\exp(-6636(0.05)^2/2)<0.01$. Indeed the centered log moment generating function of a sign has second derivative equal to a tilted variance at most one. Integrating twice, applying the exponential Markov bound to either tail of the independent sum and adding the 40 bounds gives the stated inequality. This budget excludes systematic errors and the additional probes below. The script computes ideal probabilities and this budget, without sampling.

## A holdout and a complete interval

A rival can add $\lambda\sum_v h(q_v)$ with $h(q)=q^2(q^2-1)(q^2-4)$. Every one of the original five rows is unchanged in all four arrangements, even before taking contrasts. Add a third turn. Remove the three edges from $o$ to $(-1,-1),(1,0),(0,1)$ independently. They use distinct face pairs and commute. All three affect $o$ and no other site sees all three. The alternating difference of the eight energies, with positive sign on the triple, therefore gives

$$
f(3)-3f(2)+3f(1)-f(0)=S(2)-S(1).
$$

This is zero for the quadratic law and $360\lambda$ for the added term. Take the difference of two four-setting contrasts, with the third switch held off and on. Bound the phases or shorten the hold before testing.

For the other end of the interval, list the neighbors of $o$ in order as $(1,0),(1,1),(0,1),(-1,0),(-1,-1),(0,-1)$. Number the six rim edges from zero, each joining a listed vertex to the next cyclically. Hold the first $j$ edges in the order $1,2,4,5$ turned, for $j=1,\ldots,4$. On each resulting background use rim edges 0 and 3 as the two probes. Each adds a neighbor to $o$. They overlap only there. The starting deficit is $-j$ and the contrast gives $S(-j-1)$.

Together the three independent original contrasts, one triple difference and four new pairs give all eight second differences $S(-5),\ldots,S(2)$. Two arbitrary consecutive initial values then determine all ten costs on deficits $-6,\ldots,3$ by recursion. Varying those initial values adds exactly an affine function. Eight independent scalar linear contrasts are necessary to recover this eight-dimensional quotient. The reverse-sign and far rows give redundant tests of assumptions.

## A link to the angle equilibrium

In the R331 model take all initial radii equal on each of the four arrangements. Every corner angle is then $\pi/3$ and the initial deficit in radians is $K_v(0)=(\pi/3)q_v$. For its specific potential $U$ with gradient $K$ and relaxation $\dot u=-K$ in log radii,

```math
Q=\frac{9}{\pi^2}\|K(0)\|^2=-\frac{9}{\pi^2}\left.\frac{dU}{dt}\right|_{t=0}.
```

The same four arrangements thus compare the initial rates of potential loss under that relaxation. This rate depends on the chosen law and clock. Equilibrium has zero angular deficit even on a torus with nonzero degree defects. No equality of the relaxation rate with a physical energy is implied.

## What remains invisible

A nonzero far reading can refute the stated sum of site costs with independent controls. A zero far reading still permits joint interactions near a shared vertex. For example an additional price $`2\gamma st\,ab`$ on intersecting controls and zero on the far control shifts all four apparent coefficients by $\gamma$. In the unrestricted case even separating $\beta Q$ from an unknown site cost is impossible, since subtracting $\delta q^2$ from every $f_v$ and adding $\delta$ to $\beta$ leaves the total unchanged. Only the total energy differences are being compared. These probes also cannot tell whether shape frequencies in a stationary ensemble are uniform. That question requires a transition law, a counting measure and preparation assumptions.

The proofs are written arguments. Run `python -B flip.py` with Python 3.11 or later and assertions enabled. The graph and cost calculations use exact arithmetic. The interference and sampling calculations use floating point.
