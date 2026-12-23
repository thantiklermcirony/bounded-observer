# Two material records and one bit of expansion

**R47 · The experiment behind the test**  
[Identify the law](../Scan/README.md) · [A stronger detector](Optimal.md) · [Calculation](check.py) · [Results](results.txt)

A computer experiment. At preparation the clock and the detector are independent of each other and of a concealed source. A parity reading of the expansion momentum squared is uninformative on its own. Comparing the two materials gives a sign which is also uninformative on its own. Taken together the signs identify the source with probability $1-2^{-n-1}$ using $n$ pairs of binary cells. No trial is discarded. The comparison requires a calibrated measurement of geometry.

## 1. Physical specification

Adopt the expanding homogeneous model in [the reduction](../Background/Geometry.md). There are $2n+2$ relative rotors. Restrict each to two orthogonal momenta 0 and 1. One rotor always contributes 1 so that expansion is strictly positive. Another holds a concealed bit $x=0,1$. The remaining two arrays have strings $a,c$ of length $n$ and populations $i=|a|$, $j=|c|$. The dimensionless squared expansion momentum is
$$
 q=1+x+i+j,\qquad \mathcal E=\Omega\sqrt q,\qquad
 \Omega=\sqrt{192(2n+2)K/\kappa}.
$$
The sign of the geometric momentum is fixed on this branch. A definite $q$ contributes density $\Omega^2q/(24KV^2)$ at volume $V$. The prepared mean is $\mathbb E q=1+x+n$. Both the material cost and the normalization $\Omega$ must be included when changing $n$.

Prepare each array independently in
$$
 |\chi\rangle=2^{-n/2}\sum_a(-1)^{\binom{|a|}2}|a\rangle.
$$
This is an equal superposition with a minus sign for each occupied pair of sites in the same array. The sites within an array can be entangled. A common origin for relative phases is implicit. The state does not encode $x$. The constraint correlates the geometric momentum with the total. That correlation is essential.

The two allowed readings are the following.

1. One bit of geometry $G=(-1)^{q-1}$. It requires distinguishing even and odd squared loads. It supplies no timestamp.
2. Compare the arrays in a fixed order. On the first unequal pair, distinguish the symmetric and antisymmetric superpositions of 01 and 10, giving signs $-1$ and $+1$ respectively. Earlier equality tests must not reveal orientation. For two identical strings return a fair independent sign. Keep only this final sign $W$.

Equivalently, $W$ denotes the Hermitian contraction whose off-diagonal entries are $-1$ between strings related by swapping their first unequal pair. It vanishes on the unmatched subspace. The effects are $(I\pm W)/2$. The swap is its own inverse and preserves $i+j$. These effects commute with $G$ and the free generator for both sources. Consequently **their joint statistics hold at every log volume and under every distribution of the inspection time**. One can use a joint invariant comparison. If prior steps are made in sequence, the equality tests preserve the two alternatives being compared.

## 2. Why it works

For one orientation 01 let $u,v$ be the populations in the arrays excluding that pair. In the opposite orientation 10 the ratio of the two prepared amplitudes is
$$
 (-1)^{\binom{u+1}2+\binom v2-\binom u2-\binom{v+1}2}
 =(-1)^{u-v}.
$$
Both configurations have the same total load, so all free phases cancel. The minus exchange returns $W=(-1)^{u+v+1}=(-1)^{i+j}$. Thus $GW=(-1)^x$. Identical arrays occur with probability $2^{-n}$ and give a random decision. The success is $1-2^{-n-1}$ for each source. The matched and unmatched subspaces together cover every trial.

| Pairs $n$ | Success | Success if all preparation phases are omitted | Success with a 0.1 radian error per occupied pair |
|---:|---:|---:|---:|
| 1 | 75.0000% | 75.0000% | 75.0000% |
| 4 | 96.8750% | 53.1250% | 96.6101% |
| 8 | 99.8047% | 50.1953% | 99.0593% |
| 16 | 99.9992% | 50.0008% | 98.2791% |

