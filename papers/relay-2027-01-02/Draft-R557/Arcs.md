# When the long route doubles and the short route shrinks

**Two records of two moving groups · R557 · finite effective model**  
[Independent implementation](arcs.py) · [Full results](arcs.txt) · [Clock estimates](Clock.md)

A parallel project study, *Do lumps part?*, identified a problem with reading a single oriented gap. There are two ways around a ring. A group can be getting farther away along one route while remaining nearby along the other. The earlier study already reported this trap and the small unconditional probability that both gaps become large under attraction. Here we follow the **same accepted branch** through a second test, compute the effect of writing and ignoring the first bit, and derive a simultaneous instrument bound.

## 1. Keep the denominator

At age 80 flag a reading of the first directed gap $a$ near 25. The real acceptance amplitude is $A(a)=\exp[-(a-25)^2/(4(25/6)^2)]$. At 160 ask if both directed gaps exceed 20. Denote that event by $F$. Use identical initial gaps $(4,4)$ and compare attraction $g=0$ with $g=2.75$, holding the internal binding scale at 6.5. A directed gap assumes an orientation and identifiable groups. The second event is invariant under their exchange.

| Quantity | No attraction | Attraction 2.75 |
|---|---:|---:|
| Acceptance at 80 | 0.158509 | 0.116868 |
| Mean directed gap at 80, accepted | 23.3800 | 25.5133 |
| Ratio of mean directed gaps at 160 and 80, accepted | 1.8441 | 1.9356 |
| Mean shorter gap at 80, accepted | 15.3324 | 4.0258 |
| Ratio of mean shorter gaps at 160 and 80, accepted | 1.7052 | 0.9629 |
| Probability of $F$ with no initial measurement | 0.262792 | about $2\cdot10^{-9}$ |
| Probability of $F$ given acceptance | 0.691655 | about $6.2\cdot10^{-8}$ |
| Probability of acceptance **and** $F$ | 0.109633 | about $7\cdot10^{-9}$ |
| Probability of $F$ after recording the first bit and ignoring it | 0.248600 | about $1.38\cdot10^{-6}$ |
| Total variation of final gap distributions, unread versus absent bit | 0.047441 | 0.012852 |

Entries use width 180 and reach 3. Ratios are ratios of expectation values evaluated on the accepted branch before and after evolution. They are not the mean speed of individual trajectories. Writing the bit and then discarding it also changes the distribution. In particular the effect on the rare event with attraction comes mainly from the rejected branch.

The two alternatives make opposite predictions about the short route even though the directed gap nearly doubles in both. The joint event uses **all** preparations in the denominator and avoids dividing a noisy estimate by a small acceptance rate.

## 2. What was calculated

The finite reduced model follows the parallel study. Its effective motion is an approximation to a many-particle graph. We give its parameters so that no separate source files are needed.

For each pair of pitches on the 32 by 32 uniform grid, set $u=e^{ix}+e^{iy}$. Diagonalize the 60-site chain with first diagonal $-6.5$, other diagonals zero, first link $|u+0.5|$ and later links $|u|$. Phases are removed by a change of basis. The state with largest contact weight is checked to be the ground state on this grid. Write $c_{ij}$ for the inverse discrete Fourier coefficients of its energy. For gap labels $a,b$ starting at 2, the shift by $(i,j)$ has weight $c_{ij}+c_{ji}$ with both indices between minus and plus the chosen reach. Remove the constant term, tiny combined links below $2\cdot10^{-9}$ and out-of-range shifts. Symmetrize roundoff. Add the diagonal

$$
-g\sum_{x\in(0,1,1,2)}\frac1{1+\min(a+x,b+2-x)}.
$$

The upper gap limit is width plus one. Two widths (144, 180) and two reaches (3, 4) give the same qualitative separation. The outputs at the two widths with reach 3 agree to the nine decimals displayed. Changing reach changes the unbound joint event by about $2.7\cdot10^{-6}$. No inference about a continuum limit or the full four-particle evolution follows.

Evolution uses the Chebyshev expansion on a centered spectral interval obtained from absolute row sums. For $z=80$ times the half-width and series through degree $n$, the exponential tail is bounded in exact arithmetic by

$$
2\exp(z\sinh\eta-(n+1)\eta)/(1-e^{-\eta}),
\qquad \cosh\eta=(n+1)/z .
$$

This follows by shifting the Fourier integral for each Bessel coefficient. The script checks a bound below $10^{-13}$ and checks all state norms. Floating point errors, the finite band approximation and discarded Fourier coefficients are separate. The probabilities in the table are numerical evidence. The tiny values carry particular uncertainty. The decision rule below has deliberately generous margins.

