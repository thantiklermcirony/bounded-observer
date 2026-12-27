# Test the threshold with three settings after calibration

[Overview](README.md) · [Cutoff theorem](Cutoff.md) · [Replay](protocol.py) · [Illustrations](protocol.txt) · [Extension to pair creation](Pairing.md)

This is a proposed comparison under exact preparation and measurement assumptions. There are no measured counts here. Two distinct tests are available. Full two-qubit tomography estimates the sharp compatibility quantity $K(R)$. The following simpler test checks just one witness. It can reject a mixture, but failing to reject does not establish compatibility.

## Preparation and trial selection

Choose two physical modes in each of A, B and C before testing. Specify their frequencies, orthogonality, particle convention and how the fixed state will be prepared repeatedly. A label in an emission model does not itself provide a physical mode. Rotations below mix modes only within a degenerate pair.

Accept the common event of four particles with both C modes occupied. The choice of setting preserves that event and the three A–B occupations. Count AA and BB as well as AB. Missing detections must be modeled. The argument requires trusted occupation readout and no selection bias between settings or occupations. The number of accepted independent validation trials should be fixed before validation. Conditioning on the common event uses the same denominator for $a,r,b$.

First collect a separate pilot sample. A complete set of products of Pauli measurements on the two doublets, restricted to AB, gives a trial matrix. Pick a normalized eigenvector $\psi$ for the lowest eigenvalue of the matrix after partial transpose on A. The trial matrix need not be positive for this selection. Freeze the vector, phases, acceptance rule, trial count and confidence level. Only subsequent independent trials enter the decision.

## Observable

Write $\psi=(U\otimes V)(c|00\rangle+s|11\rangle)$ with $c\ge s\ge0$, $c^2+s^2=1$. The witness $W=(|\psi\rangle\langle\psi|)^{\Gamma_A}$ in the basis $\overline U\otimes V$ is

$$
 W=c^2 |00\rangle\langle00|+s^2 |11\rangle\langle11|
       +\tfrac{cs}{2}(X\otimes X+Y\otimes Y).
$$

Let $M=c^2+cs$. Select settings independently with probabilities $c^2/M,cs/(2M),cs/(2M)$. For AB hits only, assign the following numbers in the chosen basis.

| Setting | Score on an AB hit |
|---|---|
| ZZ | $M$ on 00, $M(s/c)^2$ on 11 and zero on the other two |
| XX | $M$ times the product of the two measured signs |
| YY | $M$ times the product of the two measured signs |

The mean per AB hit is $w=\mathrm{tr}(WR)/r$. The score lies in $[-M,M]$. The null requires $-rw\le\sqrt{ab}$ by the pure-component inequality in [the proof](Cutoff.md). At $b=0$ an exactly negative expectation already suffices. Seeing zero BB hits in a finite sample never establishes $b=0$ exactly.

## One-sided uncertainty

For $N$ accepted validation trials denote the three counts by $n_a,n_r,n_b$. Put $\delta=\alpha/4$. Get individual one-sided binomial confidence limits $a_+,b_+,r_-$ by exact tail inversion. For observed count $j$ the upper endpoint is the $1-\delta$ quantile of $\mathrm{Beta}(j+1,N-j)$, or one if $j=N$. The lower endpoint is the $\delta$ quantile of $\mathrm{Beta}(j,N-j+1)$, or zero if $j=0$. In particular zero BB hits give $b_+=1-\delta^{1/N}$.

When $n_r=0$ return inconclusive. Otherwise use the bounded-score upper limit

$$
 w_+=\widehat w+M\sqrt{2\log(1/\delta)/n_r}.
$$

Conditional on the number of AB trials their scores are independent draws under the stipulated model. For a variable in $[-M,M]$, the log moment-generating function of the centered variable has second derivative at most $M^2$ by the variance bound under each exponential tilt. The usual exponential tail bound gives this limit. A union bound covers all four endpoints even though the three counts are correlated.

**Reject at level $\alpha$ only when**

$$
 r_-\max(0,-w_+)-\sqrt{a_+b_+}>0.
$$

The [Lean implication](Record.lean) checks the squared-bound step when these limits are valid. It does not verify devices, calibration or the distributional assumptions.

## Synthetic control

[The fixed-seed demonstration](protocol.txt) uses a rotated mixture of a Bell pair and a product state within AB. The conditional sector weights are 0.2, 0.8, 0 for AA, AB, BB. A separate pilot estimates the direction. At 5% nominal error the illustrations with 100, 1,000 and 10,000 accepted validation events give margins −0.114381, +0.102543 and +0.175928. These are distinct examples, not a sequential stopping rule. A single determinant on the compatibility boundary gives −0.038255 in the 10,000-event control.

The 10-place ensemble has average AB probability $1/616$ before any selection. This is an expectation over devices. It does not predict a fixed number of raw shots for a given device. A low event rate, imperfect energy resolution or lack of reproducible phases may make the proposed test impractical. Report all counts and pilot choices, including a failure to resolve the effect.
