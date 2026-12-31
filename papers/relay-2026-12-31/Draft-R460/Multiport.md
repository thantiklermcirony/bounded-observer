# Counting hidden configurations with passive interference

**Daniel John Murray · Bounded Observer R460 · Written proposal for review**

[Independent calculations](multiport.py) · [Numerical output](multiport.txt)

Two devices can produce exactly the same histogram of energy labels. One can still have several hidden states behind a label that the other produces in only one way. If two independently prepared carriers with that label can interfere, their tendency to leave together tests this difference.

The results below concern a specified laboratory model. The numbers are synthetic. The multicarrier resource, the preparation and the readout are explicit assumptions.

## 1 · The physical contract

Each incoming rail contains one boson. Its internal degrees of freedom carry the entire state to be compared. They have a common physical encoding across rails. A passive interferometer acts on the rails identically for every internal state. Detectors resolve output occupations without resolving the internal coordinates. The ideal calculation assumes lossless propagation, matched additional modes and independent input preparations.

This requires access beyond a visible probe coupled to a single persistent system. A collection of stationary hidden spins would require a coherent transfer of its state into interchangeable carriers, or an equivalent physical implementation. No such transfer follows from the probe coupling alone. Uncontrolled labels left in the apparatus can destroy interference. The operation called passive here is the rail transformation. The sources, buffers, phase references, selection and detection still have costs.

For the static application let $A$ be a scalar plus single-qubit fields on the active hidden sites. After individual basis changes, $A=hI+\sum_i a_i Z_i$ with $a_i>0$. It acts trivially on a spectator of dimension $g$. Take a faithful hidden density $\rho$ and a nondestructive level measurement with projections $P_j$. The conditional state is

$$
\sigma_j=P_j\rho P_j/\mathrm{tr}(P_j\rho).
$$

A common known unitary within the level changes no eigenvalues. A measurement that dephases the hidden configurations further, resets the hidden register or leaves different waiting evolutions on different rails requires separate analysis. In particular the calibrated phase readout with a commuting hidden Hamiltonian works if equal total waiting times are maintained. Each carrier is independently prepared, selected and retained. No temperature sweep or equilibrium assumption is used.

## 2 · A Fourier phase from occupation counts

Use $m$ rails indexed from zero, $\omega=\exp(2\pi i/m)$ and $F_{kj}=\omega^{kj}/\sqrt m$. If the output counts are $n_k$, record

$$
Y=\omega^{\sum_k k n_k}.
$$

For independent internal densities $\rho_0,\ldots,\rho_{m-1}$,

$$
\boxed{\mathbb E Y=\mathrm{tr}(\rho_{m-1}\cdots\rho_0).}
$$

Indeed the input shift $S|j\rangle=|j+1\bmod m\rangle$ satisfies $FS=\mathrm{diag}(\omega^k)F$. On bosonic occupation space the diagonal phase multiplies each occupied mode once per particle, giving $Y$. Pulling that operation through the interferometer gives the input shift. In the subspace with one boson per rail the shift maps the internal tensor $(v_0,\ldots,v_{m-1})$ to $(v_{m-1},v_0,\ldots,v_{m-2})$. Its overlap is the cyclic product of inner products. Mixing the pure inputs proves the formula. The opposite Fourier sign conjugates the answer. One histogram supplies both quadratures.

With identical inputs this yields $`p_m=\mathrm{tr}\,\sigma^m`$. At $m=2$, $Y$ is $+1$ for bunching and $-1$ for coincidence. The bunching probability is $(1+p_2)/2$. An alternative uses just the probability that all particles reach rail zero. For eigenvalues $\lambda_i$ it is

$$
\frac{m!}{m^m}h_m(\lambda),\qquad h_m=\sum_{\sum n_i=m}\prod_i\lambda_i^{n_i}.
$$

For a fixed assignment of input eigenvectors the occupation factorials supply $\prod_i n_i!$ in the probability. Counting assignments cancels these factors. The identity $m h_m=\sum_{k=1}^m p_k h_{m-k}$ follows by logarithmic differentiation of $\prod_i(1-\lambda_i z)^{-1}$, with $h_0=1$. The Fourier statistic uses all trials and has modulus one.