Let $U$ evolve for 80 and $v=U|4,4\rangle$. The accepted, rejected and unmeasured final amplitudes are $UAv$, $U\sqrt{I-A^2}v$ and $Uv$. The two recorded branches are added as probabilities when the result is ignored. The script checks the norm of each normalized branch and records proximity to the upper artificial edge.

## 3. Two records under a static generator

Here is a conditional extension of the single-clock proof. It distinguishes sensitivity to the initial intervention from errors caused by timing both records. Give each observation its own clock and blank bit. For either amplitude $0\le A_i\le I$ use the involution

```math
G_i=\begin{pmatrix}
\sqrt{I-A_i^2}&A_i\\
A_i&-\sqrt{I-A_i^2}
\end{pmatrix}.
```

Use $A_1=A$ and $A_2=1_F$. Both are diagonal on the same physical basis and act on distinct bits, so the two gates commute. Each clock uses the [spin construction](Clock.md) with odd $N$, its own rate $\pi/(4t_i)$ and $t_1=80,\ t_2=160$. Inspect once at 200. No externally scheduled intervention occurs between the preparation and this inspection. The chosen rates encode the two delays.

Let $H$ be the effective generator after subtracting a scalar, $`\|H\|\le h`$, and $R_1,R_2$ the two right projections. Conjugate by both controlled gates. The resulting system term in clock sector $(a,b)$ is $H_{ab}=G_1^aG_2^b H G_2^bG_1^a$. Compare it with the ideal sector $e(s)=(1_{s\ge80},1_{s\ge160})$. Undoing the ideal conjugation at 200 reproduces the two successive recordings with the correct first-measurement disturbance. The following estimates bound the full joint measurement. They allow the physical system to keep evolving.

Let $q_i(s)$ be the free probability of clock $i$ being on the wrong side. The [integral estimates](Clock.md) rescale to

```math
I=\sum_i\int_0^{200}\sqrt{q_i(s)}\,ds\le288/\sqrt N.
```

On the disjoint central intervals $J_i=[0.75t_i,1.25t_i]$, the signed error probability is odd about $t_i$. The weighted wrong-side integrals there sum to at most $M=21(8^2+16^2)/N=6720/N$. Off its own interval each clock has $\sqrt{q_i}\le\rho=e^{-\pi^2 N/256}$ up to 200. Indeed the angular distance in the normal-tail estimate is at least $\pi/8$ there. This includes the first clock on its way back.

In the ideal interaction picture, let $\Pi$ project onto the two initial clock vectors, and $V_s$ denote the discrepancy. The norm $`\|V_s\Pi\|`$ is at most $2h(\sqrt{q_1}+\sqrt{q_2})$ since only wrong clock sectors contribute. Hence the state error is at most $a=2hI$, and the twice-integrated projected remainder at most $a^2/2$. For the projected first-order term on $J_i$, replace the other clock by its ideal side at cost at most $2h\rho^2$ per unit time. The average discrepancy now equals the signed error times the difference of the two relevant Hamiltonians in the system interaction picture. That difference has norm at most $2h$ and Lipschitz constant at most $4h^2$, even across the ideal switch by continuity of the propagator. Its constant part integrates to zero. Outside the central intervals both wrong-side probabilities are at most $\rho^2$. Thus the projected state error is at most

$$
b=4h^2M+800h\rho^2+a^2/2 .
$$

For any event of the two memory bits, replace the terminal conjugation by the ideal one. In the reference state the cost is at most $2\rho^2$. The correction in the cross term is at most $2\sqrt2\rho a$ because it is supported on the terminal wrong sectors. Centering the ideal effect by subtracting $I/2$ bounds the remaining cross term by $b$ and the quadratic term by $a^2/2$ using the actual effect. Consequently every joint event probability changes by at most

$$
\epsilon=2\rho^2+2\sqrt2\rho a+b+a^2/2 .
$$

This proof uses the two commutative pointer couplings, a common initial product, no earlier reading and the stated delay ratio. Conditioning on an event of ideal probability $p>\epsilon$ can enlarge total variation to at most $\epsilon/p$. This follows by summing the smaller of the two joint masses on that event, then normalizing. The joint probability needs no such penalty.

## 4. A finite discriminating test

For $h\le2.5$ and odd $N=3000000001$ per spin bank, the bound is below 0.001. The leading part is at most $25(6720+288^2)/N$. This is an expensive sufficient construction. Its size is an analytic estimate, not a simulation of billions of flips.

Suppose the actual ideal joint probabilities in the finite generator exceed 0.10 without attraction and fall below 0.0001 with attraction, as the numerical results indicate. Across 32 independent preparations choose no attraction on seeing **at least one** joint success. Under the bound above the first error is at most $0.901^{32}<0.036$ and the second at most $32(0.0001+0.001)<0.036$. This is conditional on the indicated numerical margins, the two specified alternatives and the apparatus. No corresponding discrimination of models of our universe has been demonstrated.
