# How soon can the two signs tell us?

**R477 · [Guide](README.md) · [Simulation](direct.py) · [Output](direct.txt) · [Integer brackets for selected times](short.txt)**

The first trace of the source appears at tick **3**. A useful copy takes longer. With one fixed launch the chance that both displays are right exceeds 90% for either source at tick **844**. At that same tick the other spin launch in the table scores below 22% on both sources.

## What counts as a copy

Use the R472 step in the convention $W=(I-iR)(I+iS)/2$. Launch at vertex zero with route $v=(2,1,1,1,1)^t/\sqrt8$, spin $q$ and signs $a,b$ both positive. Take $T_1=X_z X_a$, $T_2=X_z X_b$, $T_3=I$ and $T_4=\mathrm{diag}(e^{i\mu},e^{i\mu\sigma})$ on the vertex, with $\cos\mu=2/3$ and $\sin\mu=\sqrt5/3$. The source label $\sigma$ remains fixed. The same launch and wait apply to both source signs.

$P_\sigma$ counts both displays reading $\sigma$. A split pair counts as a failure. The mean gives the two sources equal weight. The strict column gives the lower of the two joint probabilities of correct signs **and** the carrier back in its launch state. Nothing is conditioned on seeing a return. $K_\pm$ denotes the positive or negative eigenspace of $`K=(7\chi+\sqrt5\,\alpha_4)/3`$.

| Spin | Tick | $P_+$ | $P_-$ | Mean | Strict minimum |
| --- | ---: | ---: | ---: | ---: | ---: |
| $K_+$ | 844 | .162335 | .214150 | .188243 | .154378 |
| $K_-$ | 844 | .908606 | .946681 | .927644 | .867089 |
| $K_-$ | 10,327 | .965870 | .989465 | .977668 | .949185 |
| $K_-$ | 10,328 | .896137 | .895939 | .896038 | .602582 |
| $K_-$ | 10,329 | .906717 | .913530 | .910124 | .663754 |
| $K_-$ | 784,522 | .989133 | .996088 | .992610 | .985323 |
| $K_+$ | 1,298,463 | .993221 | .994845 | .994033 | .991970 |

These are rounded numerical values. The [separate interval calculation](short.py) checks nine settings. Global first crossings and the comparison with all other times below use double-precision searches over integer ticks 0 through 1,300,000.

## The first signal, exactly

Write $W=AB$ with $A=(I-iR)/\sqrt2$ mixing routes and $B=(I+iS)/\sqrt2$ acting separately on each route. The first $B$ cannot see the source at vertex one. At tick two only route 4 depends on it. That route acts unitarily on spin and vertex alone. Tracing out the route kills cross terms between routes before the final mixer, which itself has no effect on this trace. Thus even the two-sign density matrix is source independent through tick two for every launch spin.

Now take $\chi q=q$ with unit norm. For the outcome $--$ at tick three, exactly one move on each of routes 1 and 2 is necessary. A source-dependent path visits route 4 between those moves. Inspect the state immediately before the last mixer. For either final moving route, its $\chi=-1$ component on $--$ is
$$
 \frac{i\sin\mu}{256}(1-\sigma)\alpha_4 q .
$$
Indeed the only way to change chirality is to use the $\alpha_4$ term of route 4. With the final moving route fixed, the other move occurs on the other moving route. Putting route 4 first or second gives, respectively, the spin products $\chi\chi\alpha_4$ and $\sigma\chi\alpha_4\chi$. They have opposite signs for $\sigma=+1$. Both paths start with route amplitude $1/\sqrt8$, take two off-diagonal mixer entries $-i/(4\sqrt2)$, use $-i/\sqrt2$ twice for moving and $i\sin\mu/\sqrt2$ once for the chirality change. All other components of this outcome are source independent. Squaring and adding the two orthogonal final routes gives
$$
 \Pr(--\mid -)-\Pr(--\mid +)
 =2(2\sin\mu/256)^2=5/73{,}728 .
$$
This distinguishes the source in the distribution. A single draw at this time is a poor copy.

## How the search works

The full simulation builds the $160\times160$ matrix from $`\Gamma_j=(Y\otimes X,Y\otimes Y,Z\otimes I,Y\otimes Z)_j`$ with $\chi=X\otimes I$ and $\alpha_4=Z\otimes Z$. In the negative sector of the second spin, conjugating the first spin by $X$ makes its evolution identical to the positive sector. Tracing the second spin therefore gives an effective two-component spin state, possibly mixed. It suffices to optimize on the Bloch ball for the sign probabilities.

In the $X_a,X_b$ eigenbasis, write $V$ for appending $v$, $G=8V^\dagger S V$, and $P_\lambda$ for its spectral projectors. For $h=\lambda/8$ and $\theta=\arccos((1+h)/2)$ the two-dimensional rotation in the span of $Vw,SVw$ for an eigenvector $w$ gives
$$
 W^t V P_\lambda =
 \left[\cos(t\theta)V+
 \frac{\sin(t\theta)}{2\sin\theta}
 \big((h-i)V+(i-1)SV\big)\right]P_\lambda .
$$
The conserved product $Z_z Z_a Z_b$ puts both target signs at vertex zero. Flipping both eigenvalues of $X_a,X_b$ conjugates the walk by $Z_z$, leaving its zero-to-zero block unchanged. Thus the successful carrier amplitude map $L_\sigma$ is half the sum of the zero-to-zero blocks for sectors $(+,+)$ and $(+,-)$, with weight $\sigma$ on the latter. The script compares all target amplitudes for all four initial spin basis vectors against the full simulation at 106 ticks per source, including every tick through 64. For a pure effective spin, $`P_\sigma=\|L_\sigma q\|^2`$ and the strict probability is $|\langle v\otimes q,L_\sigma q\rangle|^2$.

Each effect $L_\sigma^\dagger L_\sigma$ gives an affine probability on the ball, say $a+x\cdot r$ or $b+y\cdot r$. Their mean peaks at $`(a+b+\|x+y\|)/2`$. The lower of the two peaks either at a maximizer of an individual score or where the scores tie. The code checks both individual directions and maximizes on the plane $(x-y)\cdot r=b-a$ intersected with the ball. It also checks against the minimum over $0\le u\le1$ of the upper bound $`ua+(1-u)b+\|ux+(1-u)y\|`$. A pure spin can attain the optimum since the scores depend on at most two components of $r$.

| First tick above | 90% | 95% | 98% | 99% |
| --- | ---: | ---: | ---: | ---: |
| Optimized lower of $P_+,P_-$ | 844 | 10,327 | 359,247 | 1,298,463 |
| Optimized equal-prior mean | 541 | 10,327 | 141,697 | 784,522 |

**Clock tolerance matters.** For an unknown error of up to one tick, $K_-$ centred at 10,328 gives a minimum of .895939 over all three times and both sources. The best three-tick floor in the scan agrees even when a different optimal spin is allowed at each actual time, an upper bound on any fixed spin. For up to three ticks of error, $K_-$ centred at 784,522 gives .857642, against a relaxed upper bound of .858520. These comparisons assume the given initial route, vertex, pointer labels and fixed step. They do not bound later waits or other devices.
