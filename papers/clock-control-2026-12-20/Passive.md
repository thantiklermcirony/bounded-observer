# A constraint on local equilibrium models of the wave response

[Illustrated overview](Before-the-Pulse.pdf) · [The wave experiment](Quiet.md) · [Local factorization](LocalTensor.md) · [Finite phase test](Sampled.md) · [Entanglement test](Witness.md) · [Lean algebra](Passive.lean) · [Computation](Passive.py) · [Output](Passive.txt)

**Question.** Could a sufficiently correlated equilibrium state make an ordinary grid of finite quantum registers reproduce the proposed linear gravity response, while every redundant source setting is physically invisible?

**Answer under explicit conditions.** The equilibrium model below fails, even with long-range correlations. The conflict is between four properties.

1. The three axial diagonal responses have the stated long-wave values in [the calibrated model](Quiet.md).
2. The six probes are translates on a full tensor product of finite local systems. Each has fixed finite support. Gradient controls are scalar operators on the whole system.
3. The microscopic dynamics is local enough that the commutator response of fixed local observables is continuous in spatial frequency near zero at every fixed tick.
4. For the local observable constructed below, passive energy populations and a uniform bound on the first energy moment hold. A fixed bounded finite-range Hamiltonian in a ground or Gibbs state supplies this bound.

The first three conditions imply a negative response growing in magnitude by $3/8$ per tick for a particular sum of local observables, normalized by the square root of volume. The fourth prevents sustained growth with this sign. A high physical frequency that the clock samples as a low frequency can mimic the effect for **any finite duration**, at a calculable cost.

This is a conditional obstruction to a microscopic implementation. It allows a constrained physical subspace, a nonlocal probe, a different response or a system without such a passive generator. The tensor product assumption concerns the physical operator identities. Bounded records alone do not imply it. The argument uses no identification of the lattice spacing with a measured length.

## 1. Reconstruct a hidden response using three directions

Keep the sign convention of [Quiet](Quiet.md). The kick is $\exp(+i\lambda B)$ and the later readout is $B$. Write $Q_X(n,k)$ for the scalar impulse derivative $i\langle[X(n),X]\rangle$ of the normalized real spatial pattern of a Hermitian observable $X$. At nonzero wave vector one can average the responses of its cosine and sine patterns with the normalization that gives the even part of the Fourier multiplier. At zero use the sum over sites divided by the square root of their number. In infinite volume these are limits of large-window commutator sums. No finite limit of the uniform *variance* is needed.

[LocalTensor](LocalTensor.md) proves that condition 2 supplies translated finite-support operator fields $A_{ab}$ such that the measured probes are $`B=D^*A`$ up to scalars. $D$ is the spatial double difference in Quiet. In the present proof the three diagonal fields $A_i=A_{ii}$ suffice. They need not be available to the experimenter. They must be ordinary local observables to which the microscopic bounds apply.

For a cyclic permutation $(i,j,k)$ of $(1,2,3)$ take the wave vector $\kappa e_i$, and put $m=2-2\cos\kappa$. The complementary loops interchange the other two diagonals with multiplier $m$. Thus $B_{jj}=m A_k$ and $B_{kk}=m A_j$ on this line. The linear response of each matched pair contains the same factor **twice**. At nonzero $\kappa$ form
$$
 X_i(n,\kappa)=
 \frac{Q_{B_{jj}+B_{kk}}(n,\kappa e_i)-Q_{B_{jj}}(n,\kappa e_i)}{m^2}.
$$
Continuity for the local $A$ fields gives
$$
 \lim_{\kappa\to0}\sum_i X_i(n,\kappa)
 =\sum_{\mathrm{cyclic}}\big[Q_{A_j+A_k}(n,0)-Q_{A_k}(n,0)\big]
 =Q_{A_1+A_2+A_3}(n,0)=q_n .
$$
This identity is polarization of a real quadratic response. It works even if exchange of sender and receiver is not a symmetry. Each pair contributes both orders and each diagonal is counted once. A common translated lift is essential. Independently choosing a new potential for each direction would not give that sum.

Here is why the sign matters. Test the algebra with a variable trace coefficient $\beta$, using $`\mathcal R_\beta J=J-\beta I\,\mathrm{tr}J`$. The original target has $\beta=1/2$. At a nonzero axial wave number the two measurements above, after dividing by $m^2$, give
$$
 (2-4\beta)P_{n-1}(1-m/8)/4,\qquad
 (1-\beta)P_{n-1}(1-m/8)/4
