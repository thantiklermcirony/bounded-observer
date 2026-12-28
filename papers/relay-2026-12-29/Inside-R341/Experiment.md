# What can a sixty-qubit curve tell an observer?

**Daniel John Murray · Bounded Observer · R341 · Retrospective analysis of two public experiments**

[Guide](README.md) · [Explore the curves](index.html) · [Data credits and methods](Sources.md) · [Verified bounds](cert.txt) · [Reproduce](Checks.md)

## The result in one sentence

Within a stated model for how a phase can enter an experiment, **the 122 published phase means from a sixty-qubit experiment require at least sixty uses of that phase, yet one qubit using it sixty times can reproduce the same curve within the error bars**.

This is a result about the information in one recorded curve. The original experiments include hardware, circuit calibration and other observations. We make no competing claim about the number of qubits in those laboratories. The single-qubit devices here are mathematical alternatives constructed after seeing the phase scans. They do not reproduce the experiments in full.

## 1. A question the data can decide

Write $z=e^{i\phi}$. Count one use when an unknown input angle enters through $I-Q+zQ$ for a fixed orthogonal projection $Q$. A known sign reversal costs one use too, since up to scalar phase it replaces $Q$ by its complement. All other preparations, gates, readouts and random choices are independent of the input angle. There is one unconditional output probability. Count the maximum uses along a branch. A parallel layer on $L$ spins applying one such rotation to each costs $L$. This is a count of elementary phase actions, not elapsed time, whole pulse sequences or total gate count.

A device with at most $d$ uses can produce only a real trigonometric polynomial of degree at most $d$. After $j$ calls each amplitude is a polynomial in $z$ of degree at most $j$, up to irrelevant common phase. Squaring gives differences of exponents. An arbitrary finite workspace, phase-independent noise, intermediate measurements with classical feedback and unconditional averaging preserve the bound by summing over histories. The sign for any coherent call must be fixed, or the entire call must still have the two specified phase sectors. Coherent control of a positive and negative phase in different branches of one call could already have width two.

The statement fails if the controller knows the numerical angle and is allowed to compute a different probability, if a single use multiplies the angle by an unrestricted integer or if one can divide by an angle-dependent success probability. This distinction is crucial for the [physical implementation](Sources.md).

## 2. What we compared

