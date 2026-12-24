# What the spectrum forgets about the observer's record

[Map](../README.md) · [Label theorem](../Label/README.md) · [Explicit preparations](../../R95/Probes/README.md) · [One-bank charges](../../R95/Inertia/README.md) · [Lean](Bank.lean) · [Log](Lean-log.txt) · [Program](check.py) · [Replay](results.txt)

**A zero against a third.** At local charge $+4$, after a recorded change in the left bank, the ideal probability of finding the affected site in its distinguished doublet is exactly **zero** for the three-mode device and **one third** for the four-mode device. This predicts an event the first device forbids. It uses more local access than the cross-ratio test. Both predictions concern specified preparations and measurements in a finite model.

## 1 · A cancellation that leaves a physical trace

Prepare the [R95 addressable states](../../R95/Probes/README.md) of opposite charge $k,-k$ and common twice-spin $\ell$. These have an oriented left bank. A symmetric or antisymmetric combination of the two orientations need not give this test. In these equations charge means the generator of the internal phase operation. Its identification with electric charge would require additional physics.

Write $e=k^2/A+\ell(\ell+2)/B$ as in [Exchange](../../R96/Exchange/README.md), $N=12$, and put $h=0$ for the real four-mode device or $h=3k$ for the complex three-mode device. The retained generator squares on the left sum to $4N+h$. The real case has four squares per site. The complex case has $m=2N/3+k$ active sites with sum $5m+2(N-m)=4N+3k$.

Read the bank of origin of the edge along with the change tag. In the squared transition norm the changed and unchanged weights for that bank are
$$
O_L=(N-1)[N(D-4)-h],\qquad U_L=4N^2-e+Nh.
$$
For $O_L$ sum the odd self terms. For $U_L$ use $`\sum_{i<j}(T_i-T_j)^2=N\sum_i T_i^2-(\sum_i T_i)^2`$ for each retained generator. The two right weights have $-h$. All four weights divide by the same $\xi$ when conditioned on occupation.

In the total $\xi=2DN(N-1)+8N-2e$ the sign is lost. The records obey a separate identity
$$
(N-1)(U_L-U_R)=N(O_R-O_L),\qquad
\Pr(L\mid\mathrm{changed})=\tfrac12-\frac{h}{2N(D-4)} .
$$
The probability is $1/2$ in the real case and $1/2-k/32$ in the complex case. Reversing charges swaps the asymmetry while preserving every coupled energy. The bank test at $k=4$ is therefore $1/2$ versus $3/8$. The conditioned result is independent of spin and timing. Uniform changes of the retained spin and central gains alone still leave $O_L,O_R$ intact.

If the two bank labels are retained with unknown positive efficiencies $a,b$, common across the swap, divide the measured L/R odds before and after reversal. The result is $(O_L/O_R)^2$. The square root gives the oriented odds. Mislabeling and preparation-dependent gain drift are separate errors.

## 2 · Look at the site that changed

The changed record identifies an edge and the endpoint that changed. Measure the final local projector $P$ there in the same readout. Use the active doublet in the three-mode case and the positive charge doublet in the four-mode case. This single operation assumes an agreed sign of the local phase axis. Since the odd operators exchange $P$ and $I-P$, the new outcome tells which subspace the site occupied just before the odd action in the transition amplitude. There is no earlier projective measurement.

Let $X$ count the transition weight from $P$ into its complement and $Y$ from the complement into $P$, omitting the common factor $N-1$. The one-site odd squares give

| Device | Initial sites in $P$ | $X$ | $Y$ | $\Pr(P\text{ final}\mid L,\text{ changed})$ |
|---|---:|---:|---:|---:|
| Four real modes | $(12+k)/2$ | $12+k$ | $12-k$ | $(12-k)/24$ |
| Three complex modes | $8+k$ | $3(8+k)$ | $6(4-k)$ | $6(4-k)/(48-3k)$ |

At $k=4$ the left complex bank starts fully active. Every change takes it out of the active subspace. The real bank still has four negative-charge sites. The record resolves a distinction absent from the total energy.

For a control away from zero, reverse the preparation and form the ratio of $X/Y$ odds at $k=2$ to those at $k=-2$. The common positive efficiencies of the two endpoint outcomes and both run yields cancel. The prediction is **49/25** for four modes and **5** for three modes. This is an alternative when a null could reflect a dead channel. At $k=4$ use the zero directly and verify nonzero response on reversal.

## 3 · Scope of a failure

Given independent perfect readings at $k=4$, twelve left changes all missing the final doublet have probability $(2/3)^{12}\approx0.00771$ in the real device and probability one in the complex device. That is a one-sided comparison for two fixed ideal models, conditional on reaching twelve such events. Unknown detection bias invalidates that number. For example if the observed positive probability on a true null is at most $\epsilon$ per accepted event, a union bound allows up to $12\epsilon$ chance of a spurious positive in twelve. Report the blank count, the opposite preparation, separately checked false positives and the stopping rule.

The measurement requires access to the endpoint, a preparation with known orientation and uniform odd couplings. It tests the architecture used to define those preparations. In a laboratory that already knows the number of local modes the distinction is a consistency check. It supplies no evidence by itself about which architecture occurs in nature.

Lean checks the weight algebra, cancellation, zero condition and multiplicative losses. The code independently constructs both generator sets and tests the projected odd operators. Many-body spin and charge sectors are inherited from R95.