$$
respectively. The recurrence of Quiet gives $P_{n-1}(1)=n$. Hence
$$
 q_n=3(1-3\beta)n/4,\qquad q_n=-3n/8\quad\text{at }\beta=1/2 .
$$
Two positive diagonal readings and a vanishing response to their sum on each transverse plane can thus demand a **negative** response for the three-dimensional sum. The full sum of the $A_i$ is not the sum of the measured $B_{ii}$. In particular no measured source has acquired negative variance.

Only the two limiting coefficients for each direction at each fixed tick are used. Corrections that vanish after dividing by $m^2$ and taking this limit leave the result unchanged. Keep the order of limits. First take the zero-wave-number limit at each fixed tick, then increase the number of ticks.

### A finite spatial evaluation

If the spatial response of the $A$ fields at tick $n$ has cell radius $R_n$ along each axis, and $L>2(R_n+2)$ is a period, define $h_i(n,r)$ to be the difference of the two measured impulse kernels in the numerator of $X_i$, averaged over the source origin and summed over transverse locations at axial displacement $r$. Use signed displacements centred on zero. Then
$$
 q_n=\frac1{24}\sum_{i=1}^3\sum_r r^4 h_i(n,r).
$$
Indeed multiplication by $(2-2\cos\kappa)^2$ adds at most two cells of support to each side on an axis. The stated period avoids wrap, so the identity is a trigonometric polynomial identity. The fourth derivative at zero extracts the coefficient since $m^2=\kappa^4+O(\kappa^6)$. It also gives a check on all moments below order four, which must vanish. The formula uses location indices, not four powers of physical distance. Simultaneous absolute error bounds on each entry propagate by summing with weights $r^4/24$. If the support condition is relaxed, bound the omitted weighted tails and aliasing separately.

For the infinite calculation it suffices that the local response be continuous. Use the same origin average for the normalized patterns, or assume spatial translation symmetry. For example, a finite number of local gate layers per tick gives finite spatial support at each tick. A bounded local spin Hamiltonian need not give exact finite support. The chain estimate in [Pulse, section 3](Pulse.md) gives summable commutator tails at each fixed time for bounded interactions of fixed range and bounded degree, hence continuity in the thermodynamic limit. In that case the strict finite-box formula needs its own tail allowance.

## 2. What a sampling clock can hide

