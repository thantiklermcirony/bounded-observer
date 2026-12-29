# How many times does it take to reveal quantum memory?

**Daniel John Murray · Bounded Observer R407 · 30 December 2026 · Research draft for review**

[Calculation](hierarchy.py) · [Output](hierarchy.txt) · [Constant Hamiltonian and recurrence](Clock.md) · [Sharp inequality](Contrast.md) · [Context](Context.md)

## 1. The question and the answer

The reader can reconstruct the channel on one qubit from launch to a selected time. Each measurement uses a new launch. There is no intermediate intervention. A candidate explanation is allowed to pass the qubit itself along and to save an arbitrarily large **classical** history. It may choose a different explanation for a different set of times. Does there exist a qubit motion whose memory looks classical in every set of at most $k-1$ times, yet requires quantum memory for some $k$ times?

**Yes for every finite $k\ge3$**, in the sense of [Beyer et al., equations (1), (2) and Supplement IV](https://arxiv.org/pdf/2611.17268#page=2). We give an explicit family. The quantifiers over shorter sets cover a continuum of times. The family has the following realizations and limitation.

* On a finite observation interval, one finite-dimensional time-independent Hamiltonian suffices for each $k$. The initial environment is pure, fixed and independent of the qubit.
* On the whole half-line, a time-independent Hamiltonian with bounded continuous spectrum suffices. A separate finite dissipative realization uses a Markovian clock switch.
* An autonomous **finite-dimensional closed** system cannot do this on the whole half-line. Recurrence forces any nonunital qubit example to reveal itself already at a pair of times, eventually.

The last two statements remove a possible ambiguity in what it means to extend an observation window. Their proofs and resource requirements are in [Clock](Clock.md). A different device is constructed for each $k$. No assertion is made that every device has this property or that a physical experiment has reached arbitrary order.

## 2. Classical explanations in the experiment

An ordered tuple of qubit channels $(\mathcal E_{t_i})$ admits a classical explanation if a branching tree of quantum instruments on the **same visible qubit** reproduces them as its unconditional states at the requested times, for every initial density operator. Each node carries a classical label. At the next node the instrument may depend on the whole previous label history. One can refine every instrument to individual Kraus operators and remember all refinements. No extra quantum register is passed between times. Inputs determined by the experimenter are unknown to the simulator.

In particular if $K_\alpha$ are the first Kraus operators, every later channel has the form
$$
 \mathcal E_{t_j}(\rho)=\sum_\alpha \Lambda_{j,\alpha}(K_\alpha\rho K_\alpha^\dagger)
$$
with trace-preserving conditional channels $\Lambda_{j,\alpha}$. This necessary condition alone is enough to exclude the full tuple. The positive construction below supplies an actual ordered tree, which is stronger than checking this condition one future time at a time.

## 3. A planar set of later questions

Put $n=k-1\ge2$ and $\theta=\pi/(2n)$. Use coplanar axes $u_j=(\cos(j\pi/n),\sin(j\pi/n),0)$ for $`0\le j<n`$. The paired effects of a measurement are

```math
 M_{j,\pm}=(I\pm\eta\, u_j\cdot\sigma)/2 .
```

Measuring these effects and preparing $|0\rangle$ for plus and $|1\rangle$ for minus defines the channel $E_j$. It is unital and a mixture of unitary channels. For an explicit implementation rotate the axis to $Z$, randomize by $I,Z$ with equal chances and flip by $X$ with probability $(1-\eta)/2$. Remembering the sampled unitary allows exact reversal in each branch.

We use the planar compatibility construction of [Andrejic and Kunjwal, Corollary 8](https://arxiv.org/pdf/2003.00785#page=20), including the elementary two-axis case. Here are full arguments for the bounds needed here. Define
$$
 c_n=\frac{1}{n\sin\theta},\qquad
 d_n=\frac{1}{(n-2)\sin\theta+\sin(2\theta)},\qquad
 \eta=\frac{c_n+d_n}{2}.
$$
The denominator of $d_n$ is at least one since it is the half-length of a polygonal path between opposite unit vectors with gaps $\pi/n$ except for one double gap. And $`c_n<d_n`$ because $\sin(2\theta)<2\sin\theta$.

### One common measurement for every proper subset

We use the perimeter criterion of [Yoshino, Tojo, Hagihara, Tanaka and Tomita, Theorem 1.3](https://arxiv.org/pdf/2609.38836#page=2). Here is a derivation for completeness. For planar vectors $w_j$ of length at most one, consider the unbiased binary measurements with effect differences $w_j\cdot\sigma$. They have a single parent measurement with classical postprocessing iff the convex hull of $`\{\pm w_j\}`$ has perimeter at most four. Count a segment's perimeter as twice its length.

To see necessity write the parent effects as $p_i(I+v_i\cdot\sigma)$ with $\sum p_i=1$ and $|v_i|\le1$. The desired vectors lie in the sum of the centered segments with half-vectors $p_i v_i$ projected onto the plane. This follows by taking the signed conditional means in $[-1,1]$ for each output. The sum of segments has perimeter at most $4\sum p_i|v_i|\le4$. Indeed for convex polygons, perimeter equals the integral of the projection width over angles from zero to $\pi$. For each angle the width is half the total absolute projected edge length around the boundary. Integrate the absolute cosine to get the formula. Widths add under set addition and are monotone under inclusion.

Conversely every centrally symmetric polygon about zero is the sum of the centered segments whose half-vectors $g_i$ are half the edge vectors on one half of the boundary. For a generic outward normal, the maximizing point of this sum picks the endpoint of every segment facing that normal. As the normal turns it changes by precisely the corresponding edge vector, giving the same boundary up to translation, fixed by centering. The segment case is immediate. Thus $\sum_i|g_i|\le1$. Use paired effects
$$
 |g_i|(I\pm \hat g_i\cdot\sigma)/2
$$
for each nonzero generator and a leftover effect $(1-\sum_i |g_i|)I$. For $w_j=\sum_i b_{ji}g_i$ with $|b_{ji}|\le1$, output a random sign with means $\pm b_{ji}$ on the two corresponding results and zero on the leftover. This implements the effects jointly. For a pure reset first, this parent condition is also necessary and sufficient for classical reproduction of later channels of this binary type. A pure reset forces the first branch outputs onto its single output line. Only their probabilities retain input dependence.

The full set with $w_j=\eta u_j$ has perimeter $4n\eta\sin\theta>4$. Deleting any one axis leaves perimeter $4\eta[(n-2)\sin\theta+\sin(2\theta)]<4$. Smaller subsets are compatible by omission. Repeated axes cause no difficulty.

## 4. Shorter tuples at arbitrary times

Let $`R(\rho)=|0\rangle\langle0|\mathrm{tr}\,\rho`$. Consider any family

```math
 \mathcal E_t=a(t)\mathrm{id}+(1-a(t))F_t,\qquad
 0\le a(t)\le1,\qquad F_t\in\mathrm{conv}\{R,E_0,\ldots,E_{n-1}\},
 \tag{1}
```

where $a$ is nonincreasing on the interval. We claim **every selection of at most $n$ times has a classical history**.

Pre-sample the first active time by a common uniform threshold. Stay on the identity branch while the threshold is below $a(t)$, then stay active. On a finite tuple only the activation index is needed, with weights given by successive differences. Also pre-sample a component of $F_t$ at each active time using its specified probabilities. These choices are independent of the unknown qubit.

At most $n-1$ times remain after activation. Their requested binary channels use a jointly measurable set of axes. Take its parent $G_\lambda$ and sample all response signs given the parent outcome, retaining the answers classically. There are two cases at the first active time.

* **Reset.** Perform the parent immediately, store its result and prepare $|0\rangle$. For example use Kraus operators $|0\rangle\langle b|\sqrt{G_\lambda}$ with $b$ ranging over a qubit basis. Later outputs are prepared from the stored signs or set to zero for a reset.
* **Binary channel.** Use the random-unitary realization of this first channel, saving the unitary label. At the next requested time undo that unitary, then apply the parent to the recovered input. Output the requested first sign of the remaining schedule or zero for a reset. Keep the remaining signs for later use. If there is no next time no undoing is required.

All operations after the parent can discard the visible state and prepare the selected output. Outcome refinements and initial randomness can be absorbed in the allowed classical history. Each branch has the right unconditional output at every requested time. The parent and tree are allowed to depend on the chosen tuple. Requiring one tree for all tuples would be exactly what the counterexample forbids.

## 5. Excluding the full tuple with a direct inequality

At the earliest selected time $t_0$ let $\epsilon$ be the probability of outcome one on the maximally mixed input. At each $t_{j+1}$, $`0\le j<n`$, compare inputs on opposite ends of axis $u_j$ by their final $Z$ means. Define

```math
 W=\frac{1}{2n}\sum_{j=0}^{n-1}
       \mathrm{tr}\left[Z\,\mathcal E_{t_{j+1}}(u_j\cdot\sigma)\right].
```

This is the average signed output for equally likely input signs. Any classical explanation must obey
$$
 W\le c_n+2\sqrt\epsilon . \tag{2}
$$
For each first Kraus branch replace its output by $|0\rangle$ with the same probability. For an input state the sum of trace norms of the changes is at most twice the square root of the total probability of outcome one. For a normalized qubit state with population $z$ on one, the trace norm of its difference from the reset is at most $2\sqrt z$ by its two-by-two determinant. Weight by branch probabilities and use concavity. This estimate survives each conditional channel and the final signed reading. Average the two input signs and use concavity again. Their mean input is $I/2$ for every axis, giving the term in (2).

After replacement all later responses come from one parent measurement. The mean contrast is at most $\max_{|v|=1}\sum_j|v\cdot u_j|/n$. This follows by bounding each conditional sign mean by one in magnitude. The maximum is planar. Choosing signs toward a fixed direction selects $n$ consecutive vertices of the regular $2n$-gon, with either tie allowed. Their vector sum has length $1/\sin\theta$ by the geometric series formula. This proves (2). [Contrast](Contrast.md) gives a sharper displacement-dependent ceiling and an attaining classical model.

Take $n+1$ increasing times with $F_{t_0}=R$ and $F_{t_{j+1}}=E_j$. Set $a_0=a(t_0)$. Then $\epsilon=a_0/2$ and $W=\eta\sum_j(1-a(t_{j+1}))/n\ge\eta(1-a_0)$ because $Z$ is orthogonal to every input axis. It suffices that
$$
 \eta(1-a_0)>c_n+\sqrt{2a_0}.
 \tag{3}
$$
Since $\eta>c_n$ this is possible at strictly positive survival. For instance $d=(\eta-c_n)/2$ and $a_0\le d^2/4$ suffice, as $\eta a_0+\sqrt{2a_0}\le d^2/4+d/\sqrt2<2d$. The [clock constructions](Clock.md) supply the advertised dynamics meeting these requirements.

The inequalities and classical simulators together establish the strict order. Looking for a violation in a few lower tuples would not establish the positive half. A violation of (2) is an experimental test for the full tuple under fixed channels and trusted preparations. The theorem about every proper subtuple refers to a specified family, and is not certified by finitely many noisy snapshots of an arbitrary device.

## 6. Observable margin

For each launch at the earliest time estimate $\epsilon$ by the observed binary frequency. For the later statistic sample the axis index and sign uniformly, use the selected later time and multiply the measured $Z$ sign by the initial sign. Its expectation is $W$. A lower confidence endpoint for $W$ above $c_n+2\sqrt{\epsilon_{\rm upper}}$ suffices. Cover calibration uncertainty and any search over windows or axes. The gap between the two planar thresholds shrinks with order. With $\theta=\pi/(2n)$,

```math
 d_n-c_n=\frac{2\sin\theta\,(1-\cos\theta)}
 {n\sin\theta\,[(n-2)\sin\theta+\sin(2\theta)]}
 \sim\frac{\pi}{2n^3}.
```

This scaling is for this construction only. Nothing here says that higher order is easy to observe or that the number of selected times measures the size of the environment.
