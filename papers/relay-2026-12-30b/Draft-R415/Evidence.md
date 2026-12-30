# What two published experiments say about the weakest pair

**Daniel John Murray · Bounded Observer R415 · 30 December 2026 · Secondary analysis and conditional prediction for review**

[Study guide](README.md) · [Record and return](Record.md) · [Calculation](evidence.py) · [Transcript](evidence.txt)

In a published photon experiment, two endpoint signs differed **60.67%** of the time in the two-time data and **35.88%** of the time in the three-time data. The difference matters for an observer trying to reconstruct a sequence of events. A collection of pair experiments can give a different answer from a single history with one reading hidden.

Both experiments below clear the usual Leggett–Garg threshold on the **average**. Neither set of central estimates clears the stricter threshold on **every** pair. We also calculate what an extra delay could test. These are previously published measurements and a proposed follow-up.

## 1. How to compare the scores

For binary signs $Q_1,Q_2,Q_3$ write $C_{ij}$ for the product mean in its specified experimental context. Reverse the label at the middle time. The disagreement probabilities of $(Q_1,-Q_2,Q_3)$ are
$$
 q_{12}=(1+C_{12})/2,\quad q_{23}=(1+C_{23})/2,\quad q_{13}=(1-C_{13})/2.
$$
Consequently $K=C_{12}+C_{23}-C_{13}=2\sum q_{ij}-3$. A single joint binary record has either zero or two disagreements. Its average over the three pairs is at most $2/3$, equivalently $K\le1$. Asking whether the *minimum* exceeds $2/3$ is stronger.

For a stationary maximally mixed qubit, with the same sharp binary readout and unitary tick in every pair experiment, equal marginals make the raw disagreement probability equal to both conditional scores in [Record](Record.md). At equal spacing the first two raw disagreements coincide. With alternating labels the corresponding cosine law changes from $\cos(j\theta)$ to $(-1)^j\cos(j\theta)$, equivalent at the level of this schedule to shifting the phase by $\pi$. At $\theta=\pi/3$ all three **relabelled** scores equal $3/4$. The labels require knowledge of the tick parity. A return of the relabelled sign at three ticks means **opposite** physical signs. Without the symmetric marginals a disagreement rate alone cannot certify the two conditional scores.

## 2. Published data

| Source and analysis | $q_{12}$ | $q_{23}$ | $q_{13}$ | $K$ | Mean | Minimum |
|---|---:|---:|---:|---:|---:|---:|
| Nuclear magnetic resonance, second set, ideal negative measurement | .785 | .780 | .645 | 1.420 | .737 | .645 |
| Photons, representative dataset, pairs as assembled in the paper | .7816 | .7709 | .6067 | 1.3182 | .7197 | .6067 |
| Same photons dataset, all marginals from run 3 | .7816 | .7830 | .3588 | .8467 | .6411 | .3588 |