Consider a finite system with tick $U=\exp(-iK)$ and a stationary density matrix diagonal in energy, with populations nonincreasing as energy rises. This is the population condition used for [passivity](https://arxiv.org/pdf/1805.11075#page=4). Energy is in units of $\hbar$ per tick, so an actual energy difference $x$ is a phase advance before reduction modulo $2\pi$. The ground state and positive-temperature Gibbs states obey the condition. At degeneracy choose a common eigenbasis.

For the Hermitian normalized sum $A$ of the diagonal fields, the spectral expansion in this basis gives
$$
 q_n=\sum_{\ell} a_\ell\sin(n x_\ell),\quad
 x_\ell=E_b-E_a>0,\quad
 a_\ell=2(p_a-p_b)|A_{ab}|^2\ge0.
$$
Here $\ell$ runs over increasing-energy pairs, $p_a$ denotes population, and zero gaps give no response. The first moment is
$$
 M=\sum_\ell a_\ell x_\ell=\langle[A,[K,A]]\rangle.
$$
Both identities follow by expanding the products and pairing the two orders of each transition. This moment is the second derivative of the mean energy following the kick by $A$ at strength zero. It measures the response of energy to this particular control.

The bound on $M$ can hold even with unbounded spatial correlations. Write $A=V^{-1/2}\sum_y A(y)$ and $K=\sum_Z k_Z$. Suppose each translated $A(y)$ has norm at most $a$, each $k_Z$ has norm at most $J$, each $A(y)$ overlaps at most $d$ terms and each such union of supports overlaps at most $b$ of the $A(z)$. The double commutator has at most $Vdb$ nonzero terms of norm at most $4Ja^2$ before division by $V$. Thus $M\le4Ja^2db$, independently of the volume. The bound does not require a nondegenerate ground state. The same argument applies with a uniform summable norm bound in place of the counts. In taking a thermodynamic limit we require the relevant normalized commutator responses to converge at each fixed tick and the same bound on $M$ across the approximants.

**How to test the cap without driving an auxiliary operator.** If the microscopic energy $K$ is independently calibrated, measure the second derivative of its expectation after a kick, $W_X=\langle[X,[K,X]]\rangle$, for each normalized pattern. This is a real quadratic form in $X$. For the same translated lift and with continuity of the corresponding energy kernels at zero,
$$
 M=\lim_{\kappa\to0}\sum_{\mathrm{cyclic}}
 \frac{W_{B_{jj}+B_{kk}}(\kappa e_i)-W_{B_{jj}}(\kappa e_i)}{(2-2\cos\kappa)^2}.
$$
This is exactly the polarization in section 1 applied to $W$. A bounded finite-range Hamiltonian makes the double commutator kernel of the local fields finite range, so the fourth-moment formula also applies with the corresponding support bound. Use an upper confidence limit on $M$ and a lower one on the response requirement. Errors in the energy calibration and the large weights on distant cells must both be included. A separate, conservative operator bound follows by taking $`a=C B_*`$ from [LocalTensor, section 5](LocalTensor.md) in the estimate above.

The invisibility assumption is stronger than equality of driven responses. In a faithful local state the zero-variance condition of [Quiet, section 6](Quiet.md) already implies it. For a local reduction with smallest eigenvalue $`p_*>0`$, the variance of a Hermitian local $B$ is at least $`p_*\mathrm{Tr}(B-\langle B\rangle I)^2`$. Zero variance makes the operator scalar. It suffices to test the elementary compact gradients. If there is a kernel in that local state, an operator can vanish on the prepared sector and remain active elsewhere. No lower bound uniform in size or temperature is presumed.

**Why one tick is insufficient.** If all visible gaps lie between zero and $\pi$, then $q_1\ge0$ and the negative trace result is impossible. But an excitation at $3\pi/2$ also has positive energy, with negative sine. The following finite test accounts for every such higher band without assuming a maximum energy.

## 3. A finite lower bound on the energy moment

For $N\ge1$ define
$$
 H_N(x)=2\sum_{n=1}^{N-1}\sin(nx)+\sin(Nx),\qquad
 F_N=2\sum_{n=1}^{N-1}q_n+q_N.
$$
The addition formulas telescope to
$$
 (1-\cos x)H_N(x)=\sin x(1-\cos Nx).
$$
Consequently $H_N$ is nonnegative on $[0,\pi]$, including zero. At every higher energy it is at least $-(2N-1)$. Thus $\pi H_N(x)+(2N-1)x\ge0$ for every real $x\ge0$. Multiply by the nonnegative transition weights and sum. This uses only a finite set of readings and passes to a limit at fixed $N$.

**[P]** Every passive realization as above obeys
$$
 M\ \ge\ -\frac{\pi F_N}{2N-1}.
$$
If $q_n=-3n/8$ then $F_N=-3N^2/8$ and
$$
 \boxed{M\ge\frac{3\pi N^2}{8(2N-1)}.}
$$
No fixed bound suffices for all $N$. With $|q_n+3n/8|\le e_n$, replace $3N^2/8$ by $`3N^2/8-2\sum_{1\le n<N}e_n-e_N`$ in the numerator before multiplying by $\pi$. For the general trace coefficient the necessary condition for an all-tick fit with bounded moment is $\beta\le1/3$. Sufficiency has not been proved. A uniform error smaller than $3n/8$ by a fixed fraction still gives the contradiction at $\beta=1/2$.

### A stronger bound for the same readings

**[P]** In fact $\pi H_N(x)+Nx\ge0$ for all $x\ge0$. The low band is already settled. For $x\ge 2\pi-\pi/N$, the elementary bound $H_N(x)\ge-(2N-1)$ suffices. This covers the remaining range for $N=1$. Otherwise $N\ge2$ and it remains to treat $\pi\le x\le 2\pi-\pi/N$. Write $\delta=2\pi-x$. Then
$$
 -H_N(x)=H_N(\delta)=(1-\cos N\delta)\cot(\delta/2)\le4/\delta .
$$
Here $\tan u\ge u$ up to $\pi/2$ by differentiation, and the endpoint has zero cotangent. Since $\pi/N\le\delta\le\pi$, the increasing quadratic on this interval gives
$$
 N\delta(2\pi-\delta)\ge\pi(2\pi-\pi/N)\ge3\pi^2/2>4\pi .
$$
This proves the stronger inequality. Summing it yields $M\ge-\pi F_N/N$, or **$M\ge3\pi N/8$** for the target. The error prescription above still applies with denominator $N$. The first bound has a Lean proof of its filter step. This refinement is a written proof.

| Last tick | Basic lower bound | Stronger lower bound |
| ---: | ---: | ---: |
| 1 | 1.1781 | 1.1781 |
| 4 | 2.6928 | 4.7124 |
| 12 | 7.3759 | 14.1372 |
| 16 | 9.7288 | 18.8496 |
| 64 | 37.9960 | 75.3982 |
| 128 | 75.6939 | 150.7964 |

For an independently justified cap of eight in these units and exact target responses, the first strict exclusion is at tick 14 by the basic inequality and **tick 7** by the stronger one. Values in the table are rounded. Eight is an illustration. A cap for an available probe cannot be transferred to the hidden $A$ without a norm or calibration argument.

## 4. A passive imitation for every chosen deadline

The growing cost is necessary. To see how a short test can be deceived, pick $N$ and let $\theta_j=(j+1/2)\pi/N$ for $`0\le j<N`$. Put

```math
 a_j=\frac{3}{8N(1-\cos\theta_j)},\qquad
 x_j=\begin{cases}2\pi-\theta_j&j\text{ even},\\ \theta_j&j\text{ odd}.\end{cases}
```

Use a ground state and $N$ excited levels with these gaps. Couple the ground state to each level by a Hermitian matrix element $\sqrt{a_j/2}$. This realizes the displayed positive weights.

**Exact verification.** The polynomial in $\cos u$ given by $\sin(nu)/\sin u$ has degree $n-1$ for $1\le n\le N$, by the same wave recurrence. Its value at one is $n$. Interpolate at the $N$ roots of the polynomial $T_N(\cos u)=\cos Nu$. Since $T_N'(\cos\theta_j)=N(-1)^j/\sin\theta_j$, the interpolation weight at one is $(-1)^j\sin\theta_j/[N(1-\cos\theta_j)]$. Hence
$$
 \sum_j a_j\sin(n x_j)=-3n/8\qquad (1\le n\le N).
$$
At $n=N$ all sines at the actual gaps are $-1$, giving $\sum a_j=3N/8$ and $M<3\pi N/4$. The moment grows linearly, the same order as the lower bound. At $n=N+1$ the response equals the one at $n=N-1$ because $\cos(N\theta_j)=0$, so the fit fails immediately. This construction fits the single inferred time series. It is not a simulation of all spatial responses.

## 5. Where this leaves gravity

The coefficient $1/2$ followed here from the unshifted linear model and its trace reversal. The value $1/3$ is a boundary for passive local lifts in the specified comparison family. The same two coefficients occur in a different setting, in [Hinterbichler, Theoretical Aspects of Massive Gravity, equations 2.44 and 2.54](https://arxiv.org/pdf/1105.3735#page=23). The present proof concerns three spatial axes, physical register algebras and sampled forward response. It gives no graviton mass, nonlinear completion or light-bending prediction. The parameter $\beta$ was varied only to locate the sign boundary.

Two independent tests now constrain a proposed completion. [LocalTensor](LocalTensor.md) tests the trace variance at the first tick, including a register example with a silent but fluctuating trace. The present argument allows those fluctuations and instead uses a bound on the energy response over many ticks. An implementation that identifies gradients only on a proper physical sector requires a different argument. The local lift outside that sector need not be an observable with the same dynamics there.

[Passive.lean](Passive.lean) checks the sampled sine bound, its summation with positive weights, the ramp and trace algebra and related inequalities used in the companion tests. The local factorization, physical hypotheses and interpolation proof are written arguments. [Passive.py](Passive.py) projects the original staggered source in each direction, follows the recurrence and checks moments through 128 ticks. It also tests the sine identity at 3,660 rational sine and cosine pairs with their window lengths. Finite imitation examples use numerical trigonometric evaluation. [Transcript](Passive.txt).
