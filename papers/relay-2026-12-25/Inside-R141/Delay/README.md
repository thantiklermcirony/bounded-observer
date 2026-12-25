# Two records taken at different times

[Local dynamics](../Carrier/README.md) · [Calculation](check.py) · [Table](check.txt) · [Lean algebra](RelayGap.lean) · [Reports](RelayGap-log.txt)

**Theorem for this relay.** Fix any finite path with all hopping amplitudes nonzero, equal propagation for the two labels and one of the three entrance designs. Start in the even input. Every design gives the same joint file probabilities at every simultaneous inspection. Yet if the left observer reads first and the right one reads after an independently sampled, unrecorded, increasingly broad uniform delay, then among runs with two signs:

* identical entrance twins always give the correct product,
* a single entrance gives the correct product with limiting probability one half,
* twins with **any nonzero shift** on the odd entrance also give one half in this limit.

The first inspection can be at any fixed time when a left mark has positive probability. The limit is in the delay width for a fixed finite apparatus. Neither a fixed long delay nor a specified distribution of short delays is equivalent to this experiment.

## 1. What the first observation changes

Take two local projective measurements of the actual three-valued files. The left result must be retained outside the two evolving files until the comparison. Measure the right file a time $u$ later. A blank on either side is inconclusive. The conditional experiment counts all other runs. Losses and erroneous signs are different outcomes.

Let $H$ be the even matrix, $D$ the odd one, and $P_i$ retain sites $j\ge i$. Write $x=P_\ell e^{-itH}|0\rangle$. For one port identify odd coordinates with sites $1,\ldots,n$ by dropping the zero coordinate, which vanishes on $x$. Put

$$
a=P_r e^{-iuH}x,\qquad b=P_r e^{-iuD}x.
$$

The first measurement gives either sign with mass $`\|x\|^2/2`$. In a fixed first-sign branch the even and odd amplitudes immediately after projection are $x/2$ and $\pm x/2$. Recombining at the right file and summing over the two left outcomes yields **unconditional** probabilities

```math
G=\tfrac14\|a+b\|^2,\qquad B=\tfrac14\|a-b\|^2,\qquad
1-G-B=\Pr(\text{at least one blank}).
```

Hence $`G-B=\mathrm{Re}\,\langle a,b\rangle`$. These are probabilities of a correct or wrong **product**. At fixed delay, when $B>G$, a calibrated reader could reverse the decoding. For equal priors a single sign or a blank carries no information about the control by label exchange and relabelling the right arm when $s$ changes. On runs with two marks, the product is sufficient. Thus the broad unrecorded delay result is a genuine loss of information for this record. Logging a precise delay, measuring a different observable or keeping the system coherent can change it.

For identical twins $a=b$ exactly. Later inspections can go blank, and when a mark reappears its relation to the other is preserved. The conserved quantity is the branch label including the input mode. A stored label can be temporarily inaccessible to both local readers.

## 2. Why a hidden energy splitting matters

The contrast is a finite sum of terms at frequencies $\lambda_i(H)-\lambda_j(D)$. Under a uniform delay on $[0,U]$ every nonzero frequency $\nu$ contributes a multiplier $e^{i\nu U/2}\mathrm{sinc}(\nu U/2)$, with $`\mathrm{sinc}\,x=\sin x/x`$ and value one at zero. It vanishes as $U\to\infty$. More generally, for any finite Hamiltonian commuting with exchange of the two labels, a signed read operator odd under the exchange only connects opposite parities. Its time-averaged expectation can survive only on **common energies** with nonzero projected matrix elements. In particular a degeneracy elsewhere is insufficient. This is the elementary finite-dimensional dephasing argument, related to conserved projections in [Dhar, Kundu and Saito](https://arxiv.org/abs/2007.04562).

Here there is an exact test for common energies. At trial energy $z$ let $p_j$ be the determinant of the last $j$ rows and columns of $zI-H$, with $p_0=1$. Expanding along the first row of each tail gives

$$
p_{j+2}=(z-v_{n-j-1})p_{j+1}-w_{n-j-1}^2p_j .
$$

Two consecutive determinants cannot vanish. Otherwise the recurrence with nonzero links forces zeros all the way to $p_0$. The even characteristic polynomial is $p_{n+1}$. The one-port odd polynomial is $p_n$ and the split odd polynomial is $p_{n+1}-\delta p_n$. Neither has a common root with the even polynomial in the cases claimed. The [Lean proof](RelayGap.lean) checks the nonvanishing induction and its implication for both polynomials given the recurrence. For the finite recurrence extend coefficients by any nonzero links and continue recursively after the last step.

Finally the mean conclusive mass is positive when $x\ne0$. Each even eigenvalue is simple because the last component determines its eigenvector recursively. The same recursion makes that component nonzero. Time averaging $`\|a\|^2`$ therefore leaves a positive contribution from at least one eigenvector. The limiting conditional success is the **ratio of averaged probabilities**, giving one half when the contrast averages to zero. This proof allows arbitrary common on-site potentials and any positive couplings. It requires no claim of thermalization.

## 3. An observation deadline

For split twins, integrating the difference of the two propagators gives $`\|a-b\|\le|\delta|u\|x\|`$. Therefore $B\le\delta^2u^2/4$, and its mean on $[0,U]$ is at most $\delta^2 U^2/12$. This finite-time protection coexists with complete loss of contrast as the delay window expands. Taking $\delta$ to zero and sending $U$ to infinity do **not** commute.

The calculation uses exact spectral integration with numerical eigenvectors and checks direct local projection on 90 settings. For the shaped path $n=20,d=2,J=1$ at the perfect handoff, a shift of 0.001 leaves conditional success about 99.999% at width 100 but about 50.002% at width one million. The [single-delay check](../Carrier/check.txt) also finds a wrong product with probability 0.662494 one cycle after reading the one-port apparatus. The two times there are known. This is distinct from forgetting the delay.

**Resource boundary.** The first observer's retained answer, the second inspection and a later comparison are operations assumed by the test. No external gate schedules the flight or writing. The test does assume actual observations, supports for them, and knowledge of the experimental protocol. This is a result about records on an engineered graph, with no deduction of the quantum postulates from boundedness alone.
