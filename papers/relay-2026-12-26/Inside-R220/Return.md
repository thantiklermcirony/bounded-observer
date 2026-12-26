# How much quantum evidence reaches a single recorder?

**Daniel John Murray · The Bounded Observer · R220 · Analytical draft for review**

[Guide](README.md) · [Counting the reference](Reference.md) · [Finite precision of the reference](Gap.md) · [Bandwidth](Bandwidth.md)

A reader has a fixed time to learn whether the far end of a chain is connected. The only accessible record is what has already left the near end. In this model we can count the excitations needed for a decision, including those kept nearby to help make the comparison.

## 1 · A passive quantum model

Use sites $0,\ldots,n$, $n\ge1$. At equally likely settings $b=0,1$ the one-excitation matrix $H_b$ has zero diagonal in the carrier frame. It is real symmetric with nearest-neighbour hopping amplitudes $g_1,\ldots,g_{n-1}, b g_n$, all $g_j\ne0$. We drive no site during the trial. Only site zero is initially populated and it emits into a memory at rate $\kappa>0$. Every other network and incoming mode starts in vacuum. A retained reference can be prepared jointly with site zero. It does not interact with the chain.

For one excitation put

```math
 A_b=-iH_b-\frac{\kappa}{2}ee^\dagger,\qquad
 v_b(t)=\exp(A_b t)e,\qquad f_b(t)=\sqrt\kappa\,e^\dagger v_b(t),\quad 0\le t\le T,
```

where $e$ denotes site zero. The two parts of its state at the deadline are a memory waveform $f_b\in L^2[0,T]$ and an inaccessible residual $v_b(T)$. Indeed

```math
 \frac{d}{dt}\|v_b(t)\|^2=-|f_b(t)|^2,\qquad
 \|v_b(T)\|^2+\int_0^T |f_b(t)|^2dt=1.
```

The same identity holds for arbitrary initial network vectors. Polarization gives a one-particle isometry. On $m$ identical bosons use its symmetric tensor power and take the direct sum over $m$. This is the assumed passive, noninteracting number-conserving evolution. The common carrier phase can be removed from each time mode. The $f_b$ are real since every path from site zero to itself uses an even number of off-diagonal steps.

At the deadline only the memory and retained reference are available. We count total prepared excitations $N$, including the reference, in one preparation. Equal carrier quanta give incident energy $\hbar\omega N$ in that convention. The network can have a positive free one-particle matrix by restoring a common carrier greater than either hopping norm. No energy bound on fabricating the network, supplying timing, resolving temporal modes, preparing a general entangled state or resetting the apparatus follows from the excitation count. This ideal output model assumes a frequency-independent escape rate. [Bandwidth](Bandwidth.md) tests that assumption.

The dynamics here are first order in the excitation amplitudes. The mechanical displacement equations of R219 are second order. [Springs](Springs.md) examines a canonical oscillator version separately.

## 2 · The first returning path

Write $K=\prod_{j=1}^n g_j^2$, $`p_b=\|f_b\|^2`$, $p=(p_0+p_1)/2$, $r=\langle f_0,f_1\rangle$, and $`d=\|f_1-f_0\|`$. For fixed chain as $T\downarrow0$,

$$
 f_1(t)-f_0(t)=\frac{(-1)^n\sqrt\kappa K}{(2n)!}t^{2n}+O(t^{2n+1}).
$$

Every term in the exponential depends only on paths of its length. To notice the final link and get back requires at least $2n$ hops. There is exactly one path of that length using the link. Diagonal damping makes no contribution to this leading term.

The remainder can be controlled by a global upper bound. Take the Laplace transform of the diagonal response at the first site of each subchain, including damping where present. For each setting call these scalar responses $S_j,\widetilde S_j$, using tildes for the cut chain. Use $\widetilde S_n=0$ at the missing site. Elimination at each step gives

$$
 S_j^{-1}=z+\tfrac{\kappa}{2}\mathbf1_{j=0}+g_{j+1}^2 S_{j+1},\qquad
 S_j-\widetilde S_j=-g_{j+1}^2 S_j\widetilde S_j(S_{j+1}-\widetilde S_{j+1}).
$$

Each individual time response has absolute value at most one by contraction. The resulting $2n+1$ causal convolution factors occupy a simplex of volume $t^{2n}/(2n)!$. Consequently

$$
 d^2\le C T^{4n+1},\qquad
 C=\frac{\kappa K^2}{((2n)!)^2(4n+1)},\qquad
 \frac{d^2}{C T^{4n+1}}\longrightarrow1. \tag{1}
$$

Two other consequences, with $\delta=|p_1-p_0|/2$, are

$$
 p\sim\kappa T,\qquad
 \frac{\delta^2}{p d^2}\longrightarrow
 \eta_n=\frac{4n+1}{(2n+1)^2}.
$$

