# A Bell pair passes six comparisons

[Guide](README.md) · [Lean](BellPair.lean) · [Axioms](BellPair-log.txt) · [Exact arithmetic](bell_pair.py) · [Saved results](bell_pair.txt)

Two qubits shared by two of the three sites suffice for a strict advantage. They give win probability

$$
\frac{4+\sqrt2}{6}=0.902368927\ldots>\frac56 .
$$

The third site can send a constant. With shared randomness and adjusted directions the construction also reproduces **all six strict ranking probabilities at each of the eight settings** for a range of the proposed angle tables. This includes every $0\le I\le1$ for $`1<t\le25.37`$, with the pair of settings publicly fixed before the experiment.

## Put four parity tests into six rankings

Each site receives only its own setting, large (L) or small (S). The sites send scalar scores. At the three settings with one S, that site's score must be strictly in the middle. At the three with one L, that site's score must be outside the middle. Give two sites A and B a shared state $(|00\rangle+|11\rangle)/\sqrt2$. Let their local outcomes be bits. Send the following scores.

| Site | L for bit 0 | L for bit 1 | S for bit 0 | S for bit 1 |
| --- | ---: | ---: | ---: | ---: |
| A | 8 | 0 | 2 | 6 |
| B | 9 | 1 | 3 | 7 |
| C | 4 | 4 | 4 | 4 |

There are no ties across sites. A or B on L is more extreme than either S score of the other. Hence both lone-large tests involving A or B win automatically. The other four winning conditions give a version of the [Clauser–Horne–Shimony–Holt comparison](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.23.880).

| Settings ABC | Win condition on A and B |
| --- | --- |
| LLS | Different bits |
| LSL | Different bits |
| SLL | Different bits |
| SSL | Equal bits |

Take the observable $`M(\theta)=\cos\theta\,Z+\sin\theta\,X`$ for the Pauli matrices $Z,X$. Label eigenvalue $+1$ by bit zero. The four directions are

$$
A_L=0,\qquad A_S=2\delta,\qquad B_L=\pi+\delta,\qquad B_S=\pi-\delta .
$$

The state has zero one-site means, unit correlations on $Z\otimes Z$ and $X\otimes X$ and zero correlations on the crossed terms. The correlation for any pair of directions is therefore the cosine of their difference. At $\delta=\pi/4$ all four parity tests succeed with probability $(1+1/\sqrt2)/2$, proving the displayed score. The source and response rules are fixed independently of the setting choices. No interaction after those choices is used.

## The full table

Let $z$ be the mean probability that a lone S is middle and $v$ the corresponding probability for a lone L. The specified symmetric rank table asks for equal probabilities for the two orders with the same middle, equal probabilities for the two nondistinguished middle labels and uniform ranks at equal settings.

To impose this symmetry choose a uniform random permutation of site roles before settings are sampled. Give the pair to the sites assigned roles A and B. Also reverse the signs of all scores with probability one half. The winning probabilities are unchanged on average. Label symmetry makes ranks uniform when all settings agree. With a lone setting, each order having its distinguished site in the middle now has probability $p/2$, and each other order has probability $(1-p)/4$, where $p=z$ or $v$. Shared randomness is finite. It may be realized by a common classical register distributed to the sites in advance.

For $0\le\delta\le\pi/3$ the three lone-small events have the same success probability. Only one of the three lone-large events can be a middle hit. Consequently

$$
z=\frac{1+\cos\delta}{2},\qquad
v=\frac{1+\cos(3\delta)}6
  =\frac{z(4z-3)^2}{3}.
$$

The last equality uses $1+4c^3-3c=(1+c)(2c-1)^2$ with $c=\cos\delta$. For example $\delta=\pi/3$ gives $z=3/4$ with **zero** lone-large hits.

The following is a sufficient region for an exact realization, with no claim about the optimum over all quantum strategies.

$$
\frac13\le z\le1,\qquad
\frac{z}{3}\max(4z-3,0)^2 \le v\le\frac13 .
$$

