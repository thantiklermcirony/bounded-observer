# Can the clocks tell which meeting this is?

**R69 · A sharp spatial and internal resource threshold for three possible snapshots**  
[Earlier single passage](../../R68/Flight/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Lattice.lean) · [Compiler](Lean-log.txt)

A pair of clocks on a circle can be extremely close at launch, after one turn, and after two. In a single snapshot, can their joint state tell us **which** of these three encounters we have seen?

For the specified free evolution, half-aperture $L/64$ and a target of 99% joint success at each of the three times, **72 consecutive momentum slots and three internal alternatives suffice**. Within the stated class, fewer slots fail the position test, and fewer internal alternatives fail the counting test. The numbers depend on the aperture, the near-linear momentum band, the allowed mass shifts and the number of labels.

The result concerns the information available to one calibrated quantum measurement. The test supplies a snapshot at one of three possible instants. The reader receives no timestamp, prior observation or count of earlier visits. An autonomous detector that must choose when to interact faces additional constraints. We grant coherent access to the internal labels. This can require a phase reference and energy exchange.

## 1. Finite circle and free dynamics

Use the [R68 free propagation](../../R68/Flight/README.md) with the same prescribed expanding background. Replace the line by $\xi=(X_A-X_B)/L\bmod 1$ and momenta $q_n=2\pi n$. Write $s=t/L$, $P=2^{34}$, and $a(s)$ for the longitudinal scale. Each internal alternative has opposite rest-mass shifts $r,-r$ with $|r|\le13$ in units of $1/L$. The dimensionless generator is diagonal with eigenvalues
$$
 e_r(q,s)=\sqrt{(P+r)^2+q^2/a^2}+
           \sqrt{(2P-r)^2+q^2/a^2}.
$$
There are no earlier interactions. The clock is a coherent superposition of these fixed alternatives. No external reference changes in flight. In the threshold problem the occupied modes lie in $|q-P|<227$ and in a block of consecutive slots. Count the full span including any holes.

The central displacement $D$ in periods and the two unshifted ages $U,V$ in units of $L$ start at zero. With $f=\sqrt{1+a^2}$ and $g=\sqrt{1+4a^2}$ they satisfy
$$
 D'=(1/f+1/g)/a,\qquad U'=a/f,\qquad V'=2a/g .
$$
For $s\le2$, $1\le a\le\exp(2\sqrt{\delta/3}+2\delta)<1.01784$ with $\delta=(\sqrt2+\sqrt5)/2^{14}$. Indeed both expansion rates start at $\sqrt{\delta/3}$ in scaled time and stay positive, since their equations have positive sources $(\rho\pm p)/2$ after using the volume integrating factor. Density decreases, so each scaled rate has derivative at most $\delta$. This assumes the same classical two-stream source whether or not we insert the test packet. Then $`1.11<D'<1.16`$, and the three snapshots $s_\ell$ with $D(s_\ell)=\ell$ for $\ell=0,1,2$ all occur before $s=2$.

## 2. A uniform recurrence estimate

For any centred band of width $B$ the state differs in norm by at most
$$
 \epsilon_s=s\frac{(B/2)^2+r_{\max}^2}{P}
$$
from a translated packet with each alternative multiplied by $e^{ir(V-U)}$, up to an overall phase. To see this, expand $e_r$ about $(q,r)=(P,0)$. The first momentum derivative integrates to $D$, the first mass-shift derivative to $U-V$. For $\sqrt{m^2+q^2/a^2}$ the Hessian norm in $(m,q)$ is bounded by $1/m$ for $m>0$, $a\ge1$. The two Hessian bounds sum to less than $2/P$. Taylor's remainder and $|e^{ix}-1|\le |x|$ give the claim on every occupied mode. The bound holds for any normalized superposition, including different orbital envelopes for different internal alternatives.

