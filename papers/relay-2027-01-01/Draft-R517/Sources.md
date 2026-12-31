# Three preparations, two readings and one real cycle

**R517 · Prior results and an independent calculation.** A negative mean sign product is compatible with three independent quantum preparations. The ideal minimum of $-1/8$ is established mathematics. A useful experimental question concerns the *whole* two-sign distribution, including what the first measurement leaves for the second. I found public data for related cycle measurements. I did not find public joint sign counts for the specified two-stage trine experiment.

## What the instrument measures

Write $S_{ij}$ for the exchange of two equal-dimensional registers. Measure $S_{12}$ with the Lüders projectors $(I+s S_{12})/2$, keep register 1, discard 2 and measure $S_{13}$ with outcome $t$. Use both branches. These are exchange projections. A unitary partial swap or a destructive overlap estimate alone does not specify this update.

On **any** joint input $\omega$, denote the two means by $x,y$ and their product mean by $z$. Expanding the first projector on both sides gives

$$
x=\langle S_{12}\rangle,\qquad
y=\tfrac12\langle S_{13}+S_{23}\rangle,\qquad
z=\tfrac12\langle S_{12}S_{13}+S_{13}S_{12}\rangle .
$$

Thus $p(s,t)=(1+sx+ty+stz)/4$. For $\omega=A\otimes B\otimes C$ these are $\mathrm{tr}(AB)$, $\mathrm{tr}((A+B)C)/2$ and $`\mathrm{Re}\,\mathrm{tr}(ABC)`$. The last quantity is the real third-order Bargmann invariant. A coherent cycle circuit can access it without returning the two signs. A general correlated input need not give the product of its marginals in this formula.

### Sources and project overlap

