# Recovering a separation when the rays are mixed

**R270 · Inverse problem for repeated sources**

[Guide](README.md) · [Walk and exposures](Delays.md) · [Two-setting bounds](Estimates.md) · [Calculation](rays.py) · [Log](rays.txt)

The [four-reading test](Rays.md) requires repeatable individual ray labels. Here the labels may be hidden. We pay for that freedom by assuming the interval and contact laws of the walk.

## 1 · The scalar inversion

Let $P$ be the unnormalized measure of hits on duration pairs $(a,b)$ with $a,b>0$, from a mixture of ordered incoming rays at one source displacement. The acquisition window excludes contacts exactly at a limiting cutoff. Independent exposures determine this measure on a known compact duration range by the cosine-product argument of [Survey §1](Survey.md), including its total mass. This is a population statement. Assume stable calibration, parity and selection.

For a trial squared interval $S$ define

```math
C_S(a,b)=\frac{a^2+b^2-S}{2ab},\qquad
W_S(a,b)=\frac12\left(1+\frac{C_S}{\sqrt{C_S^2-1}}\right),\qquad
I(S)=\int W_S\,dP .
```

Use only trials with $S<(a-b)^2$ almost everywhere, so $C_S>1$. The [walk law](Delays.md) gives $W_S=1/K$ at the true interval. Thus $I(S)$ is the fraction of launches exposed to genuine contact before multiplying by the probability of recording one. If there is additional independent thinning, count it in the exposure.

For nonzero $P$, $I(S)$ is strictly increasing wherever finite, since pointwise

$$
\partial_S W_S=\frac{1}{4ab(C_S^2-1)^{3/2}}>0 .
$$

Thus a **known exposure** $e$ identifies at most one interval by $I(S)=e$. Full exposure means $e=1$. Existence follows for data actually produced under these conditions. For a finite positive atomic table and $`\int dP<e`$, the left endpoint limit at minus infinity is $\int dP$ and the right endpoint diverges at the smallest $(a-b)^2$. Bisection suffices. For general data also check feasibility of the placements, velocity range and deadline. In particular timelike future separation requires $a>b$ throughout and timelike past separation requires the opposite. Normalization alone need not realize arbitrary data in a prescribed apparatus.

At zero the weight simplifies to

$$
W_0=\frac{\max(a,b)^2}{|a^2-b^2|}.
$$

Count a diagonal atom as infinite. Then $I(0)>e$ implies a spacelike interval, $`I(0)<e`$ timelike, and equality null for a feasible known-exposure model. With only $e\le1$, $I(0)>1$ still certifies spacelike separation. The inferred full-exposure root is an **upper bound** on the true interval for compatible data, when that root exists.

## 2 · Exactly the same records for opposite signs

Suppose the sole recorded duration pair is $(2,1)$ with mass $0.3$. For $S=-1$ use $C=1.5$, and for $S=1/2$ use $C=1.125$. In each case take the second ray at rest, the first with velocity $\sqrt{C^2-1}/C$ and source separation $(2C-1,2\sqrt{C^2-1})$ in time and space. Both meet one unit of time after the second launch. Expose only fraction $0.3 W_S$, approximately 0.35125 and 0.47742 respectively. The rest can be missed by deliberate independent gating. These choices give identical counts at **every** exposure setting after parity calibration, including the same miss probability. Extra repetitions cannot distinguish them. [Estimates](Estimates.md) gives finite-sample bounds with explicit design information.

## 3 · What a paired trial adds

A different measurement can avoid needing an exposure fraction. Suppose a source can repeat each hidden choice twice, with an identical eligibility decision for the pair. Conditional on that choice, run independent copies with detection probabilities $K$ and no further losses. This is a classical repetition of a setting, with freshly prepared states. It requires no copying of an unknown quantum state.

Let $P_1$ be the first copy's usual duration measure, and $P_2$ the same measure requiring the second copy to hit too. Use the first arm's gap scan in both cases, the second copy at zero control. The second decision weights each hit by another $K$. The common interval makes $K$ single-valued at $(a,b)$. Therefore

```math
dP_2=K\,dP_1,\qquad
\int W_S\,dP_2=\int dP_1 .
```

The latter gives the same strictly monotone inversion **without knowing the shared loss**. Even the full first-copy scan is unnecessary for that equation, since its right side is just a hit frequency. If both measures are available, their ratio supplies a check of the complete predicted kernel. In the two examples above the probabilities of two hits are $0.3 K$, which differ. This repair fails for new independent hidden choices, unknown losses on each copy or correlations of the detection events after conditioning. Independent additional retention $\ell$ on each copy makes the measured ratio $\ell K$. Either calibrate that loss or explicitly keep the ambiguity.