## 3 · Multiplicity and mode mismatch

For identical selected copies of level $j$, use $p_1=1$, $e_0=1$ and Newton's recurrence

$$
k e_k=\sum_{l=1}^k(-1)^{l-1}e_{k-l}p_l.
$$

The first zero is at rank plus one, since $e_k$ sums products of $k$ distinct positive eigenvalues until the supply runs out. Faithfulness makes the rank of $\sigma_j$ exactly $g c_j$, where $c_j$ counts active sign assignments in that level. The lowest level has $c_0=1$. Dividing every rank by the endpoint rank recovers all $c_j$. Their sum gives $`2^{\#\text{ active sites}}`$. Shift the spectrum to start at zero, retaining these multiplicities. The least positive value is the smallest sign-flip size. Repeatedly take the least remaining value and delete it together with its translate by this flip size, retaining the unshifted values for the next recursion. This removes one factor of the subset-sum multiset. Halving the recovered flips gives the field magnitudes.

This is an exact-data stopping test. Near-zero eigenvalues preclude a uniform finite-sample rank guarantee. Three cases matter for additional modes.

* An independent, identical finite nuisance state $\tau$ on every rail and level changes the moments to those of $\sigma_j\otimes\tau$. Its rank cancels in the same endpoint division.
* Independent rail-specific factors $\tau_i$ common to the level experiments multiply the measured moment by $v_m=\mathrm{tr}(\tau_{m-1}\cdots\tau_0)$, possibly complex. With $v_m\ne0$, divide the level moment by the endpoint moment at the same order. If $g=1$ the endpoint is pure and this division recovers $p_m$ directly.
* If $g$ is unknown but bounded by $G$, even these ratios suffice to separate two proposed multiplicities $`c_j\ne c'_j`$ through order $`G^2\min(c_j,c'_j)+1`$, provided all required contrasts are nonzero. Equality of ratios cross-multiplies to equality of power sums for the spectra of $`\sigma_j\otimes\sigma'_0`$ and $`\sigma_0\otimes\sigma'_j`$. Their ranks are $gg'c_j$ and $`gg'c'_j`$. Newton's recurrence would give the same first vanishing elementary sum on the shorter list and a strictly positive sum on the longer one, a contradiction.

Level-dependent nuisance factors generally invalidate this cancellation. A vanishing contrast discards an order. Exact cancellation says little about precision when the contrast is tiny.

## 4 · Complex insertions with a preselected record

Suppose coherent probe records have path amplitudes $K_v,K_w$ on the hidden system. Project the record onto $(|v\rangle+\bar z|w\rangle)/\sqrt2$ for distinct orthogonal labels, with $z=1,i,-1,-i$. The unnormalized selected state is

$$
R_z=(K_v+zK_w)\rho(K_v+zK_w)^\dagger/2,\qquad
K_v\rho K_w^\dagger=\tfrac12\sum_z zR_z .
$$

For equal labels use that record directly. For one choice of setting on each rail, weight the observed cyclic moment by the joint selection probability. Equivalently score failed selections as zero. This restores the trace of the product of unnormalized $R_z$ in reverse rail order. Multilinearity then gives the cyclic trace of the desired insertions, using at most $4^m$ settings for $m$ rails. Conditional histograms without the success weights would give a different quantity. This extension needs coherent record projections and access to the resulting carriers.

## 5 · A finite decision using only pairs

Take 16 equally spaced levels numbered 0 through 15 in ascending order. The apparatus can select and store each level without learning its internal configuration. For this test **assume no spectator**, a faithful launch and one of the following two hypotheses.

* Four active sites. Each level is one-dimensional, so every selected state is pure.
* More active sites. In every repeated level the largest eigenvalue of the normalized conditional state is at most $3/4$.

