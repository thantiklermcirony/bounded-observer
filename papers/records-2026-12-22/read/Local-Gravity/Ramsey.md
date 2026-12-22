[All studies](../../ORDER.md) · [Original source](../../collection/Local-Gravity/Ramsey.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A one-bit test of the response coefficient

[Guide](README.md) · [Linearized equations](Linear.md) · [Sample size](Power.md) · [Causal caveat](Causality.md) · [Checks](../../collection/Local-Gravity/checks.txt)

**Candidate experiment in the coefficient model.** The two inputs have identical first and second field moments. A single two-level register can distinguish their statistics without a full measurement of a continuous clock. The predicted limiting difference in click probabilities is about **20.06 percentage points**. This is conditional on access to the normalized sourced response. The hard physical requirement is to couple to it while keeping the omitted effects small.

## 1. Couple in time order

Use a product inspection weight $w(s,z)=k(s)h(z)$ as in [Linear](Linear.md), with nonnegative smooth factors of integral one. At each inspection time $s$ let $A_\nu(s)$ denote the spatially sampled coefficient $\delta Y_s[h]$ divided by $x^2d_H$, with the *same* denominator for all times. Use the pulse Hamiltonian in the dimensionless material time parameter
$$
 \mathsf H_\nu(s)=-\theta k(s)|1\rangle\langle1|\otimes A_\nu(s)
$$
and start the register in $(|0\rangle+|1\rangle)/\sqrt2$. This is an effective coupling with external control. It directly specifies the interaction with the retarded quadratic response, whose input support lies in the earlier switch windows. It has no proven implementation as a local Hamiltonian coupling to a complete clock field.

The zero arm stays fixed. On the other arm the unitary is the time-ordered evolution for $-\theta k(s) A_\nu(s)$. In general it is incorrect to exponentiate an integral of noncommuting fields. In this setting

```math
 A_\nu(s)=a(s)R+\sqrt\nu Q L_s+\nu B_s,\quad R=Q^2-1/2,\quad
 \int k(s)a(s)\,ds=1.
```

The coefficient $a$ is the unit curved response at $s$ divided by its weighted average. The last two terms have the smooth kernel bounds of [Linear](Linear.md), uniform on the pulse for fixed $H>0$.

Here is one justification of the limit. On each sector with $j$ particles, the generator is norm continuous in time, changes particle number by at most two and is bounded by $C(j+2)$ uniformly for $0\le\nu\le1$. For the pair kernel, continuity follows by varying the smooth test in the Wick contraction. For the one-particle map it follows from uniform convergence of the compact multiplication coefficients. On a short time interval of length $l$ the Dyson terms on initial sectors through $j$ are bounded in norm, up to the input norm, by
$$
 (Cl)^r\prod_{i=1}^r(j+2i)/r!
$$
with $C$ enlarged for the three outgoing sectors. Thus for $2Cl<1$ the series converges even with any fixed polynomial particle weight. The same bound holds for finite particle-number cutoffs, where the evolution is unitary. Each fixed term agrees with the uncut version for large enough cutoff on finite input sectors. Passing to strong limits on this dense domain gives isometries, and applying the same argument backwards gives their inverses. Termwise convergence at $\nu=0$ and composition of finitely many short intervals now give strong convergence of the active arm to **$\exp(i\theta R)$**. This argument needs no commutation assumption at finite $\nu$.

## 2. Optimize one phase and one pulse area

At the end test the register against $(|0\rangle+e^{i\varphi}|1\rangle)/\sqrt2$. Its limiting success probability on preparation $j$ is
$$
 P_j=\tfrac12(1+\mathrm{Re}(e^{-i\varphi}\chi_j)),\qquad
 \chi_j=\mathbb E_j e^{i\theta R}.
$$
Put $u=1-i\theta$ and take the square root continuous from one. For the middle preparation $n=1$ and the equal endpoint mixture $c$ the Gaussian integrals of [Record](Record.md) give
$$
 \chi_1=e^{-i\theta/2}u^{-3/2},\qquad
 \chi_1-\chi_c=\tfrac34\theta^2 e^{-i\theta/2}u^{-5/2}.
$$
For example their density difference relative to standard normal is $-(z^4-6z^2+3)/4$. Integration uses $`\mathbb E\,z^{2k} e^{i\theta z^2/2}=(2k-1)!!\,u^{-k-1/2}`$ for $k=0,1,2$ in that Gaussian. Choosing $\varphi$ as the argument of the difference gives the largest absolute gap at that pulse area,
$$
 P_1-P_c=\frac{3\theta^2}{8(1+\theta^2)^{5/4}} .
$$
The derivative has the sign of $\theta(4-\theta^2)$. The maximum at positive area is therefore attained at $\theta=2,\ \varphi=\tfrac52\arctan(2)-1$ radians. For that fixed setting,
$$
 \boxed{P_1=\tfrac12+\tfrac12 5^{-5/4},\quad
 P_c=\tfrac12-5^{-5/4},\quad P_1-P_c=\tfrac32 5^{-5/4}.}
$$
This is an optimum within this single controlled-phase family. It is a different decision from taking the sign of $R$. A possible bench control replaces $R$ by the finite local position statistic of [Calibration](Calibration.md) and divides the area by $1+\nu$. That control has the same contrast times $(1+\nu)^{-2}$ by the fourth-polynomial formula. It tests preparation and readout.

## 3. A physical comparison needs a stronger realization

If one instead supplies a deterministic clock based only on the mean source, both inputs drive the same phase. Its predicted gap is zero, even with common visibility loss. A measurement of the original field can reproduce the nonzero gap without gravity. To test the proposed *clock mechanism* one must establish that the signal reaches the register through the clock response and that independent access to the preparation label, fields and earlier apparatus is excluded. Suitable controls include disconnecting the clock input, reversing the sign of the detector phase relative to a known calibration, and varying the second clock rate to check the predicted leading-order cancellation.

The physical gain needed for a clock change of order $\epsilon x^2 d_H$ grows as $1/|\epsilon x^2d_H|$. The model takes that gain as available. It does not bound the intrinsic clock variance after amplification, the extra stress and force caused by the measurement, or the nonlinear remainder. The finite-load [carrier calculation](Fluid.md) uses classical clock inputs. It cannot be imported as a proof of this quantum coupling. [Causality](Causality.md) gives another reason to check a reciprocal dynamics explicitly. The [power calculation](Power.md) measures counting uncertainty only.
