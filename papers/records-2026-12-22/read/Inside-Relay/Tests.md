[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Relay/Tests.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can a record reveal the interaction that wrote it?

[Interactive test](../../collection/00-RELAY.html) · [Guide](README.md) · [Paper](../../collection/Inside-Relay/Clock-writes.pdf) · [Proof sources](Checks.md)

The predictions below follow from finite quantum dynamics under the stated restrictions. No physical trial has been run. They distinguish models of a device. A successful test would not distinguish this programme from conventional quantum mechanics using the same hypotheses.

## 1. Test before drawing a conclusion

Prepare the source in a known classical bit $i$, with both receiver and clock at zero. Use a fixed autonomous generator throughout. Use the same device for both inputs. Randomize the input and stop time over fresh trials. Read all three ports, in order source, receiver, clock.

| Time in ticks | Measurement | Purpose |
|---|---|---|
| 0 | Frequency of $i00$ | Preparation quality |
| 1 | Frequency of $ii1$ | Copy fidelity |
| 2 | Frequency of $i00$ | Joint return fidelity |
| 1/2 | Frequency of $i11$ for each input separately | Primary contrast |
| 1/3, 2/3 | Same joint events on additional trials | Check curve shape |
| A small preselected fraction $s$ | Same joint events | Independent test in Section 4 |

Keep the denominator equal to the total number of trials for that input and stop time. Separate missing readings and count their possible effects in the uncertainty. Discarding trials where the source changed invalidates the event. The test uses distinguishable source labels, with no demand to clone nonorthogonal states.

Independently bound the spectral span of the entire generator, including possible hidden levels, and verify the time calibration. Establish that the basis and its port decomposition are fixed operationally, for example by independent source preparation and receiver readout. Calibration of an effective time-dependent gate sequence alone cannot certify a static three-port Hamiltonian. A reset of the visible clock alone also fails to certify the required return. Hidden systems can invalidate the pure input, spectral bound or joint return.

## 2. Predictions with exact hypotheses

At step $t=1$ and spectral cap $2\pi$, [three explicit generators](../../collection/Inside-Relay/halfway.py) give the following. The cost is the relative entropy of a uniform input mixture against each generator's own normalized equilibrium reference. For the two pair designs the cost values apply to those examples. The pair class has no asserted cost optimum here.

| Design | $D$ in nats | $P_0(1/2)$ | $P_1(1/2)$ | Difference |
|---|---:|---:|---:|---:|
| Minimum cost | 1.616676 | 0 | 1/2 | 1/2 |
| Pair A | 2.818268 | 0 | 1/4 | 1/4 |
| Pair B | 2.818268 | 1/4 | 1/2 | 1/4 |

The first and third rows agree on the signal. The second and third agree on the difference. The [Lean curves](../../collection/Inside-Relay/TwoRead.lean) explain this without fitting the couplings. The [stronger distance bound](../../collection/Inside-Relay/PairGap.lean) applies at the minimum even if the unused part of the spectrum is wider. It measures generator distance at a fixed time scale and port embedding. It does not exclude simulation with extra resources, a different embedding or time-dependent controls.

At $s=1/3$, the differences should be $1/4$ and $1/16$. Tripling Pair A preserves the correct endpoints and gives $1$ at that time. The bandwidth condition fails. A failure of either curve, even with small statistical errors, calls for checks of the device assumptions before it is interpreted as new physics. Agreement alone cannot identify an implementation uniquely.

## 3. A preselected decision rule for two specified alternatives

Fix $s=1/2$ in advance. Under the two exact alternatives, compare the empirical difference $\widehat\Delta$ with $3/8$. Above favors the minimum-cost curve, below favors the pair curve. Report ties as inconclusive. Use a separate goodness-of-fit interval to test whether both alternatives miss the data.

For $N$ independent fresh trials per input, $\widehat\Delta$ is a sum of $2N$ independent signed indicators of range length $1/N$. The one-sided Hoeffding bound for displacement $x$ is $\exp(-Nx^2)$. If a separate calibration bounds the absolute drift of the contrast by $\delta<1/8$, the chance of favoring the opposite side is at most $0.05$ under either alternative when

$$
N\ge\left\lceil\log(20)/(1/8-\delta)^2\right\rceil .
$$

This gives 192, 300 and 533 trials per input at $\delta=0,0.025,0.05$. Calibration trials, repeated looks, multiple stop times and confidence in the calibration need their own budgets. A claim of optimality requires independent control of reference, preparation rank, width and cost. The sample calculation is a decision rule under specified alternatives only.

## 4. A test that needs no reset

**Written extension.** Let $G=tH$ after subtracting the middle of its spectral window, of scaled width at most $\Omega$. Work with the fixed orthogonal input and target vectors $u_i=|i00\rangle$, $y_i=|i11\rangle$. Write $p_i(s)=|\langle y_i|e^{-isG}|u_i\rangle|^2$, $a_i=|\langle y_i|G|u_i\rangle|$.

Any scaled generator $J$ with equal magnitudes of the two specified entries obeys $`\|G-J\|_{\mathrm{op}}\ge |a_1-a_0|/2`$ by the triangle inequality. This includes any sum of one-port and two-port terms on this product space. Since $`\|G\|\le\Omega/2`$, integrating the second derivative of the unitary gives

```math
\|e^{-isG}-I+isG\|_{\mathrm{op}}\le s^2\Omega^2/8.
```

For any $s>0$ it follows that

```math
\boxed{\|G-J\|_{\mathrm{op}}\ \ge\ \tfrac12
\left[\,|\sqrt{p_1(s)}-\sqrt{p_0(s)}|/s - s\Omega^2/4\,\right]_+.}
```

Here $`[x]_+=\max(x,0)`$. A positive lower bound excludes every such $J$ as the true scaled generator. This uses no equilibrium, perfect copy, exact reset or extremal width. Very early trials see few events. Select $s$ on independent pilot data or use simultaneous error intervals before comparing several times.

## 5. A stronger halfway bound with imperfect endpoints

**Written extension.** Keep the static unitary model and the calibrated joint basis. Permit $\Omega\le 2\pi+\eta$ with $0\le\eta<\pi$. Let $F_i$ be the first-step probability of the correct $ii1$, $R_i$ the second-step probability of the correct $i00$ and $p_i=p_i(1/2)$. Define

$$
e(f)=\sqrt{2(1-\sqrt f)},\quad
\delta_i=\frac{\pi+\eta}{4\cos(\eta/2)}e(R_i),\quad
m_i=(1/2+1/\pi)\delta_i,\quad r_i=e(F_i)+\delta_i .
$$

Then with $B_i=a_i/\pi$,

```math
\begin{aligned}
B_0 &\le U_0=\sqrt{p_0}+m_0+r_0/2,\\
B_1 &\ge L_1=\max\left\{0,\sqrt{p_1}-m_1-1/2,
\sqrt{\left[([\sqrt{p_1}-m_1]_+)^2-1/4-\Omega r_1/(2\pi)\right]_+}\right\},\\
\|G-J\|_{\mathrm{op}}&\ge (\pi/2)[L_1-U_0]_+ .
\end{aligned}
```

**Proof.** Work on each input separately. Choose a phase $z$ minimizing $`\|(e^{-2iG}-z)u\|`$, which equals $e(R)$. Among the solutions of $e^{-2iL}=z$ choose $L$ nearest $-\pi$. Thus $|L+\pi|\le\pi/2$. Round each eigenvalue $x$ of $G$ to the nearest point of $L,L+\pi,L+2\pi$ to form $G'$. The largest possible distance $h$ to this triple is $(\pi+\eta)/2$. For any rounding distance $v\le h$, the phase error is $2\sin v$ and $v/(2\sin v)\le(\pi+\eta)/(4\cos(\eta/2))$. Applying this eigenvalue inequality in the input spectral weights gives

```math
\|(G-G')u\|\le\delta,\qquad \|(e^{-isG}-e^{-isG'})u\|\le |s|\delta .
```

Set $v'=e^{iL}e^{-iG'}u$, $A=\langle y|v'\rangle$ and $B=\langle y|G|u\rangle/\pi$, so $|B|=B_i$. Use Section 5 of the paper on the rounded triple. The observed halfway amplitude, after an overall phase, differs from $-A/2-iB$ by at most $\delta/2+\delta/\pi=m$. At the first step $v'$ is within $r$ in vector norm of a phase times the desired full output. For the control this gives $|A|\le r_0$ by orthogonality. For the signal $|A|\le1$ gives the first lower bound by the triangle inequality.

