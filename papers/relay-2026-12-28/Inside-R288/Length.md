# When causality saves a cell

R288 · [Guide](README.md) · [Process theorem](Intervention.md) · [Full interpolation and dimension proof](length.py) · [Exact finite checks](length.txt)

Can the probe be shorter than the first proof in Intervention requires? Yes, even though an arbitrary stationary stream can fool the shortened test at every even width.

Use the same reflection, complementary input reference, calibrated probe and consistent stationary sequence of normalized Choi states as in Intervention. Put $k=\lceil S/2\rceil$. A probe cell now consists of a retained input reference and an output signal. Let $V_j$ be the target support on $j$ cells and $p_j$ the failure probability for that support.

| Target width | Sufficient length for causal devices | Shortest length for arbitrary stationary streams |
|---|---:|---:|
| 1, 2 | 2 | 2 |
| 3 | 2 | 2 |
| 4 | 2 | 3 |
| $S\ge5$ | $\lceil S/2\rceil$ | $\lfloor S/2\rfloor+1$ |

The causal column is proved minimal through $S=4$. Minimality above that remains open. Tests are on adjacent cells, with zero rejection probability on the exact target. As in R287 the conclusion at zero concerns a population probability, not a finite set of successes. For both lists the test is one projection within sectors of fixed charge.

## At width four

Two adjacent cells have support dimension 25 in the 256-dimensional probe space. A single-cell test cannot distinguish the target from a process alternating two independent identical stores. Each one-cell state is exact, but the first two-cell state of the alternating process is the product of the marginals with rank 81. Under the maximally mixed average input the two-store preparation is invariant. The same obstruction works at widths one through three. Conversely, among arbitrary stationary streams a repeated letter of maximum positive store shift passes every two-cell test at width four. That stream violates the required input reference statistics.

Let $H$ be the sum of the three two-cell failures on four cells. In grades of absolute value at most six, its kernel equals the four-cell target support. Here grade means total input charge minus total output charge. Extra directions can occur at absolute grade seven or eight. The [rank certificate](length.txt) proves the required bounds without a numerical singular-value cutoff.

Split the three-cell failure by grade $r$. On the fourth reference require the label for an empty input if $r>0$ and a full input otherwise, leaving the fourth output unrestricted. The resulting projector $E$ has support at absolute grade at most six. It kills the four-cell target support since that support must pass its three-cell prefix test. It therefore kills the whole kernel of $H$.

Causality is decisive. If the last output is traced away, earlier cells and the final reference have joint density $\rho_3\otimes I/4$. The expectation of $E$ is exactly $p_3/4$. With $\Delta>0$ the smallest positive eigenvalue of $H$ we get

$$
 p_3/4\le\langle H\rangle/\Delta=3p_2/\Delta .
$$

Thus two cells imply the three-cell test used in the longer proof, with a finite loss factor. Knowing only that each reference looks random would not justify the joint density identity.

## General reduction

The detailed [proof and calculation](length.py) first remove redundant letters by a change of basis within each grade. The remaining nine store directions include the identity, steps of one and two in either direction, and two diagonal weights. For $S\ge7$, products of length $m=k-1$ separate all starting positions at each displacement of absolute value less than $2m$. At the extreme displacement there is just one nonzero product in each direction. The proof interpolates the sine ratios on interior points and uses truncated shifts to remove the two walls. Comparing the two ways to extend a middle word then fixes the endpoint coefficients. This yields the following intersection statements for $S\ge3$, using the small certificates below at widths three through six.

* For odd widths, the two overlapping $k$-cell supports intersect in $V_{k+1}$. Thus $p_{k+1}\le 2p_k/\Delta$ for the corresponding two-term gap.
* For even widths, the common space of three overlapping $k$-cell constraints on $k+2$ cells agrees with $V_{k+2}$ through absolute grade $2(k+1)$. The final-reference argument gives $p_{k+1}\le12p_k/\Delta$ for that three-term gap.

The small-width certificates specialize the algebraic sine recurrence in a finite field. An invertible minor after specialization certifies rank **at least** that large over the original field. Full rank of the local columns is checked in both fields. The intersections are kernels of linear constraints, so their modular dimensions are **upper** bounds on the true dimensions. The target supplies the matching lower bound on the required grades. Widths seven to twelve have both the paper argument and finite checks.

For arbitrary streams the product of repeated extreme letters passes up to $\lfloor S/2\rfloor$ cells. It fails on longer blocks where the accumulated displacement exceeds the full width. At width one the alternating-store example already rules out a one-cell test. Together with the longer theorem and the odd-width improvement this gives the last column.

The upper error order against any causal policy remains $O_S(n\sqrt{p_k})$ for the shortened test. The phase rival in Intervention also gives a matching lower order, since the same perturbation has $p_k\le k^2\theta^2$. A finite positive gap is enough for this asymptotic statement. No numerical value of the short-test gap is supplied. [The certified constants](constants.txt) concern the longer test.