The first seven traces come from [Minnella, Ouellet, Klein and Bassett](https://www.nature.com/articles/s41565-026-02254-6), figures 2d and 3c–f, on nuclear signals read through an electron in diamond. The eighth is from [Bao and colleagues](https://doi.org/10.1038/s41467-024-53140-5), figure 1d, on a superconducting processor. We use the 273 published phase rows, retaining repeated angles and endpoints. The means are processed measurements. We do not have independent raw repetitions for these tests.

For recorded angle $x_i$, mean $y_i$ and printed uncertainty $e_i>0$ measure discrepancy by

$$
R(p)=\max_i |p(x_i)-y_i|/e_i.
$$

We chose a **deterministic allowance of three printed error bars per point** and report the actual bounds so the choice can be changed. This is a sensitivity analysis. Three bars do not constitute a simultaneous confidence interval. We neither estimated a noise distribution nor assumed independent Gaussian errors. Quoted bars can omit systematics. Published results and labels were known. There was no blind prediction.

| Published phase scan | Rows | Minimum uses at this allowance | Upper bound from a device | Lower bound for fewer uses |
|---|---:|---:|---:|---:|
| Diamond, first single spin | 25 | 1 | 1.754 | 9.793 |
| Diamond, second single spin | 25 | 1 | 1.064 | 9.256 |
| Diamond, third single spin | 25 | 1 | 2.143 | 10.417 |
| Diamond, two parallel | 25 | 2 | 1.970 | 7.433 |
| Diamond, two sequential | 25 | 2 | 2.019 | 10.523 |
| Diamond, three parallel | 13 | 3 | 1.541 | 4.366 |
| Diamond, three sequential | 13 | 1 | 2.497 | 4.006 |
| Superconductor, sixty | 122 | 60 | 0.129 | 25.582 |

The bounds are rounded outwards. Every integer in the third column follows from the two inequalities on its row. The complete classification is unchanged for any common allowance from 2.497 through 4.006 bars. At two bars it changes. For instance, the three-spin sequential trace fits a one-use model at 2.497 bars, and even two uses cannot fit it at two bars (numerical lower fit 2.1266). It is especially sensitive to the tolerance. This is no basis for identifying how many spins that device actually used.

For the sixty-spin scan, even allowing each row to move by three of its bars, a degree-59 fit would need at least another 0.10295 in absolute return probability somewhere, from the numerical minimax calculation. Uniformly spaced nominal angles give a Fourier amplitude of 0.07425535 at order 60. The Nyquist bin at order 61 has magnitude 0.00059426. The [degree calculation](phase.txt) treats the printed angles individually. Its bars and the original authors’ spectral error bars refer to different operations. The numerical size of the Nyquist bin alone is not an anomaly.

## 3. A lower witness and an actual device

The lower argument is independent of a successful curve fit. Choose real weights $v_i$ annihilating all lower Fourier modes as closely as possible. For any probability polynomial of degree below $d$, every complex Fourier coefficient has modulus at most one. The triangle inequality yields

$$
R(p)\ge\frac{\sum_i v_i y_i-B}{\sum_i|v_i|e_i},\quad
B=\left|\sum_i v_i\right|+
2\sum_{j=1}^{d-1}\left|\sum_i v_i e^{ijx_i}\right| .
$$

The [archived witnesses](witness.csv) come from linear programming. The verification pays for their residual lower modes, including decimal rounding. No solver success flag is required for the inequality.

For the other direction [gates.csv](gates.csv) gives one starting vector and $d$ axes for each trace. Normalize each two-component complex vector. At step $j$ with axis $a_j$, apply

$$
u\longmapsto u+(e^{i\phi}-1)a_j(a_j^\dagger u).
$$

Read the squared modulus of the first component at the end. All axes are fixed across the entire trace. There is no lookup of the answer for a particular angle. [routes.py](routes.py) implements this directly.

The [interval program](cert.py) uses integer arithmetic with directed rounding. It treats every printed decimal in the data, gates and witnesses as a rational, encloses the complex rotations using a Taylor remainder and checks both inequalities. The probability enclosures are narrower than $10^{-50}$. That is numerical precision on specified inputs. It says nothing about the precision of the underlying measurements. The lower bound concerns any workspace obeying the query rule. The upper bound needs only a single qubit and an external sequence of fixed controls. The sequence and the time to apply it are real resources.

## 4. How the gates were found

This use of a single qubit is grounded in [generalized quantum signal processing](https://arxiv.org/abs/2308.01501). The resource trade is familiar. What is specific here is the bracket on the minimum degree for each public trace and the checkable alternative for every one of its values.

The search first fits the unrestricted degree-$`d`$ real polynomial minimizing the maximum scaled discrepancy. A polynomial fit can stray outside $[0,1]$ between observations. A device must have valid probabilities everywhere. For a polynomial $p$ strictly between zero and one on the circle, spectral factorization gives ordinary polynomials $A,B$ of degree at most $d$ with $|A|^2=p$ and $|B|^2=1-p$. For example, for a nonconstant positive trigonometric polynomial of actual degree $r$, multiplying by $z^r$ pairs its roots as $a,1/\bar a$. Take one from each pair and adjust the positive scale on the circle. The script constructs approximate outer factors from log Fourier coefficients, then checks their autocorrelations.

Let $u(z)=(A(z),B(z))^t$. Since its norm is identically one, its highest coefficient is orthogonal to its constant coefficient. If $Q$ projects onto that highest vector, multiplying by $I-Q+z^{-1}Q$ eliminates the leading power without creating negative powers. Repeat to obtain a constant input. Reversing the steps gives the gates. The final verifier tests the resulting physical polynomial, independent of whether the numerical factorization was accurate.

## 5. What would distinguish the alternatives?

Two identical phase scans need not respond the same way to an extra question. In an ideal parallel layer on separate spins the individual signed phase gates commute. In a *fixed coherent two-level realization*, absorb all fixed interleaved basis changes into the input, output and rank-one gates. If their projections all commute there is one basis in which each acts on one of two coordinates. Only a constant and one nonzero absolute frequency can appear. For the 60-use trace the best unrestricted constant plus order-60 fit needs about 6.35 printed bars. All lower frequencies taken together up to order 59 already failed at three. Thus within that subclass a successful fixed coherent one-qubit alternative must use incompatible axes. This last single-harmonic test is numerical.

One possible intervention is to isolate two effective calls at angle $\pi$ and compare both orders on a maximally mixed qubit by the antisymmetric output from R340. For $G_j=I-2Q_j$ the probability is $`d_{ij}=\|G_iG_j-G_jG_i\|_F^2/8`$. In the archived sixty-use schedule the first and last give about 0.00526. In a calibrated layer of commuting calls the probability is zero. This comparison requires control of the actual isolated calls with their fixed basis changes. The published scans do not include this experiment.

A weaker numerical lower guarantee holds across this coherent subclass. Replace every $Q_j$ by the nearer of $Q_1$ and $I-Q_1$. If their largest replacement distance in operator norm is $u$, the change in any final probability is at most $2(d-1)u$ by telescoping, unitarity and pure-state trace distance. The modified device has only one harmonic, possibly of lower order. Let $a$ be a lower bound on the extra absolute error needed beyond three bars by either a degree below $d$ or the constant plus order $d$. Then $u\ge a/(2(d-1))$. On a qubit $\max_j d_{1j}=4u^2(1-u^2)$ by elementary projection multiplication, increasing up to $u=1/\sqrt2$. [The calculation](order.txt) gives only about $1.4\times10^{-8}$ for the resulting universal lower bound at sixty uses. This is far smaller than the chosen schedule's signal.

**A failed broader inference.** A different device can choose a frequency at random before each run and use only commuting gates on that run. In a fit $c+\sum_j R_j\cos(jx-\theta_j)$ with $\sum R_j\le\min(c,1-c)$, choose a one-frequency experiment with probability $2R_j$ and otherwise a fixed output with the appropriate probability. A one-frequency experiment uses equal input amplitudes, $j$ repetitions on the same axis and a fixed phase-sensitive readout. The [randomized controls](order.py) fit every trace at the three-bar allowance. For Bao the smaller harmonics were reduced by 0.0003 in amplitude, floored at zero, after examining the data. This control uses classical memory and variable call counts. It shows why an order test requires the promised single fixed sequence. Even that intervention would not universally distinguish all hidden mechanisms.

## 6. What this means for the framework

These curves constrain a type of operation more directly than they constrain the size of a hidden apparatus. They concern the width of the phase intervention. They do **not** measure the reach of the bare Hamiltonian in [Waits](Waits.md), the number of independent readers in [Reach](Reach.md), or the speed equality used in [Interruption](Interruption.md). The empirical work tests whether particular descriptions can reproduce the observations and rules out some restricted alternatives. It supplies no comparative evidence that uniquely favors this programme over ordinary quantum theory, whose rules also supply the reconstructions.