At a winding, $e^{-iq_n\ell}=1$ on every mode. Thus the orbital translation disappears *exactly* in the comparison state. For $B=454$, $r_{\max}=13$, the full state error is below $0.00000602$ through two time units. For normalized pure states, probabilities of any effect change by at most the norm error. Indeed the trace distance equals $`\sqrt{1-|\langle x,y\rangle|^2}\le\|x-y\|`$, obtained by diagonalizing the difference of the rank-one projectors in their span.

## 3. Exactly how many momentum slots?

Success requires the relative coordinate to be within $w=1/64$ periods of zero. For a normalized amplitude vector $c$ on $N$ consecutive slots the probability is $c^\dagger K_N c$, with

```math
 (K_N)_{jk}=\int_{-w}^w e^{2\pi i(j-k)\xi}d\xi
 =\begin{cases}2w&j=k,\\
 \sin(2\pi w(j-k))/(\pi(j-k))&j\ne k.\end{cases}
```

Every orbital reduced state has the same upper bound $\lambda_{\max}(K_N)$ by convexity. Moving the aperture only conjugates the matrix by diagonal phases.

The [interval calculation](check.py) proves $0.98964I-K_{71}$ positive definite by successive positive pivots at 192 bits. For a pivot $a>0$ and remaining column $c$, complete the square and replace the trailing block $M$ by $M-cc^\top/a$. The argument applies to real and imaginary parts separately. Every smaller consecutive span embeds by zero padding. This rules out 99% at even one instant.

For the upper construction the 72 labels are $n=2734261102+k$ with $-35\le k\le36$. Set $x_j=(2j-71)/72$ for $0\le j<72$ and normalize the real coefficients
$$
 c_j\propto 100-128x_j^2+47x_j^4 .
$$
The aperture probability is $0.9904853860\ldots$. The same pivot test gives $\lambda_{\max}(K_{72})<0.99051$. The quartic witness avoids relying on the accuracy of a computed eigenvector.

## 4. A counting limit even with perfect spatial access

Suppose the three snapshots are equally likely. For $d$ internal mass alternatives their comparison states live in a subspace of dimension at most $d$. Each is a linear combination of the same $d$ initial branch vectors with only their phases altered. A mixed preparation can be treated by averaging over pure preparations. An inert reference does not change the argument.

For any measurement with effects $M_0,M_1,M_2$ summing to at most the identity, compress to that subspace. The correct probability in each state is at most the trace of its compressed effect. Summing across the three states and dividing by three bounds the mean success by
$$
 P_{\mathrm{count}}\le d/3+\max_\ell\epsilon_{s_\ell}.
$$
Counting only correct answers inside the aperture cannot increase the rate. If every snapshot achieves 99%, the mean must do so too. This excludes $d\le2$ in the specified band. Reading only the orbit gives at most $1/3+\max_\ell\epsilon_{s_\ell}$ even with several alternatives, since tracing out orthogonal internal labels erases all relative phases in the comparison.

## 5. A calibrated third alternative achieves the target

In units of $1/L$ choose $r_j=12.83j$ for $j=-1,0,1$, and start with equal amplitudes and the same quartic envelope. Divide the delay rate by the displacement rate and rationalize,
$$
 \frac{d(V-U)}{dD}=\frac{3a^2}{(f+g)(2f+g)} .
$$
This increases with $a$ because both $f/a$ and $g/a$ decrease. Substitution of the two scale bounds proves that every turn contributes a phase $`12.83\,\Delta(V-U)`$ within $0.01268$ radians of $2\pi/3$. The chosen mass spacing is a calibration input.

Measure the orthogonal vectors $F_\ell=\sum_{j=-1}^1e^{2\pi ij\ell/3}|j\rangle/\sqrt3$ jointly with the spatial aperture. At snapshot $\ell$, the accumulated mismatch $x$ has magnitude below $2(0.01268)$. The comparison state has label success $[(1+2\cos x)/3]^2>0.999571$. It factors from the orbit. Multiplying by the aperture probability, then subtracting the single joint norm bound, yields
$$
 P(\text{inside and label correct}\mid s_\ell)
 >0.990485(0.999571)-0.00000602>0.99005 .