The result is sharp for uniform strings among **disjoint pairings** in which each matched pair of basis states exchanges one quantum between arrays and every diagonal response is zero. At fixed $s=i+j$ every edge connects opposite parities of $i$. Their count difference is the coefficient of $z^s$ in $(1-z)^n(1+z)^n$. Its absolute value summed over $s$ is $2^n$. At least that many strings must be unmatched. The first-unequal rule attains this bound. More general [coherent measurements](Optimal.md) can improve it.

## 3. What each observer knows

For either $x$, $G$ is fair because each array has a balanced population parity. The law of $W$ is the same for both sources. It has a small bias $\mathbb E W=-2^{-n}$ since the unmatched strings all have even total. With equal priors either separate reading gives success $1/2$.

There is a stronger single-laboratory statement with a precisely specified scope. Apply an unread projection onto total load, or restrict all matter measurements to ones commuting with total load. The former can be simulated by a uniform unknown common phase rotation on both arrays. It leaves the two-sign result unchanged. Write $|\chi_i\rangle$ for the unnormalized population-$`i`$ part of the initial array. After tracing the second array while keeping geometry parity $g$, the unnormalized first-array state is

```math
 \sum_i |\chi_i\rangle\langle\chi_i|
 \sum_{j:\,(-1)^{x+i+j}=g}\|\chi_j\|^2
 =\tfrac12\sum_i|\chi_i\rangle\langle\chi_i|.
```

This holds for the second array as well. Thus even **the whole state of either laboratory together with the one geometry bit** leaves the source hidden after that projection. Without projection the same argument applies to load-preserving local effects. A clock that can access coherences between different total loads at a known external time is a different system. The full geometric momentum contains more information than its parity.

The comparison was deliberately restricted to have zero response on every basis population. If an observer may simply count both arrays and combine the result with $G$, they recover $x$ with certainty. Independent complete dephasing of either array in the population basis leaves the spectral probabilities unchanged and makes the comparison give chance. This is a test of how a specified phase record is used. It is not a computational advantage over counting or evidence of consciousness.

## 4. Cost of precision

If $G$ is flipped with independent probability $b$, the success becomes $[1+(1-2b)(1-2^{-n})]/2$. Exact parity is demanding. Nearest-line discrimination at the largest load needs an absolute error below half the spacing $\Omega(\sqrt{2n+2}-\sqrt{2n+1})$ in expansion momentum for guaranteed rounding, assuming known $\Omega$. The relative tolerance shrinks with $n$. An interferometric parity reader would require equivalent phase calibration. Its mechanism is an input.

Replace $\pi$ by $\pi+\eta$ in both preparation phases. Given the first difference at position $\ell$ numbered from one, earlier positions cancel in $u-v$. The remaining $n-\ell$ positions are independent fair pairs. Their characteristic function is $\cos^{2(n-\ell)}(\eta/2)$. Therefore
$$
 P_{\rm correct}=\frac12\left[1+\sum_{\ell=1}^n2^{-\ell}
 \cos^{2(n-\ell)}(\eta/2)\right].
$$
Setting $\eta=-\pi$ gives the omitted-phase control. Any fixed nonzero offset modulo $2\pi$ eventually drives the success back to chance as $n$ increases. More sites help only over a finite range at fixed precision.

## 5. Physical boundary

This experiment uses a geometry port. The parity is obtained from $p_\alpha$ through the chosen relation between that momentum and the loads. The [arbitrary exposure obstruction](../Exposure/README.md) concerns observers without that port. No timestamp is necessary for these effects because they are invariant. For the same reason the homogeneous free evolution cannot itself turn them into a new pointer reading. We exhibit measurable correlations and a required interaction class. Preparation, a pointer coupling, the physical availability of the geometric measurement and the origin of the law remain separate questions. The [phase scan](../Scan/README.md) addresses how much of that law could actually be identified.