For the stronger signal bound, $\langle v'|G|u\rangle$ is real because the rounded signs and $G$ are diagonal in the same basis. The part of $v'$ perpendicular to $y$ has norm at most $r_1$. Consequently $|\mathrm{Im}(\overline A B)|\le r_1\Omega/(2\pi)$. Squaring the approximating amplitude gives the second lower bound. The entry argument in Section 4 completes the proof.

**Conservative example.** With $\Omega=2.01\pi$, $p_1\ge0.49$, $p_0\le0.01$, and both copy and return probabilities at least $0.999$, every pairwise scaled generator is at least $0.3839$ away to the displayed precision. At $0.99$ this certificate becomes inconclusive. With perfect endpoints, cap $2\pi$ and the exact optimal halfway values, the bound is $\pi/4$.

Use simultaneous lower confidence limits for $p_1,F_i,R_i$, an upper limit for $p_0$ and a separately justified upper limit for $\Omega$. For the six observed probabilities, independent Bernoulli samples within each group and one fixed analysis, one-sided radii $\sqrt{\log(6/\alpha)/(2N_j)}$ with each group's trial count $N_j$ suffice by a union bound. Clip limits to $[0,1]$. Model errors such as drift during a trial or unobserved environments require independent bounds.

## 6. What ran

- [Receiver simulations](../../collection/Inside-Relay/receiver.txt) check 1,449 program and width cases across seven settings. The first four binary tables repeat at a different width. Each generator is rebuilt in fixed product coordinates and diagonalized.
- [Halfway simulations](../../collection/Inside-Relay/halfway.txt) check three designs at three step lengths and 301 fractional times in each setting. They include the high-width failure and the sample counts.
- [Perturbation checks](../../collection/Inside-Relay/robust.txt) test the two written certificates against actual matrix elements in 1,500 synthetic perturbations. One thousand are pairwise. The others add a general Hermitian perturbation. A common rescaling tests timing changes that preserve the relative stop times.
- [Distributed readings](../../collection/Inside-Relay/many.txt) compare twelve exact constructions with grid-based linear feasibility tests. Failing to find a feasible grid solution below threshold is a computational control. The continuum argument is in sections 6 and 7 of the [paper](Proof.md).

These simulations use known synthetic input models. The experimental proposal, error bounds and calculations outside the Lean index remain available for independent mathematical and physical review.
