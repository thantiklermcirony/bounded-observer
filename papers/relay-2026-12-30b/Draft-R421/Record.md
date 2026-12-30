# A finite clock that writes an answer and leaves time to read it

**Daniel John Murray · Bounded Observer R421 · 30 December 2026 · Written construction for review**

[Guide](README.md) · [The R420 pointer](../Draft-R420/Pointer.md) · [Calculation](record.py) · [Transcript](record.txt)

A clock can write the result of a pointer experiment into two distinguishable states. The observer can arrive during a whole interval, read the stored sign and leave it for a later reader. The clock, selector, pointer and archive below evolve under one time-independent Hamiltonian. The price is a special initial state, engineered couplings and an eventual loss of the guarantee.

**Result.** For a chosen rate $r>0$ and drive $l>0$ this machine approximates one binary statistic of an exponentially interrupted pointer. The error bound is uniform in the unknown detuning, including arbitrarily large gaps. The rate is programmed into a finite set of evolution speeds. The laboratory duration has no exponential distribution. In particular this construction cannot establish that a natural source of interruptions obeys that law.

## 1. The target and three limits on exactness

As in [R420](../Draft-R420/Pointer.md), use three copies, the bare energy $H_B=H_1+H_2+H_3$ and the commuting detuning operator
$$
 D=xH_1+yH_2-(x+y)H_3-uI .
$$
In a sector $D=d$ start the pointer at $|0\rangle$, the positive $Z$ state, and evolve with $K_d=(dZ+lX)/2$. Choose one observable $Q=X,Y$ or $Z$ in advance. With an independent exponential wait of rate $r$, the target means are

```math
 (X_*,Y_*,Z_*)=\left(\frac{ld}{s},-\frac{lr}{s},1-\frac{l^2}{s}\right),
 \qquad s=r^2+l^2+d^2 .
```

The two probabilities are $`(1\pm Q_*)/2`$. More generally any fixed unit Pauli axis works, using its dot product with this mean vector. Average over the occupied sectors. The claim below holds conditionally in every sector and hence also for mixtures. Distinct sectors retain orthogonal system labels throughout.

* A finite unitary source launched wholly in a waiting subspace has zero initial derivative of its survival probability in that subspace. An exponential with positive rate has derivative $-r$. Monitoring the source changes the experiment.
* For a fixed finite Hamiltonian affine in $d$, a fixed launch, an effect and a fixed inspection time, the probability extends to an entire function of complex $d$. Use the product $e^{itG(d)}P e^{-itG(d)}$ in the expectation. The target $Z$ flip probability $l^2/(2s)$ has poles. Agreement throughout a real interval would force the entire function times $s$ to equal $l^2/2$ even at a zero of $s$. Thus an exact universal finite-time implementation in this class is impossible.
* In a closed finite system the probability of a blank at time $t$ is a finite exponential sum. If zero on any open interval, it is zero also at launch. Even approximate storage with blank probability uniformly below one cannot last forever from a certain blank. Simultaneous recurrence of the finite eigenphases brings the state arbitrarily close to launch. For example partition the phase torus into increasingly small boxes and subtract two integer times in the same box. Either these differences grow along a subsequence or there is an exact period.

## 2. Supply a distribution of effective waits

Let $M\ge1$. Prepare a neutral selector with amplitudes $\sqrt{w_j}$ in orthogonal states $j=1,\ldots,M$ and define the diagonal operator $T$ with entries $\tau_j$, where
$$
 w_j=\frac{2j-1}{M^2},\qquad \tau_j=\frac2r\log(M/j).
$$
The selector stays coherent and its labels are left intact. For the marginal sign statistics this implements a mixture. There is no need to learn $j$.

For the error calculation alone take a classical exponential variable $t$ and write $q=e^{-rt/2}$. It has density $2q$ on $[0,1]$. Round $q$ up to $j/M$ to obtain $\tau_j$ with probability $w_j$. This rounds time downward, so $\sum w_j\tau_j^2\le2/r^2$. Also

```math
 \mathbb E(t-\tau_j)
 =\frac4r\sum_j\int_{(j-1)/M}^{j/M} q\log\frac{j}{Mq}\,dq
 \le\frac4r\sum_j\int_{(j-1)/M}^{j/M}(j/M-q)\,dq
 =\frac2{rM}.
```

Use the following shifted generator throughout the construction,

