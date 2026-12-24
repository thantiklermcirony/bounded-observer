[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R124/Shape/Examples.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Two apparatuses that agree on every marked pair

[The phase test](../Move/README.md) · [Four-label theorem](README.md) · [Reproduction](../../../../papers/records-2026-12-25/Inside-R124/Shape/check.py) · [Output](../../../../papers/records-2026-12-25/Inside-R124/Shape/check.txt)

Three paths are tagged with labels $A,B,C$. A calibration run sends just one path. A phase run sends a uniform superposition with one of the three Fourier phase patterns. Use the same reader on both kinds of run. The price is the mean squared displacement of the final record in calibration runs. Only the reader sees the phase input. The final record and the phase answer must be jointly readable.

## 1. A three-path difference invisible to pairs

Consider two alternative designs. Each edge takes one tick to traverse. For this experiment cost is squared shortest tick distance. The branch label can be changed coherently with no control restriction. The graph specifies the price of the final displacement, and by itself does not supply a Hamiltonian.

* **Hub.** $A,B,C$ are three outer vertices, each joined to the same center.
* **Ring.** $A,B,C$ occupy alternating vertices of a six-cycle. Each marked pair has a different midpoint.

From any two marked inputs the nondominated columns of the cost table are exactly $(0,4),(1,1),(4,0)$ in either device. Every extra column costs at least as much on both inputs as one of these three. Replacing an extra output by its cheaper counterpart cannot harm phase recovery because merging outputs only increases the sum of the square-root overlaps. This also holds with repetitions of either label. Thus every two-label experiment of the stated kind has the same optimal tradeoff, including all the biased calibration mixtures obtained by repetitions.

For three distinct labels at equal weights the perfect-read price is the smallest column mean.

| Device | Available column types up to permutation | Minimum at 100% | Minimum at 99% |
|---|---|---:|---:|
| Hub | $(0,4,4)$ and $(1,1,1)$ | 1 | 0.982 |
| Ring | $(0,4,4)$ and $(1,1,9)$ | $8/3$ | $2.27810007\ldots$ |
| Pair prediction | $D(A,B)=D(A,C)=D(B,C)=4$ | $4/3$ | not asserted |

The perfect-read residuals relative to $F$ are $-1/3$ and $+4/3$. Both networks can be drawn in a flat plane. This sign alone does not diagnose spatial curvature.

## 2. Why no other quantum reader can beat the 99% figures

Use (1) and (2) of the [recovery proof](../Move/README.md). A calibration amplitude column proportional to $(a,b,b)$ at each marked vertex, cyclically permuted across the three vertices, has $a^2+2b^2=1$. It gives success $(a+2b)^2/3$ with the Fourier reader and costs $8b^2$.

For the hub, $\lambda=9/5$, $\beta=4/5$ give equality in both column tests of (2). The proportional choice $(6,1,1)$ has success $32/57$ and lies on this line. Mix its probabilities with the all-center solution of success one, using distinct output labels. Both success and cost interpolate exactly on that line. At success 0.99 the cost is 0.982.

For the ring, with $s=99/100$ take
$$
 a=\frac{\sqrt s+\sqrt{2(1-s)}}{\sqrt3},\qquad
 b=\frac{\sqrt s-\sqrt{(1-s)/2}}{\sqrt3}.
$$
This achieves $s$ at cost $8b^2$. Choose $\beta=4b/(a-b)$ and $\lambda=3\beta a/(a+2b)$. The marked-vertex constraint in (2) is then equality because $\beta a=(4+\beta)b$. For the intervening vertices the left hand side is $\lambda[2/(1+\beta)+1/(9+\beta)]/3<0.972$. The exact inequality is [checked symbolically](../../../../papers/records-2026-12-25/Inside-R124/Shape/check.py). The lower bound $\lambda s-\beta$ equals $8b^2$. This proves the claimed minimum. The optimal reader uses only marked vertices on the ring and uses the center on most hub runs.

## 3. How to test the distinction

Each apparatus needs a three-state path, a label register large enough for the chosen graph and a calibrated conditional unitary. Pad the smaller label register with unused states if needed and score every leakage event. Draw a hidden preparation type on each trial. Require output of both the phase answer and the final label before disclosing the type.

1. On calibration trials randomly pick one path and prepare the basis state. Estimate the whole conditional label table. Its mean cost is independently observed.
2. On signal trials choose one of the three Fourier symbols uniformly and record whether its answer is right, with no postselection.
3. Test the two-label controls first. For the three-label experiment compare a simultaneous lower confidence limit on success and upper limit on mean cost with each straight-line bound $R\ge\lambda s-\beta$. A sector label revealing the trial type to the reader could invalidate the inference.

For example, with independent representative trials and bounded costs $[0,9]$, estimate success on $n_s$ phase trials and cost on $n_c$ calibration trials. For one prespecified inequality at one apparatus setting, subtract $\sqrt{\log(2/\alpha)/(2n_s)}$ from measured success and add $9\sqrt{\log(2/\alpha)/(2n_c)}$ to measured cost. Hoeffding's one-sided inequalities and a union bound give simultaneous coverage at least $1-\alpha$. With 100,000 of each, $\alpha=0.01$, a ring certificate at the tangent in section 2 has a combined allowance below 0.15 in cost, well below the modeled gap. This covers sampling error under the assumptions, not systematic mispreparation. A violation would first challenge the calibration, joint readout, leakage model or assumed quantum instrument. This experiment has not been run.

## 4. A curvature test under extra hypotheses

Suppose instead that all points of a smooth two-dimensional space of constant Gaussian curvature $K$ are available and the cost really is squared geodesic length. Use three points at geodesic radius $r$ about a center, with initial directions 120 degrees apart. For sufficiently small $r$ the unique mean is the center, so $V=r^2$. Indeed a minimizer must be within $2r$ by the triangle inequality. In that ball the mean squared distance is strictly convex for small $r$, since the Hessian of squared distance at coincidence is twice the metric and varies continuously nearby. The three gradients at the center sum to zero. Compare the analysis of [Riemannian centers of mass](https://arxiv.org/abs/1201.0925).

The pair price recovers the squared side $d^2$ by the geodesic midpoint. Thus $F=d^2/3$. With $R=1/\sqrt{|K|}$ the spherical and hyperbolic cosine laws give

```math
 d=\begin{cases}
 2R\arcsin((\sqrt3/2)\sin(r/R)),&K>0,\\
 \sqrt3 r,& K=0,\\
 2R\mathrm{arsinh}((\sqrt3/2)\sinh(r/R)),&K<0.
 \end{cases}
```

Expanding at zero gives $V-F=Kr^4/12+O(K^2r^6)$. Hence the simple pair rule can be extremely accurate over short distances in a curved model. The leading correction has opposite signs on the sphere and the hyperbolic plane. The graph examples above show why the same numerical discrepancy cannot be interpreted as curvature until the cost law and availability of intermediate points are known. Resolving this term requires absolute errors smaller than the fourth-power scale.

## 5. The exact five-label counterexample

Here the output specification is part of the apparatus. Take labels $(u,S)$ where $u\in[0,1]$ and $S$ is a subset of $[0,1]$ of size at most four. Set

```math
 c((u,S),(v,T))=(u-v)^2+
 \mathbf 1\{(u,S)\ne(v,T)\ \text{and}\ u\notin T\}.
```

For any four input labels, choose the weighted mean of the coordinates as output coordinate and put their coordinates in its tag. This attains the ordinary variance. No smaller value is possible since the added term is nonnegative. Every four-label weighting passes and $D((u,S),(v,T))=(u-v)^2$ throughout the space.

Now take five equally weighted distinct coordinates with empty tags. Every output incurs a penalty on at least one input. If it equals an input its empty tag is even less helpful. The mean coordinate tagged by four of the five gives exactly one penalty. Thus $V=F+1/5$. This construction has no conflict with the [embedding result](README.md). Its quotient geometry is exactly an interval. What fails is extending the convenient control to a larger group.