The second hypothesis imposes an independently justified spectral gap. Faithfulness alone does not supply it. The purity of a repeated level is at most $(3/4)^2+(1/4)^2=5/8$ by concentration of the eigenvalues. A repeated level has at least $3/8$ purity deficit.

### Why labels 2, 5 and 7

In grid units each positive flip size is an integer because a single flip from the lowest level is observed. The sizes sum to 15. After a partial list fills $0,\ldots,s$, the next sorted size is at most $s+1$ or a gap survives. Conversely this condition keeps the range filled. Starting at $s=0$, enumerate all such lists and shift-add the bin counts at each step. The [exact enumeration](multiport.py) gives the binary list $(1,2,4,8)$ and 99 larger lists. Every larger list repeats at least two of **2, 5, 7**. Sampling these three uniformly therefore hits a repeat with probability at least $2/3$.

This is optimal over all distributions for choosing a single test label. For the three lists

$$
(1,1,1,1,5,6),\qquad (1,1,3,4,6),\qquad (1,2,2,2,8)
$$

no label is repeated in all three. Averaging their hit probabilities gives at most $2/3$, so at least one list has probability at most $2/3$. The guarantee for the proposed labels is attained by $(1,1,2,3,8)$ with counts $(2,2,1)$ there. Spectra $(3/4,1/4)$ in the two repeated levels attain the purity limit. This optimization covers the stated one-label sampling problem.

### Unknown contrast and a predeclared threshold

On trial $t$ choose a fresh fair coin. One arm sends two independent carriers of endpoint label 0. The other sends two independent carriers with the **same** label chosen uniformly from 2, 5 and 7. A hit means bunching on the endpoint arm or coincidence on the test arm.

Assume the bunching probability for a state of purity $p$ is $b_t+v_t p/2$ with an absolute deviation at most $\epsilon$ in each arm and label. Require $v_t\ge4/5$. The common offset and slope may depend on prior history but must apply before the fresh random choice. Independent extra modes shared across the label settings give ideal offset $1/2$ and slope parameter $\mathrm{tr}(\tau_0\tau_1)$. Detector errors and drift must be accounted for in a calibrated bound. Selection, storage or switching that reveals the arm to the error process can invalidate the model. Each trial must supply a binary result, with losses or rejected events included in calibration.

Under the first hypothesis the conditional hit probability is at most $1/2+\epsilon$. Under the second it is at least

$$
\frac12+\frac{(4/5)(2/3)(3/8)}4-\epsilon
=\frac{11}{20}-\epsilon.
$$

The common offset cancels. At zero residual deviation the bound is attained by the example above with visibility $4/5$. Use **8,192 trials** and choose the larger model for **4,302 or more hits**. Couple successive hits to independent uniforms using their conditional probabilities. This gives binomial upper and lower comparisons even with the allowed drift. The [exact integer tails](multiport.txt) give these rounded-up error ceilings conditional on adequate stock.

| Absolute residual $\epsilon$ | False positive | False negative |
| ---: | ---: | ---: |
| 0 | 0.000002788024 | 0.000002999493 |
| 0.005 | 0.000137948400 | 0.000149574631 |

### Launch cost and failure conditions

The comparisons consume 16,384 selected carriers. One conservative preparation budget assumes each of the four required labels occurs with probability at least $1/32$ in independent launches. Before choosing any arms, sort 655,360 launches and reserve up to 16,384 carriers of each required label. The mean count per required label is at least 20,480. A multiplicative lower-tail bound and a union bound give shortage probability at most $4\exp(-409.6)$. Report shortage as inconclusive. If charging it as failure, add this bound to each ceiling. Four calibrated phase visits per 16-level classification would cost 2,621,440 visits. Storage for up to 65,536 selected carriers and preservation of their states are additional requirements.

These are ideal selection costs. Errors in sorting or preparation must preserve the stock guarantee and fit the conditional probability allowances above. If repeated levels can be arbitrarily pure, additional modes depend on the selected level without calibration, or an inaccessible spectator is correlated with the active spins, this specific two-port decision has no such guarantee.