**Spin.** [Majidy et al., Physical Review A 100, 042325 (2019)](https://doi.org/10.1103/PhysRevA.100.042325) give $C_{12}=0.57\pm0.03$, $C_{23}=0.56\pm0.02$ and $C_{13}=-0.29\pm0.02$ in the experimental column for the second set, INM, [Table II](https://arxiv.org/pdf/1907.05489v2#page=12). The flip bars are respectively .015, .010 and .010. Their [Table IV, row 3.2](https://arxiv.org/pdf/1907.05489v2#page=13) reports $1-K=-0.42\pm0.04$. [Appendix D](https://arxiv.org/pdf/1907.05489v2#page=17) discusses pulse calibration, signal noise and field drift. Treating all three printed bars as simultaneous bounds just for sensitivity gives $K\in[1.35,1.49]$ and minimum $\in[.635,.655]$. These ranges use no independence or Gaussian premise and have no assigned confidence level. We use the printed precision throughout.

The experiment uses an ancilla and pulse sequences, with nominal angular step $3\pi/10$ and a polarized effective input ([Eq. 28](https://arxiv.org/pdf/1907.05489v2#page=6)). Its measured single-time means are .30, .18 and −.06. This preparation lacks the symmetric stationary marginals. Even the ideal transverse rotation at the intended angle gives $q_{13}=\sin^2(3\pi/10)\simeq.655$, already below $2/3$.

**Photons.** [Joarder et al., PRX Quantum 3, 010307 (2022)](https://doi.org/10.1103/PRXQuantum.3.010307) give representative coincidence averages in [Table IV](https://arxiv.org/pdf/2105.11881v2#page=27). Normalize each row by its own total. Take $q_{23}$ from run 1, $q_{13}$ from run 2 and $q_{12}$ by summing out the last outcome of run 3, following their procedure. Then calculate all three marginals from run 3 alone. In that joint table the fraction $M$ with $Q_1=-Q_2=Q_3$ is .03833. These are precisely the zero-disagreement strings. The script verifies $K_{\rm joint}=1-4M$ exactly on the printed inputs.

Changing from the joint table to the paper's separate runs increases $q_{13}$ by .24790 and decreases $q_{23}$ by .01211. Their sum times two accounts for the entire change in $K$. This comparison concerns different experimental configurations and ensembles. It cannot assign a microscopic cause to the shift. The paper's overall $K=1.32\pm.04$ uses repeated measurements and its own uncertainty analysis ([Appendix C](https://arxiv.org/pdf/2105.11881v2#page=28)). The decimal coincidences are averages. A binomial error bar treating them as individual trials would be unjustified. The reused run 3 also makes the two calculations dependent.

## 3. An extra reading that could distinguish models

Here is a conditional prediction using only the two lag correlations. Use **physical signs throughout this section**. Assume the measured correlations have a common spectral representation $c_j=\mathbb E\cos(j\theta)$ as in [Record, Eq. 1](Record.md) for a symmetric binary partition. Each pair is measured on a fresh trial without intermediate readings. Define $X=\cos\theta$, $x=c_1=\mathbb E X$ and $y=(1+c_2)/2=\mathbb E X^2$. For $|x|<1$ and $x^2\le y\le1$ the exact possible probability of equal signs at three ticks is
$$
 s_3=\frac{1+c_3}{2}=\frac{1-3x+4m_3}{2},\qquad
 \frac{(x+y)^2}{1+x}-y\ \le\ m_3=\mathbb E X^3\ \le\
 y-\frac{(x-y)^2}{1-x}.
$$

This is a scalar [bounded moment problem](https://arxiv.org/abs/1701.04246), related to [R413's finite prediction test](../Draft-R413/Access.md). For $a=(x+y)/(1+x)$ and $b=(x-y)/(1-x)$ expand the nonnegative expectations of $(1+X)(X-a)^2$ and $(1-X)(X-b)^2$. The endpoints are attained on $`\{-1,a\}`$ and $`\{1,b\}`$ respectively, with weights set by the mean. Indeed $-1\le b\le x\le a\le1$, and substituting either support gives the required second moment. For $|x|=1$ the law is constant. Each atom is a qubit rotation, mixtures are stationary direct sums, and mixing the endpoint laws fills the interval.

**A single isolated qubit forces the upper endpoint.** Its fixed projective readout along unit vector $n$ has two-time product mean $n\cdot R^jn$ for tick rotation $R$, since the first reading prepares the corresponding signed eigenstate. This product mean is independent of the initial state. Resolving $n$ along and across the rotation axis gives $c_j=w+(1-w)\cos(j\theta)$, with $w$ the squared axial projection. Thus $X$ has support in $`\{1,b\}`$ and the upper endpoint applies. Conversely the required axial weight lies in $[0,1]$. Additional modes can reach lower values. Equality alone cannot count the hidden levels.

For a numerical target take the simple mean of the two adjacent spin correlations and keep the measured long pair. This gives $x=.565$, $y=.355$. The interval for $s_3$ is **.02416 to .15974**, with the single-qubit value **.15974**. The average is illustrative. No joint fit to the one-time means or noise model is claimed.

If each printed correlation is allowed to vary inside its displayed bar, a common first lag has $x\in[.54,.58]$ and $y\in[.345,.365]$. The resulting range is **.01718 to .28685**, narrowed to **.05702 to .28685** for one isolated qubit. To check the extrema, throughout this box $`1/2<a<1`$ and $b>0$. The lower endpoint has derivatives $-3/2+4a-2a^2$ and $4a-2$ in $x,y$, both positive. The upper endpoint has derivatives $-3/2-4b-2b^2$ and $2+4b$, respectively negative and positive. All four corners are feasible. These bounds show sensitivity to the input errors. The ideal transverse step alone would give .02447 and its ideal $x=\cos(3\pi/10)$ already exceeds .58.

**Proposed test.** Calibrate the same readout and equal-duration step, randomize the measured pair, verify both marginal distributions, then hold out the three-tick pair. Build simultaneous uncertainty intervals that include drift and calibration. A third-lag result separated from the single-qubit endpoint across the allowed first two lags would challenge the isolated-qubit description. A result outside the whole interval would challenge the shared spectral and measurement assumptions. No three-tick measurement from these tables is claimed. An invasive classical device can also violate the common-record premise. These tests do not select a unique physical theory.
