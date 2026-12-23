# What can an observer actually reach?

**R48 · Access bounds for the [reduced spin law](Pairs.md)**  
[Exact simulation of small systems](access.py) · [Output](access-results.txt) · [Spatial flux problem](Flux/README.md)

Suppose the same material and balanced state can be prepared repeatedly. A reader touches only $m$ of the $N$ factors per run, with $1\le m\le N$. How many independent preparations let that reader tell the factorizing law $\lambda=1$ from a specified alternative $\lambda<1$? Define $L=(1-\lambda)(1-z_f^3)$ with $N\ge2$, $0\le\lambda<1$, $0\le z_f<1$. At $L=0$ the two output laws coincide. Use the same final density and known measurement axes throughout.

**Answer under these assumptions.** The number for at most one quarter equal-prior error scales as $N/(mL^2)$ up to absolute factors. The lower bound allows a joint quantum measurement of all the accessible copies. The upper bound needs just one fixed spin axis and a test of whether any minus sign occurs. This is a test between specified models with exact preparation. It does not certify entanglement, which requires a different comparison.

## 1. The price of a restricted record

Work in the frame rotated by the known angle $\theta$. For a single spin the minus probability on $X_\theta$ is
$$
 p=E\sin^2[(\delta_J-\theta)/2],\qquad J\sim\mathrm{Bin}(N-1,1/2).
$$
Under the null it is zero. The phase variance estimate in [Pairs](Pairs.md) gives $p\le L^2/(64N)$. To get a lower bound take an independent $J'$. The magnitude of $\delta_J-\delta_{J'}$ is at least $L|J-J'|/(9N)$. Since $`\mathrm{Var}\,X=E(X-X')^2/2`$, the phase variance is at least $L^2(N-1)/(324N^2)$. Throughout $|a|\le1/4$, $\sin^2(a/2)\ge a^2/5$, by integrating the lower bound $\cos t\ge1-t^2/2$. Thus
$$
 L^2/(3240 N)\le p\le L^2/(64 N).
$$

The overlap of the alternative reduced state with the pure null on $m$ spins is the probability of no minus result. It is at least $1-mp$ by the union bound. For $R$ independent repetitions the total overlap is at least $1-Rmp$. Half the trace norm of the difference is bounded above by the square root of one minus this overlap. To see this, decompose the alternative into pure states, diagonalize each two-dimensional difference with the pure null, use the triangle inequality, then concavity of the square root. Any binary measurement has probability difference at most this trace distance by the positive/negative spectral decomposition. One quarter error requires distance at least $1/2$, hence
$$
 R\ge16N/(m L^2).
$$
For $m=N$ this still limits how much can be learned from one copy. Exchangeability makes the subset identity irrelevant, provided the reader receives only such copies. Changing the initial state, driving during the evolution, or reading additional matter or geometric signals gives a different experiment.

## 2. A matching upper scaling without a collective operation

Write $q$ for the probability of two specified minuses in the same run. Given $j$ spectators of weight one among the other $N-2$ spins, let $a=\delta_j-\theta$ and $b=\delta_{j+1}-\theta$. The conditional probability is
$$
 |1-2e^{-ia}+e^{-i(a+b)}|^2/16
 \le (a^4+(a-b)^2)/8 .
$$
Insert and subtract $e^{-2ia}$. Use $|1-e^{it}|\le|t|$ and the two-term square bound. The slope bound gives $|a-b|\le L/(2N)$. For $U$ uniform on $[0,1]$ independent of $j\sim\mathrm{Bin}(N-2,1/2)$, Jensen gives
$$
 E a^4\le (L/2)^4 E(j+U-N/2)^4/N^4\le L^4/(8N^2).
$$
Indeed $|v+w|^4\le8(v^4+w^4)$ and the centered binomial fourth moment give at most $8[3(N-2)^2/16+1]\le2N^2$ for the unscaled expectation. Consequently $q\le3L^2/(64N^2)$.

Let $C$ count minuses among $m$ sites. Then $EC=mp$ and $EC^2=mp+m(m-1)q\le m L^2/(16N)$. Cauchy–Schwarz applied to $C$ and its positive indicator yields
$$
 \Pr(C>0)\ge (EC)^2/E C^2\ge \frac{m L^2}{656100 N}.
$$
After $\lceil656100\log(2)N/(m L^2)\rceil$ independent runs, declaring the alternative on the first minus has no false positives and at most one half miss probability. The constants are deliberately loose. This closes the scaling in the ideal readout problem. A fixed nonzero dark count invalidates the zero-false-positive premise. The [numerical check](access.py) evaluates the exact no-minus probability by interference of all accessible strings at fixed spectator weight and compares the resulting error with both bounds.

## 3. What breaks if the factors are placed far apart?

The logical factors of a homogeneous system can describe degrees of freedom at one place or delocalized modes. Try instead to let two independently addressable sites A and B operate at spacelike separation. Prepare A in $|+\rangle$, all other spectators in a fixed weight $k$, and let B choose between $|0\rangle$ and $|1\rangle$. The proposed **full diagonal gate on the tensor product** would rotate A by $\delta_k$ or $\delta_{k+1}$. The two predicted local states have trace distance
$$
 D=|\sin[(\delta_k-\delta_{k+1})/2]|\ge L/(9\pi N)>0
$$
by the chord bound on $[0,\pi/2]$. A causal channel lets A see only one state before B's choice can arrive. By the triangle inequality at least one of those two target states must be missed by $D/2$ or more. Prior entanglement cannot send a new local choice. This is a test of an attempted application of the gate. Neither arbitrary site preparation outside the symmetric space nor holding the same background fixed after changing the total energy follows from the homogeneous reduction.

Thus two demands together select the affine root for this particular proposed gate. Require it to act on independently manipulable spins, and require no influence for arbitrarily short intervals from every starting density before signals can pass. Then consecutive phases must agree modulo $2\pi$ at all such short intervals, forcing $h$ affine on all the grids by the endpoint argument in [Pairs](Pairs.md). This excludes the direct separated-site interpretation for $\lambda<1$. It does **not** select the actual matter law. A local field theory can change the state space, include compensating metric and matter changes and propagate disturbances with delay.

For a separate kinematic estimate take comoving sites on a single classical background branch and measure initial distance in $H_0^{-1}$ units along a shortest spatial path. The remaining comoving null range at dilution $z$ is
$$
 \chi(z)=\int_0^{z^{1/3}}\frac{dt}{h(t^3,x)}\le z^{1/3}.
$$
This follows from $`a_i\,d\tau/a`$ and $h\ge1$. If a message sent at launch has reached a second site by $z_f$, their initial separation $d$ obeys $d\le\chi(1)-\chi(z_f)$. For two fresh records made at $z_f$ to reach a common midpoint at finite later time requires $d<2\chi(z_f)$. Together these imply $d<2\chi(1)/3\le2/3$. As $z_f\to0$ no fixed positive separation remains available for comparing fresh records. Collective limits quoted at zero density are limiting statistics of the reduced model.

## 4. What remains to build

A causal implementation needs accessible degrees of freedom, a physical preparation and phase reference, a common readout region, and local dynamics that produce the measured correlations including the energy they cost. An analog spin Hamiltonian programmed with $F(k)$ would test the measurement logic. To test a physical theory of gravity one would need to derive that spectrum for the apparatus and exclude ordinary interactions that produce it. A single observer of our universe also lacks the independently repeated cosmological preparations used in the sample bound.
