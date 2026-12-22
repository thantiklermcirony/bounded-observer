[All studies](../../ORDER.md) · [Original source](../../collection/Physical-Reader/Memory.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What does it cost to keep the sign of a reading?

**Bounded Observer · A quantum memory at the receiver · 21 December 2026**  
[Guide](README.md) · [Joint readings](Joint.md) · [Calculation](../../collection/Physical-Reader/memory.py) · [Results](../../collection/Physical-Reader/memory.txt)

Suppose a signal has already reached one oscillator. A bit must say which of two opposite displacements was sent. We can write the bit with a smooth finite pulse and recover it after any one storage cell flips. In the example below, **16.48% of decisions are still wrong**. Even perfect access to that oscillator coordinate would leave 15.87% wrong. The two input distributions overlap.

There is also a cost to closing the gap. For the Gaussian inputs and coordinate-preserving readers specified below, the smallest **excess** error scales as the inverse square of the allowed increase in oscillator energy at large budgets. This is a result about one physical way to make a record. The field collection, phase reference and control programme are inputs.

## 1. From one quadrature to one bit

Use dimensionless quadratures $[Q,P]=i$ and bare energy $H_0=\hbar\omega(Q^2+P^2)/2$. Take the receiver at the end of collection, with finite mean energy. Its incoming state may still be entangled with the field. For example, if $Q=Q_0+gF$ with independent commuting contributions, $Q_0$ has variance $v_0$ and $F$ variance $s^2$, the variance at the reader is $v_0+g^2s^2$. Any disturbance from earlier collection belongs in the incoming law.

Prepare four degenerate two-level cells $A,B,C,D$ in zero. Give the first cell the interaction-picture unitary

```math
U_a=\exp[-i\theta_a(Q)Y_A],\qquad
\theta_a(q)=\frac{\pi}{4}\,[1+\mathrm{erf}(q/a)],\qquad a>0 ,
```

where $Y$ is the Pauli matrix. At coordinate $q$ the two amplitudes are $\cos\theta_a(q)$ and $\sin\theta_a(q)$. Let 1 mean positive. For density $r$ of $Q$ the probability of 1 is

```math
\Pr(1)=\int r(q)h_a(q)\,dq,\qquad h_a(q)=\sin^2\theta_a(q).
```

This follows by tracing out the oscillator in the coordinate representation. It requires no prior measurement of $q$. The two conditional operators on the oscillator are the same cosine and sine. At zero the response is a fair coin. At $|q|\ge a$ the probability of disagreeing with the sign of $q$ is at most $\sin^2[(\pi/4)\mathrm{erfc}(1)]\simeq0.0151853$.

The coordinate distribution is unchanged when the bit is ignored. The conjugate changes by $`U_a^\dagger P U_a=P-\theta'_a(Q)Y_A`$. Since the blank cell has zero mean $Y$, the mean momentum stays fixed and the variance increases by $`\langle(\theta'_a)^2\rangle`$. Thus the added mean energy in units of $\hbar\omega$ is exactly

```math
w_a=\frac12\int r(q)\theta'_a(q)^2\,dq
=\frac{\pi}{8a^2}\left\langle e^{-2Q^2/a^2}\right\rangle
\le \frac{\pi}{8a^2}. \tag{1}
```

Both output amplitudes have bounded derivatives at fixed $a$. Finite input energy implies finite energy in every branch of positive probability. The bound in (1) is on the average over outcomes.

## 2. A numerical decision, with all the input noise retained

Take equal priors and $Q$ laws $N(\pm\mu,\sigma^2)$ with $\mu,\sigma>0$. Write $f$ for the positive-input density. For any response $0\le h\le1$, pointwise selection of the larger density gives the minimum error $`e_*=\Phi(-\mu/\sigma)`$ among decisions using $Q$ alone. Here $\Phi$ is the standard normal distribution function. Splitting at zero gives

```math
e(h)-e_*=\frac12\int_0^\infty [f(q)-f(-q)]\,[1-h(q)+h(-q)]\,dq . \tag{2}
```

For our symmetric response $`e(h_a)=\int f(q)h_a(-q)\,dq`$. Completing the square in (1) gives

```math
w_a=\frac{\pi}{8a\sqrt{a^2+4\sigma^2}}
\exp\!\left(\frac{-2\mu^2}{a^2+4\sigma^2}\right).
```

Set $\mu=\sigma=1$. For either signal, draw a packet centre from $N(\pm1,1/2)$. Prepare a minimum-uncertainty oscillator packet at that centre with zero mean momentum and $Q,P$ variances $1/2$. Thus $`\langle H_0\rangle=1.25\,\hbar\omega`$ before writing and $`e_*=0.158655254`$. There is no incoming probability current. The last column is the best energy cost for the same required sign accuracy outside $[-a,a]$, derived in section 4. It allows other response curves inside the interval.

| Width $a$ | Decision error | Excess over $`e_*`$ | Added energy $w_a$ | Infimum for margin |
|---:|---:|---:|---:|---:|
| 1 | 0.181527 | 0.022872 | 0.117722 | 0.104496 |
| 0.5 | 0.164824 | 0.006168 | 0.237970 | 0.211781 |
| 0.25 | 0.160228 | 0.001573 | 0.476340 | 0.423957 |
| 0.125 | 0.159051 | 0.000395 | 0.952733 | 0.847964 |

**Two pointers.** In the [joint model](Joint.md) take the physical output coordinates $Q_j=g_j M_j$ with $g_1=2^{-1/4}$, $g_2=2^{1/4}$ and calibrated records $M_j$. If each calibrated marginal has the Gaussian law above, use widths $g_j a$. Each error is unchanged and each energy increment in its own oscillator units is $w_a/g_j^2$. At equal frequencies and $a=0.5$ the sum is $`0.504810\,\hbar\omega`$. This follows from (1) with two fresh cells and requires no statistical independence between the two records. The displaced means are additional signal preparations. These costs start after delivery and exclude the costs of preparing and transporting those signals. The binary answers alone cannot meet the joint model's calibration for arbitrary real means.

## 3. Protect the answer and pay for the gates

Copy the computational label of $A$ to $B,C$ by two controlled flips. The amplitudes now multiply $|000\rangle$ and $|111\rangle$. During storage allow a flip of any one of the three cells. Repeat the two controlled flips from $A$, then flip $A$ if both $B,C$ are 1. Finally copy $A$ to $D$. For either written value $b$ the result in the order $A,BC,D$ is

| Storage fault | Final registers |
|---|---|
| None | $b,00,b$ |
| Flip $A$ | $b,11,b$ |
| Flip $B$ | $b,10,b$ |
| Flip $C$ | $b,01,b$ |

The amplitudes of both branches survive for each fixed flip. Tracing out $A,B,C$ gives a diagonal destination with exactly the probabilities of section 1. Two distinct flips invert the answer. More generally any channel confined to one cell during storage leaves the **binary probabilities** intact. Each branch has two untouched agreeing cells, so every output component of that branch decodes to its own value. A phase fault can still damage coherence. This construction assumes clean writing, correction and destination gates. It supplies one use with the error information retained in $B,C$.

Here is a bounded drive for every step. During each slot of duration $T$ take a smooth nonnegative envelope $g(t)$ of area one, proportional to $\exp[4-1/(u(1-u))]$ for $`0<u=t/T<1`$ and zero outside. Its peak is $b_{\max}/T$ with $b_{\max}\simeq2.605407$. For the first slot the laboratory interaction is
$$
H_{\rm int}(t)=\hbar g(t)\theta_a(Q\cos\omega t-P\sin\omega t)Y_A .
$$
Free rotation takes this exactly to $\hbar g(t)\theta_a(Q)Y_A$ in the interaction picture. This assumes control of a bounded nonlinear function of a rotating quadrature with a supplied phase standard. The envelope is smooth and the operator acts smoothly in time on rapidly decreasing smooth wavefunctions. The construction needs no claim of norm differentiability of the rotating operator.

For two-cell gates set $P_\pm=(I\pm X)/2$, $V=P_++iP_-$, so $V^2=X$. Use $H_{\rm int}=\hbar g(t)G$ with $G=-(k\pi/2)|1\rangle\langle1|\otimes P_-$ to apply controlled $V^k$. For an unconditional fault omit the control. Implement the doubly controlled flip in chronological order by
$$
C\to A:V,\quad B\to C:X,\quad C\to A:V^\dagger,\quad B\to C:X,\quad B\to A:V .
$$
Indeed the power on $A$ is $c-(c\mathbin{\oplus}b)+b=2bc$ for the incoming control values $b,c$, and both controls return unchanged.

With $j=0$ or 1 deliberately injected flips, the circuit uses $11+j$ pulses including the write, plus any chosen idle time. Seven controlled flips, three controlled square roots or inverses and the first rotation give

```math
\sup_t\|H_{\rm int}\|\le\pi\hbar b_{\max}/T,\qquad
\int\|H_{\rm int}\|\,dt=(9+j)\pi\hbar .
```

The second quantity has units of action. **Net mean work** with interactions off at both ends is $\hbar\omega w_a$. During writing the mean interaction vanishes and the bare increase is $w_a$ times the squared accumulated pulse area in oscillator units. During each digital gate the bare energy is fixed and $\langle G\rangle$ is constant. Even counting each upward excursion of the mean total energy, the supplied work is at most $\hbar\omega w_a+(8.5+j)\pi\hbar b_{\max}/T$. This accounts for the driven system. It excludes the manufacture and reset of the blanks, the internal losses of a drive and the energy needed to build its clock. An uncontrolled physical fault has no prescribed work cost here.

**Finite control precision.** If the generator in each slot is correct and only the pulse area has fractional error at most $\delta$, the destination probability changes by at most $(9+j)\pi\delta$. Indeed the operator norm change of each exponential is bounded by $\delta$ times its generator norm. Telescope the product of unitaries and use that the change in any binary probability is bounded by the norm difference of the two purified output vectors. For one injected flip and $\delta=10^{-4}$ the extra uncertainty is below $0.00315$. Errors in the phase reference or in the shape of the function of $Q$ need their own bounds.

## 4. A sharp price for resolving a threshold

Consider **any** write that preserves the coordinate by acting as a unitary on a blank register at each $q$. Include additional isolated ancillas in that register. Write $\chi(q)$ for the resulting normalized register vector and $h(q)=\langle\chi(q),M\chi(q)\rangle$ for a fixed binary effect $0\le M\le I$. Assume locally absolutely continuous amplitudes and a positive smooth incoming density $r$ near the threshold. Set $`s(q)=\|(I-|\chi\rangle\langle\chi|)\chi'\|`$.

For a purified incoming wavefunction $\Psi(q)$, $`r=\|\Psi\|^2`$. The outgoing squared derivative is

```math
\|(\Psi\otimes\chi)'\|^2
=\|\Psi'+\langle\chi,\chi'\rangle\Psi\|^2+r s^2 .
```

Thus the outgoing kinetic energy in oscillator units is at least $\tfrac12\int r s^2$. If the incoming current $`\mathrm{Im}\,\langle\Psi,\Psi'\rangle`$ vanishes pointwise, the same lower bound holds for the **increase** $w$, since $\langle\chi,\chi'\rangle$ is imaginary. The current condition applies to the mixture in section 2.

By subtracting $hI$ from $M$ when differentiating and using $M^2\le M$, one obtains $|h'|\le2\sqrt{h(1-h)}s$. Consequently the angular response $\varphi=\arcsin\sqrt h$ satisfies $|\varphi'|\le s$. The endpoint statement follows by first replacing $h$ by $(1-2\delta)h+\delta$ and then letting $\delta$ decrease to zero.

Demand error at most $0\le\epsilon<1/2$ for either sign whenever $|q|\ge d$, with $d>0$ and $r>0$ throughout $[-d,d]$. The angle must turn by at least $\Delta=\pi/2-2\arcsin\sqrt{\epsilon}$ on this interval. For zero incoming current, weighted Cauchy–Schwarz gives
$$
\boxed{\displaystyle w\ge
\frac{\Delta^2}{2\int_{-d}^{d}dq/r(q)}} . \tag{3}
$$
This infimum is sharp at zero incoming current. Use a real two-amplitude rotation, constant at $\arcsin\sqrt{\epsilon}$ to the left and $\pi/2-\arcsin\sqrt{\epsilon}$ to the right. Inside, take the angular derivative proportional to $1/r$ with integral $\Delta$. Smooth cutoffs just inside the endpoints, renormalized to the same integral, approach the cost in (3). For the table use the equal mixture $r(q)=[f(q)+f(-q)]/2$, $d=a$ and $\epsilon=h_a(-a)$.

As $d$ shrinks the cost grows as $r(0)\Delta^2/(4d)$. A sharp sign projection on a packet of nonzero density at the origin would introduce a jump in the output amplitudes and infinite kinetic energy. A gap in the incoming support, a destructive measurement or permission to use additional information about the incoming signal changes the problem.

## 5. The price in average decision error

For the zero-current Gaussian mixture, let $B>0$ be the budget for $w$ and $e_B$ the infimum of $e(h)$ over the readers in section 4 with $w\le B$. Fix $q_0>0$. On $[0,q_0]$ we have $r(q)\ge r_0$ and $f(q)-f(-q)\ge D_0q$, where
$$
r_0=\frac{e^{-(q_0^2+\mu^2)/(2\sigma^2)}}{\sqrt{2\pi}\sigma},
\qquad D_0=2\mu r_0/\sigma^2 .
$$
These follow by writing the sum and difference with hyperbolic cosine and sine. Since $|h'|\le s$, Cauchy–Schwarz gives $|h(q)-h(-q)|\le2\sqrt{Bq/r_0}$. Hence the second bracket in (2) is at least $1/2$ out to $L=\min(q_0,r_0/(16B))$. Integrating yields

```math
e_B-e_*\ge D_0 L^2/8>0 .
```

Conversely choose $a=\pi/(16\sigma B)$ in section 2. Then $w_a\le B$. Use $f(q)-f(-q)\le2q\sup|f'|$ in (2) and substitute $q=au$. The excess is at most $`2a^2\sup|f'|\int_0^\infty u h_1(-u)\,du`$, finite by Gaussian decay. Together these bounds give

```math
\boxed{e_B-e_*=\Theta(B^{-2})\quad (B\to\infty)} .
```

The constants in this rate bound need not be optimal. At fixed finite $B$ no enlargement of the blank register closes the gap within this class.

## 6. If every run must have a hard energy ceiling

Finite mean energy allows arbitrarily high oscillator levels. A separate finite construction approximates the **bit statistics**. Restrict to the first $N$ levels with projection $\Pi_N$ and take the positive contraction $E_N=\Pi_N h_a(Q)\Pi_N$ on that subspace. Use the finite matrix $\arcsin\sqrt{E_N}$ in place of $\theta_a(Q)$ in the interaction picture. The sine squared is exactly $E_N$, the interaction norm bound survives, and bare energy never exceeds $(N-1/2)\hbar\omega$. Thus the absolute net work is at most $(N-1)\hbar\omega$. With four cells this uses $16N$ dimensions. We do not assume the coordinate-preservation premise or the work formula (1) for this different instrument.

Assume the corresponding normalized projected input is supplied. If the omitted weight is $p<1$, the bit probability changes by at most $\sqrt p$. Indeed the input purification and its normalized projection have overlap $\sqrt{1-p}$, and the difference of their projectors has two possible nonzero eigenvalues $\pm\sqrt p$. Any binary effect therefore changes in expectation by at most $\sqrt p$. With incoming mean excitation $\bar n$, $p\le\bar n/N$.

For a coherent packet of mean $+1$, variance $1/2$ and $a=0.5$, the full error is $0.089219979047$. Twelve levels give $0.089219973301$, a change below $6\times10^{-9}$, with a Poisson-tail bound below $5.7\times10^{-7}$. This checks one finite approximation. Preparing the projected state from a delivered continuum signal is an additional task.

## 7. What if the arriving coordinate is spread across the receiver?

There is a separate cost for a direct **collective** write on the outgoing probe field of the [radial calculation](../../collection/Physical-Reader/receiver.py). Use its units $R=c=\hbar=1$. After the interaction has ended let $`Q_w=\int w(\mathbf x)\chi(\mathbf x)\,d^3x`$ for one free probe with momentum density $\Pi$. Assume the first rotation can act on $Q_w$ in the interaction picture. This assumption requires control across the receiving region. The earlier single-oscillator cost cannot simply be assigned to this field.

The equal-time commutator shifts $\Pi(\mathbf x)$ by $`-w(\mathbf x)\theta'_a(Q_w)Y_A`$, leaving the field itself unchanged. For the usual free scalar Hamiltonian the gradient and mass terms therefore cancel in the energy difference. The blank cell removes the cross term. The extra energy in units $\hbar c/R$ is

```math
\frac12\|w\|_2^2\langle\theta'_a(Q_w)^2\rangle .
```

Equivalently one can first subtract the vacuum energy at finite mode cutoff. The squared norm of the projected smearing converges to $`\|w\|_2^2`$ and the derivative is bounded and continuous. Smooth smearing gives convergence of the coordinate distribution in the free-field representation.

Use $w=-216\pi h/\sqrt{C_{\rm ref}}$, where $h$ is the unit-integral radial bump proportional to $\exp[-16r^2/(1-16r^2)]$ inside $r<1/4$ and zero outside. Choose $C_{\rm ref}=0.075579680$ from the [numerical receiver result](../../collection/Physical-Reader/receiver.txt). Then $`\|h\|_2^2\simeq31.61283`$ and $`\|w\|_2^2\simeq1.92604\times10^8`$. **If** $Q_w$ has the same two Gaussian input laws as the table, one direct write at $a=0.5$ adds about **$`4.58\times10^7\,\hbar c/R`$**. For two such independent probe species the two energy increments add. The number depends strongly on gain, smearing and state. It is an example for this choice of interaction. A spatially local device that transfers this field average to one cell still needs a construction.

The [standard-library calculation](../../collection/Physical-Reader/memory.py) checks the outgoing kinetic energy by differentiating amplitudes, compares two quadrature meshes, tests all sixteen register columns for each of seven fault patterns, and integrates truncated oscillator wavefunctions. The [log](../../collection/Physical-Reader/memory.txt) contains model calculations. No physical trial was made. A measured change in the destination statistics under an isolated single storage flip, beyond calibration uncertainty, would challenge the implementation assumptions.