$$
No event outside the aperture is postselected away. This is a per-snapshot guarantee across three alternative runs. Measuring at all three instants on one run would change the state.

An independent numerical integration of all 216 amplitudes gives the following illustrative probabilities. The interval guarantee uses only the scale bounds above.

| Visit | $s$ | Joint success |
|---|---:|---:|
| Launch | 0 | 0.99048539 |
| First return | 0.87156930 | 0.99045249 |
| Second return | 1.75378599 | 0.99047736 |

## 6. What happens to the earlier bandwidth scan?

The allowed mode nearest $P$ has offset $-1.9209353677\ldots$. Sampling the R68 cosine envelope at legal momenta and renormalizing gives these launch probabilities.

| Width $B$ | Slots | Within $L/64$ |
|---:|---:|---:|
| 1 | 0 | Preparation impossible |
| 8 | 1 | 0.031250 |
| 64 | 10 | 0.254820 |
| 256 | 41 | 0.816251 |
| 512 | 82 | 0.993407 |
| 1024 | 163 | 0.998919 |
| 4096 | 652 | 0.999985 |

In particular a single mode has uniform position density. The narrow end of a continuous-line visibility scan cannot serve as evidence for well-separated encounters on this circle. For $B=1024$ and $r=\pm5$ the norm budget through $s=2$ is $0.00003053$. Let $p$ denote launch aperture probability. A projection onto the complement of the moving aperture has norm at most $\sqrt{1-p}+\epsilon_s$. At a central encounter this bounds the miss probability by $0.001084$ after squaring. When $D$ is more than $1/32$ from an integer the same bound applies to a contact at zero, by disjointness of the two windows. This is an instantaneous bound. An always-on coupling could accumulate amplitude over time and would also have acted at launch.

**A useful control.** The R68 shared excitation with shifts $\pm5$ gives ideal minus probabilities of zero, approximately $0.52805$ and approximately $0.99637$ across the three snapshots. Yet the optimal three-way success at $B=1024$ is within $0.00003053$ of $2/3$ for equal priors and unrestricted access without the aperture condition. The upper bound is section 4. For the lower bound let the ideal phases be $0,\alpha,\beta$, where each successive arc is in $(1.62,1.65)$ by the delay bound. All three circular gaps are less than $\pi$. Normalize the positive weights
$$
 (w_0,w_1,w_2)\propto(\sin(\beta-\alpha),-\sin\beta,\sin\alpha).
$$
Their weighted phase vectors sum to zero by the sine difference identity. For the equal-amplitude qubit states $\psi_\ell$ at these phases, $2w_\ell|\psi_\ell\rangle\langle\psi_\ell|$ sum to the identity and achieve ideal mean success $2/3$. The calibrated decoder needs the phases. Its conditional performance differs significantly by label. In particular this average gives no uniform two-thirds guarantee.

## Checks and scope

[The script](check.py) uses interval arithmetic for mode membership, aperture matrices, Taylor budgets, phase ranges and success constants. Its last block uses floating-point trajectories and directly propagates the discrete modes by quadrature after rationalizing the large energy differences. [Lean](Lattice.lean) checks the finite Schur identity, scalar inequalities, counting arithmetic, phase balance and the delay formula. The matrix enclosure, operator arguments, and physical assumptions are outside Lean.

The spatial coordinate is relative and no centre-of-mass reading is supplied. If an observer can retain a count from past encounters, access a separate cosmic clock, detect the changing geometry, spread widely enough to resolve dispersion or use additional evolving degrees of freedom, the counting bound need not apply. In particular the threshold does not supply the energy, timing or local dynamics needed to implement the Fourier measurement.
