# One count separates two machines with the same storage

[Result](Main.md) · [Inequality](Orbit.md) · [Rational checks](example.py) · [Output](example.txt)

Consider $N=10^9$ fair input qubits and $n=188850000$ private qubits independent of them. Aim for a product of independent high readings of probability $3/4$. Both machines may use arbitrary pair contacts. The first has at most three disjoint pair layers. The second has no depth limit. This is a mathematical example chosen for clear numerical margins. No hardware execution is claimed.

Let $A=-\log p^{\otimes N}$, $H=H(p)$, $g=\log 3$ and $\delta=(n/N)\log 2-\log 2+H$. We have $0.0000888<\delta<0.000089$. For $k$ high readings, $A-NH=(3N/4-k)g$. Use the single event
$$
 A/N\le H+0.000115,
$$
equivalently $k\ge\lceil N(3/4-0.000115/g)\rceil$. The integer threshold is **749895323 highs**, verified by rational bounds on the logarithm. The test needs only the high count. It does not need the wiring.

## Three pair layers

The ideal failure probability is less than $e^{-21}$ by Hoeffding with range $g$. Suppose the circuit passes with probability at least $e^{-21}$. Apply [Orbit](Orbit.md) with $J$ all ports, $L=B=8$, $q=p$, $\lambda=1/800$, $\beta=3/2$. The bound becomes
$$
 \log 2-R-H(p_\beta)\le G_2(8C\Delta).
$$
From [the finite refinement](Depth.md),
$$
 C=2(1200/799)^2 3^{1/100}
 \left(\frac{4\sqrt3}{1+3\sqrt3}\right)^8<11.15,\qquad
 \Delta\le\delta+0.000115+\frac{21}{N\lambda}<0.000221 .
$$
Thus $8C\Delta<0.02$. But $G_2(0.02)<0.1201$ while $\log 2-R-H(p_\beta)>0.1202$. This is impossible. Hence
$$
 {\rm TV}(Q,p^{\otimes N})>1-2e^{-21}.
$$
The derivation works for any allowed private launch, including arbitrary entanglement among the private sites.

## Unlimited depth

Start all private qubits pure. Use all $M=2^N$ input words. The set $|A/N-H|\le\xi=0.000088$ has probability $w>1-2e^{-12}>1/2$ by two-sided Hoeffding. As in [Route](Route.md), condition on this set and round the probabilities to multiples of $1/M$. The largest count is at most $M e^{-N(H-\xi)}/w+1$. After division by $2^n$ the first term is at most $2e^{-N(\delta-\xi)}<1/2$. The counts therefore fit, and the permutation extends to the full basis. The rounding error is at most $`\tfrac12e^{-N(\log2-H-\xi)}<e^{-13}`$. Thus a finite unrestricted-depth circuit achieves
$$
 {\rm TV}(Q,p^{\otimes N})<2e^{-12}+e^{-13}<3e^{-12}.
$$
It succeeds on the indicated event with probability greater than $1-e^{-21}-3e^{-12}$. Exact synthesis can be extremely expensive. No claim about practical runtime is made.

## Numerical status

The [rational certificate](example.py) brackets logarithms with the series for $2\mathrm{atanh}((x-1)/(x+1))$ after range reduction. It bounds positive remainders by a geometric series and brackets the required algebraic powers with integer comparisons. [Lean](Reach.lean) verifies the threshold contradiction from those numerical inequalities and the assumed information bound, along with both concentration exponent comparisons. [Bisection](tilt.py) illustrates tighter numerical values and is separate from the rational certificate.

For an independent route through degeneracies of the biased spectrum see [the spectral check](Spectrum.md). It addresses the unfiltered, small-error problem.