- [Kada, Nishimura and Yamakami, Protocol SRS](https://arxiv.org/pdf/0809.2037#page=6) already compare one output of a SWAP test with the third input. Their identity test stops on rejection. [Childs et al., equations 4–6](https://arxiv.org/pdf/2309.16387#page=5) give both reduced output branches. Their purification routine selects the symmetric outcome.
- [Holmes et al., Fig. 6 and the anticommutator example](https://arxiv.org/pdf/2112.12307#page=6) implement the product sum as a weighted quantum state. [Oszmaniec, Brod and Galvão](https://doi.org/10.1088/1367-2630/ad1a27) give coherent cycle tests. [Wagner et al.](https://arxiv.org/pdf/2302.00705#page=20) explain why three pair overlaps need not identify the sign in unrestricted dimension.
- [Fernandes et al., Theorem 2 and Fig. 1](https://arxiv.org/pdf/2403.15066#page=3) give the pure-state third-order range and its left endpoint. The real lower bound extends by multilinearity to mixed products and their convex mixtures. For general orders see [Xu](https://arxiv.org/abs/2506.13266) and [Silva Pratapsi et al.](https://arxiv.org/abs/2506.17132).
- An earlier formulation uses the symmetry sectors of three registers. [Eggeling and Werner, equations 6, 8–10 and 13](https://arxiv.org/pdf/quant-ph/0003008#page=2) describe the fully separable region, its planar three-ray extreme and a singlet-pair example. A common unitary twirl preserves all permutation means. The product bound therefore does not require the original input to possess that symmetry.
- Within this project, [R166 §2](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-25/Inside-R166/Source.md) already derives the signed survivor $(AB+BA)/2$. [R420 §1](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-30b/Draft-R420/Triangle.md) already uses the oriented complex cycle for evolving copies. The separate R517 question is how far one can recover the bound and its equality conditions from abstract comparison laws.

## What the joint counts can exclude

Here is a direct reduction to the three observed numbers. It concerns ideal ordinary quantum instruments. It is a paper calculation without a claim of priority or machine verification. Assume the four probabilities are valid, set $w=x+2y-2z$ and allow local dimension at least three.

| Preparation model | Necessary and sufficient conditions on this one table |
|---|---|
| One independent product, including mixed inputs | $0\le x\le1$, $y\ge0$, $w\le1$, $z^2\le xy^2$ |
| Any mixture of products, including shared classical drift | $0\le x\le w\le1$, $(2z-x)^2\le xw$ |
| Arbitrary joint quantum input | $1-w\ge0$, $1+x+2y+2z\ge0$ |

For three qubits impose $w=1$ in each row. Then the first two regions coincide. These criteria classify compatibility of the observed table. Different preparations can give the same readings. They assume neither loss selection nor unmodelled disturbance.

**Product.** The antisymmetric weight is $(1-w)/6$. Applying the Hilbert–Schmidt bound to the trace of the product of $\sqrt A\sqrt B,\sqrt B\sqrt C,\sqrt C\sqrt A$ gives

```math
|z|\le \sqrt{x\,\mathrm{tr}(BC)\mathrm{tr}(CA)}\le\sqrt{x}\,y.
```

Conversely take pure vectors $a,b$ with real overlap $c=\sqrt x$. For $`0<c<1`$ put the third input's weights on the normalized sum and difference of those vectors equal to

$$
p_\pm=(y\pm z/c)/(1\pm c).
$$

These are nonnegative. Their sum $2(y-z)/(1-x)$ is at most one. Place any remainder on an orthogonal direction. Direct substitution gives $y,z$. At $c=0$ choose total weight $2y$ in the plane. At $c=1$ choose weight $y=z$ on the common ray. Two dimensions suffice when $w=1$.

**Mixtures.** The preceding construction gives the convex hull of the origin and the curve
$$
(x,y,z)=\left(u^2,\frac{1+u}{2},\frac{u+u^2}{2}\right),\qquad -1\le u\le1 .
$$
Indeed the two in-plane choices are $u=\pm c$. The orthogonal remainder gives $(x,0,0)$ on the segment from the origin to $u=-1$. The curve has $w=1$ and the origin has $w=0$. Thus the mass, first moment and second moment on the curve are $w,2z-x,x$. These satisfy exactly the second row. To attain them for $w>0$, mix a point at the prescribed conditional mean with a distribution on the endpoints of the same mean, interpolating the second moment between the squared mean and one. When $w=0$ only the origin occurs.

In particular $z\ge(x-\sqrt{xw})/2\ge-w/8\ge-1/8$. The minimum forces $w=1$, $x=y=1/4$ and $u=-1/2$ throughout the mixture. The probability that the two signs agree is then $7/16$. By contrast $x=y=z=1/2$ is achievable by mixing the origin and the identical triple equally but impossible for a single product. A trusted result below $-1/8$ excludes all fully separable inputs. Negativity alone does not.

**Joint inputs.** The symmetric and antisymmetric weights are $(1+x+2y+2z)/6$ and $(1-w)/6$. Equivalently they are $p(+,+)-p(+,-)/3$ and $p(-,-)-p(-,+)/3$. These weights are nonnegative. Conversely put these weights in their corresponding sectors. Put $4p(+,-)/3$ and $4p(-,+)/3$ on the two respective $S_{12}$ eigenlines of a standard two-dimensional permutation representation. Such a representation is the zero-sum plane on the three positions of a single excitation. There $z=-1/2$ and $y=-x/2$, giving the required probabilities. The four weights sum to one. For qubits the antisymmetric sector is absent, hence $p(-,+)=3p(-,-)$ for **all** inputs and the real cycle mean is fixed by the three pair swaps. An independent third register beside a singlet pair reaches $-1/2$. This lower endpoint follows also from the real parts of the three cube roots of unity. It cannot certify genuine three-party entanglement.

## What can actually be read from public experiments?

### A real negative cycle estimate from photonic counts

[Rodari et al., Supplementary Notes 5–6](https://arxiv.org/pdf/2410.15883#page=15) give the relation for a balanced three-mode Fourier interferometer. Write $p_B$ for any collision and $p_{FB}$ for full bunching summed over all output modes. The events “one photon in each mode” and “all in one mode” have total probability $1-p_B+p_{FB}$. Equation 10 gives the ideal conversion

$$
z=1+\tfrac32(p_{FB}-p_B).
$$

Applying it to the rounded central values of the nine rows of [Table S6](https://arxiv.org/pdf/2410.15883#page=17) gives, in order,

    −0.1025   −0.0635   +0.0190   +0.0805   +0.0910
    +0.0910   +0.0385   −0.0545   −0.1055

For example the first row gives $1+1.5(0.154-0.889)=-0.1025$. The [replay](optics.py) gives the [arithmetic and consistency check](optics.txt). The authors' direct modulus and phase in that row give $0.104\cos(-3.13)\simeq-0.104$. Both summaries use the same output distribution. This is an arithmetic translation of published estimates, with no independent replication or fitted significance.

**A calibration trap.** Combining that first central value with the three separately corrected pair overlaps gives $w=0.264+0.277+0.315-2(-0.1025)=1.061$. The implied negative antisymmetric weight is impossible in the ideal model. The authors explicitly discuss differing corrections for extra photons and imperfect interferometer settings in Supplementary Note 6. The calculations use rounded estimates from distinct procedures, without a joint error model. The discrepancy warns against combining them as exact moments of one ideal device. It is no evidence against quantum mechanics. The [published article](https://pmc.ncbi.nlm.nih.gov/articles/PMC13315700/) directs requests for underlying data to the authors.

### A coherent quantum circuit with public files

[Doucet and Deffner](https://doi.org/10.1088/2058-9565/ae753f) link [hardware and simulation files](https://github.com/e-doucet/measure-qd-on-nisq/tree/fab412e9c5bbd1a955d06483b52cdc28b28f29b9/data). The [IBM circuit](https://github.com/e-doucet/measure-qd-on-nisq/blob/fab412e9c5bbd1a955d06483b52cdc28b28f29b9/qc_code/IBMExperiment.py) uses one ancilla controlling a cycle on three multiqubit registers. The real-axis ancilla mean estimates the real trace of the product of three normalized states. Two of those states are rank-four projectors divided by four. The [plotting code](https://github.com/e-doucet/measure-qd-on-nisq/blob/fab412e9c5bbd1a955d06483b52cdc28b28f29b9/figures/PLOT_Experiment.py) accordingly multiplies the estimate by 16 for the reported quasiprobability. Use the unscaled mean for a comparison with the product bound. [The paper's hardware discussion](https://arxiv.org/pdf/2601.05350#page=6) reports substantial disagreement with ideal predictions. I checked the repository listing, circuit and plotting source. No third-party serialized data were executed or reanalysed.

Neither experiment records both signs on the same surviving register. A direct check would keep every ordered pair of signs, record losses, verify branch disturbance, and compare matched preparation contexts. A table outside a proposed region first calls for checking the instrument and the input assumptions.