For the lower boundary at $z\ge3/4$ use the two-qubit curve. Below $3/4$ mix its endpoint $(3/4,0)$ with $(0,0)$. For the upper boundary mix $(1/3,1/3)$ and $(1,1/3)$ to get the same $z$. Interpolate the two boundaries at that $z$. The three ordinary local components needed are listed below. Apply the same permutation and reversal to each.

| $(z,v)$ | L scores | S scores |
| --- | --- | --- |
| $(0,0)$ | 5, 4, 3 | 2, 1, 0 |
| $(1/3,1/3)$ | 5, 4, 2 | 3, 1, 0 |
| $(1,1/3)$ | 5, 3, 0 | 2, 1, 4 |

## Where the angle tables fit

For the family with squared pair lengths $a^2+b^2+2Iab$, put $0\le I\le1$ and fix the ratio $t>1$ of large to small. The prescribed shares obey

```math
\sin^2(\pi z/2)=\frac{(1+I)t^2}{2(t^2+1+2It)},\qquad
v=\frac2\pi\arcsin\!\left(\frac{\sin(\pi z/2)}{t}\right).
```

First, $z$ increases in $t$ to $\arccos(-I)/\pi$. Therefore **every fixed ratio** works for $I\le1/\sqrt2$, since then $z\le3/4$. This includes cases above the classical insertion threshold $I=1/2$ at which the separate classical dials fail for sufficiently large $t$.

Second, one fixed choice of the four quantum directions suffices, with adjustable mixture weights, for all $I$ through $t=25.37$. To see this, $z$ increases in both $I$ and $t$ by the first formula. The ratio $v/z$ decreases as either $z$ or $t$ increases. Indeed for fixed $t>1$ the map $u\mapsto\arcsin(\sin u/t)$ vanishes at zero and has second derivative

$$
-\frac{(t^2-1)\sin u}{(t^2-\sin^2 u)^{3/2}}\le0
\quad (0\le u\le\pi/2).
$$

Its ratio to $u$ therefore decreases. The largest $z$ and smallest $v/z$ in this rectangle both occur at $I=1,\ t=25.37$. The [rational check](bell_pair.py) gives at this corner

```math
z<z_0=0.82412,\qquad
\frac vz>\frac{(4z_0-3)^2}{3}.
```

Choose $\cos\delta=2z_0-1$ once. Mix this Bell-pair table with $(0,0)$ using weight $z/z_0$ on the pair table. The resulting $v$ is at most the required value. Interpolating with the same upper boundary as before then gives exactly the target. At the tangent corner itself $z-v>2/3$, so a separate classical assignment fails.

For $I=1,\ t=25.371$ the target already lies outside this particular sufficient region. The same is true at $t=512$. The [separate cycle proof](Cycle.md) excludes **every** isolated quantum realization at 512. The case 25.371 is undecided by these tests. The result assigns a model to a public pair of possible settings. It supplies no single device for all continuously varying settings, no specification of the raw score distribution beyond the construction and no physical evidence that a given experiment uses these measurements.

## Check

Run `python -B bell_pair.py` with the standard library and assertions enabled. The script verifies the four parity rules and automatic wins for all 24 tested setting and bit combinations. It enumerates permutations and signs on every setting and checks 85 exact rational mixtures against all 48 rank entries. At $I=1$ it uses

$$
z=1-\frac{2}{\pi}\arctan\frac{\sqrt{2t+1}}t,\qquad
v=\frac{2}{\pi}\arctan\frac1{\sqrt{t(t+2)}} .
$$

Integer square roots, the alternating arctangent series and Machin's identity enclose both values in rational intervals. The [Lean file](BellPair.lean) checks the six order tests, the expanded correlation identity, all four angle rates, the cubic relation, the resulting score and the strict advantage. The identification of the expanded correlation with the chosen state and measurements, the rank mixtures and the continuous coverage argument are written proofs.