```math
 B_d=K_d-dI/2=\begin{pmatrix}0&l/2\\l/2&-d\end{pmatrix}.
```

It produces the same isolated pointer probabilities. Crucially $`\|B_d|0\rangle\|=l/2`$ for every $d$. The norm distance between the shifted pointer states at any two times is at most $l/2$ times the time difference by integrating the derivative. The error of the mixture in total variation for any one sign measurement is therefore at most $l/(rM)$.

## 3. Build the autonomous writer

Fix a physical midpoint $`t_*>0`$ and an odd integer $n\ge3$. The clock has positions $0,\ldots,n$ and a real symmetric tridiagonal Hamiltonian $C$ with zero diagonal and link strengths

```math
 C_{j-1,j}=\frac{\pi}{4t_*}\sqrt{j(n+1-j)} .
```

This is the [Christandl et al. transfer chain, equations 13–14](https://arxiv.org/pdf/quant-ph/0309131#page=3), also used in [R418](../Draft-R418/Internal.md). The new task is to leave a readable sign over an interval and bound the reliability of that sign after inspection. Put $P_L$ on positions $0$ through $(n-1)/2$ and $P_R=I-P_L$.

The archive has orthogonal states blank, $+$ and $-$. Let $W$ swap blank with the corresponding label controlled by the two spectral projections of $Q$. Define $\mathcal W=P_L\otimes I+P_R\otimes W$. With identities on unaffected factors implicit, use

```math
 G=hH_B+\mathcal W\left(C+P_L\otimes(T/t_*)\otimes B_D\right)\mathcal W^\dagger .
```

Here $B_D$ replaces $d$ by $D$. Only the central clock link acquires the gate $W$. The pointer drive and detuning act on the left. On the right the archive and pointer are idle. Start the clock at zero, the selector as above, the pointer at $|0\rangle$ and the archive blank. No gate is changed at the midpoint. In the frame before conjugation the archive stays blank. In the laboratory frame every component on the right has a sign correlated with an orthogonal pointer state. Tracing out clock and pointer therefore gives an exactly diagonal archive, including the possible blank.

This construction uses $6M(n+1)$ auxiliary dimensions including the pointer. The central link strength is $`\pi(n+1)/(8t_*)`$, and the greatest controlled rate is $`2\log(M)/(rt_*)`$. The shift $-D/2$ **is a real control term** on the left of the clock. Dropping it can change clock transport, even though it is a scalar in a fixed isolated pointer experiment.

The clock, selector, pointer and labels have zero assigned bare energy. We have $[G,H_B]=0$ and the time-independent total generator $G$ is itself conserved during undisturbed operation. The chosen baseline $hH_B$ contributes no sign information. For $x,y>0$ taking $`h>(x+y)\max_j\tau_j/t_*`$ suffices to keep all three conditional coefficients of $H$ positive. Neither conservation statement provides the initial clock state, a blank archive or the specified controls. A final inspection is an added operation.

## 4. A bound on a durable answer

Read the archive at any fixed time in $`[3t_*/2,2t_*]`$. More generally take any finite list of such times and inspect the **same archive** by ideal copies of its label in the blank, $+$, $-$ basis. These inspections use extra receivers. They do not interrogate the original pointer afresh.

Compare with one ideal exponentially stopped sign repeated unchanged at every inspection. Define

```math
 e_n=\frac{2\sqrt{2}\,l}{r\sqrt{\pi n}}+
 e^{-n\pi^2/64}+
 \frac{\sqrt2\,\pi(n+1)}{16}e^{-(n-1)\pi^2/64}.
```

The total variation distance of the entire list from that ideal list is at most
$$
 \boxed{e_n+\frac{l}{rM}.}
$$
The probability that any inspection finds a blank or that two inspections disagree is at most $e_n^2$. The probability bounds can be capped at one. Counting a blank by a preassigned sign gives an absolute error in the mean of at most $2(e_n+l/(rM))$. These estimates allow unrecorded inspection times drawn independently inside the window. No trial is discarded.

**Transport to the window.** Write $c_s=e^{-isC}|0\rangle_{\rm clock}$. The position distribution is binomial with parameter $`p_s=\sin^2(\pi s/(4t_*))`$. Indeed $C$ is the restriction of a sum of $n$ independent bit flips of strength $`\pi/(4t_*)`$ to the symmetric subspace. At $`2t_*`$ all amplitude reaches position $n$.

Work before conjugation and remove the common baseline. Compare with an auxiliary calculation in which the left projection is replaced by the scalar $`\mathbf1_{s<t_*}`$. The clock then follows $c_s$ independently, and after the midpoint the pointer in branch $j$ has evolved for exactly $\tau_j$. The probability of the ideal clock being on the wrong half obeys

```math
 p_{\rm wrong}(s)\le(2\sqrt{p_s(1-p_s)})^n
 \le\exp\!\left(-\frac{n\pi^2(s-t_*)^2}{8t_*^2}\right),\qquad 0\le s\le2t_* .
```

For the first inequality bound each wrong-side binomial term by its binomial coefficient times $(p_s(1-p_s))^{n/2}$. For the second use $\cos z\le e^{-z^2/2}$ on $|z|\le\pi/2$.

On this ideal state the difference of the generators has norm at most $`\sqrt{p_{\rm wrong}(s)}\,l(\sum w_j\tau_j^2)^{1/2}/(2t_*)`$. This uses the conserved norm of $B_d$ **applied to the launched state**. The operator norm of $B_d$ can be arbitrarily large. By integrating the Schrödinger equation for the difference, with the actual evolution unitary, the state error is bounded by the integral of that norm. The Gaussian integral of $\sqrt{p_{\rm wrong}}$ is at most $`4t_*/\sqrt{\pi n}`$. Thus the first term of $e_n$ suffices through the start of the reading window.

**Keeping the sign.** At the start of the window return to the laboratory frame and drop the ideal left component. This costs at most $e^{-n\pi^2/64}$ in vector norm. From now on compare with the generally unnormalized vector $P_R c_s$ tensored with the ideal written state. At each inspection append the same ideal coherent label-copy operation to both evolutions. This preserves their distance. The reference vector still factors across the clock and the written state including all copies.

Between inspections the reference fails the Schrödinger equation only at the cut. Its residual norm is the central link strength times the square root of the total ideal probability at the two bordering sites. Indeed differentiating $P_Rc_s$ retains the incoming contribution and drops the outgoing one, in orthogonal positions. The outgoing link applies a unitary, preserving its norm. For $n=2m+1$ the two probabilities sum to
$$
 \binom nm [p_s(1-p_s)]^m\le
 2(2\sqrt{p_s(1-p_s)})^{n-1}.
$$
Over the window their square root is at most $\sqrt2 e^{-(n-1)\pi^2/64}$. Integrating over at most $`t_*/2`$ adds exactly the last allowance in $e_n$, regardless of the number of inspections. This comparison never applies a large detuning to a projected pointer on the left.

At $`2t_*`$ the reference is normalized. Its copied labels all agree and follow the finite selector law. Measuring those labels costs at most the vector distance in total variation, and the probability of an event absent in the reference is at most its square. The earlier rounding bound completes the comparison. Copying a classical label coherently into isolated receivers gives the same record probabilities as projectively reading it without feedback. The calculation asserts storage and distinguishability of records under that rule. Unitary evolution alone does not select a unique experienced outcome.

## 5. Cost and checks

For $l=1/2$, $r=1$, $`t_*=1`$ the following are conservative bounds on record-list error.

| $n$ | $M$ | Auxiliary dimension | Total variation bound, rounded up |
|---:|---:|---:|---:|
| 127 | 16 | 12,288 | 0.10206 |
| 4,095 | 64 | 1,572,864 | 0.02029 |
| 65,535 | 256 | 100,663,296 | 0.00507 |

The larger rows are cost calculations. The [simulation](record.py) uses the first row for two label inspections at 1.5 and 2. Across the three axes and detunings $0,-1,3,1000$ its largest total variation error against the exponential target is below 0.01652. Blank or disagreeing readings together have probability below $2.6\times10^{-6}$ on these fixtures. Nine smaller cases compare direct full matrix exponentiation with the calculation in the conjugated frame. [Output](record.txt).

The physical window lasts $`t_*/2`$. Increasing $`t_*`$ while rescaling the specified couplings stretches both the preparation and reading intervals. This apparatus emulates the averaged pointer statistic at a supplied rate and can store a sign for a specified time. It does not generate an exact exponential event, supply an unlimited stock of launches or explain why nature realizes the required clock.