Indeed $f_0(t)+f_1(t)=2\sqrt{\kappa}+O(t)$ and one integrates the leading difference. The number $\eta_n$ lies strictly between zero and one. It is the fraction of the leading squared change parallel to the common short waveform.

## 3 · A limit even with a free reference

Let $D$ be half the trace norm of the difference of the two accessible density matrices. The best equal-prior success probability is $(1+D)/2$ since projecting onto the positive part maximizes the gain over guessing. For unit vectors $x,y$ the two nonzero candidate eigenvalues of $xx^\dagger-yy^\dagger$ are $\pm\sqrt{1-|\langle x,y\rangle|^2}$ by trace and determinant in their span. Discarding subsystems cannot improve the optimum since a measurement on the remainder could already be made on the whole.

At sufficiently short times $r=p-d^2/2>0$. Replace each inaccessible residual by its norm times a single common unit environment vector. This preserves the reduced state under either hypothesis, including all coherences, because the residual direction under that hypothesis is the same for each copy of the one input mode. Define

$$
 s=r+\sqrt{(1-p_0)(1-p_1)},\qquad
 D_{\rm cap}=\sqrt{1-s^{2N}} .
$$

The new one-particle overlap is $s$. On $l$ input quanta it is $s^l$. Purify any preparation into a larger reference if needed. Sectors with different launched particle numbers are orthogonal in memory plus environment. For signal number probabilities $w_l$ and mean at most $N$, the joint overlap is $\sum_l w_l s^l\ge s^N$ by convexity. Hence $D\le D_{\rm cap}$ even with arbitrary free reference systems. For a purely numerical bound observe that

$$
 1-s=\frac{d^2}{2}+
 \frac{\delta^2}{1-p+\sqrt{(1-p)^2-\delta^2}} .
$$

Thus $-2\log s\sim d^2$ by section 2. As a benchmark a coherent input of mean $N$ yields a product of coherent states on memory and environment. Expanding the memory coherent states in particle number gives squared overlap $\exp(-Nd^2)$. Taking advantage of coherences between different measured particle numbers can require an external phase standard.

## 4 · The cost of one decision

Take any sequence $Nd^2\to\lambda\in(0,\infty)$ as $T\downarrow0$. The optimum $D$ tends to $\sqrt{1-e^{-\lambda}}$ even under an **exact total** of $N$ prepared quanta and a number-conserving readout. The upper bound just proved and the passive preparation in [Reference](Reference.md) give both directions. The same limit holds for a budget on mean total number. For prescribed $`1/2<P_*<1`$ let $N_{\min}$ be the infimum of the budgets for success at least $`P_*`$. Bracket the target by taking $\lambda$ just above and below its inverse value. The cap is monotone, so all smaller budgets than the lower bracket fail too. Equation (1) gives

```math
 N_{\min}(T)\sim\frac{-\log[1-(2P_*-1)^2]}{C T^{4n+1}}. \tag{2}
```

For three links, halving a sufficiently short deadline costs a factor approaching $2^{13}=8192$. This is a ratio at fixed confidence. It says nothing about the absolute number of quanta being practical. It assumes one initial preparation, known settings apart from the binary alternative, ideal memory access and no control during the trial.

### What if we just count?

Launch $N$ particles without a reference and keep only the number arriving. The observations are binomial with probabilities $p_b$. In units $\sigma=\sqrt{Np}$ the two means are separated by $2N\delta/\sigma\to2\sqrt{\eta_n\lambda}$. The variances divided by $\sigma^2$ tend to one. The likelihood ratio is monotone in the count. The central limit theorem gives uniform convergence of the standardized distribution functions to the continuous Gaussian limits, so maximizing the difference over thresholds gives

$$
 D_{\rm count}\to 2\Phi(\sqrt{\eta_n\lambda})-1 ,
$$

with $\Phi$ the standard normal distribution function. [Curve](Curve.md) computes how much is recovered by retaining the waveform even with zero reference.

## 5 · Context and scope

The underlying discrimination techniques have precedents. Purification and photon-number blocks are related to number-diagonal-signal probes in optical channel discrimination. [Nair, 2011](https://arxiv.org/abs/1105.4063) Loss sensing under a signal budget and fidelity bounds have been developed for loss channels. [Nair, 2018](https://arxiv.org/abs/1804.02211) Available phase standards matter to optical mode discrimination and resource accounting. [Primaatmaja, Ho and Scarani](https://arxiv.org/abs/2012.11104), [Gour and Spekkens](https://arxiv.org/abs/0711.0043) The impulse-response setting connects with linear quantum systems. [Zhang and James](https://arxiv.org/abs/1212.1862)

Here the target is the combined dependence on hidden path length, deadline, receiver access and a reference charged against the same total. We give the derivations for this model and make no priority claim. A successful test of (2) could support this dynamical description of an apparatus. It would leave open why nature supplies these amplitudes, how physical clocks and detectors are built and whether the programme's initial assumptions select a unique dynamics.
