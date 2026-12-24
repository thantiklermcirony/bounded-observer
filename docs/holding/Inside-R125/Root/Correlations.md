[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R125/Root/Correlations.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Same gravitating writer, same four-reader experiments, different majorities

**Daniel John Murray · Bounded Observer R125 · 25 December 2026 · Ongoing research**

[Gravitating comparison](README.md) · [Sixteen-reader laws](../Copies/README.md) · [Stress](Matter.md) · [Action cost](Price.md) · [Calculation](../../../../papers/records-2026-12-25/Inside-R125/Root/correlated.py) · [Output](../../../../papers/records-2026-12-25/Inside-R125/Root/correlated.txt)

Imagine knowing how a writer loads the expansion throughout the process. You can also calibrate any four of the sixteen readers on known messages. Can you then decide whether a majority is certain to be correct?

**No. The same physical writer, with the same stress process and the same minimum integrated generator spread, works with three different preparations.** Every four-reader experiment below gives identical results. One preparation always has a correct majority. Another permits all sixteen to be wrong. There is a version where even joint interventions on the load, the logical pair, the helper and up to four named pointers cannot distinguish these preparations.

## 1. Only the initial diagonal ensemble changes

Let an input word of sixteen bits record the initial errors. A zero is ready to give the positive sign, a one to give the negative sign. The equiprobable logical sign is independent of this preparation. The positive sign leaves the word alone. The negative sign complements all sixteen bits. Thus $H$, the initial count of zeros, is the final count correct for either sign. Within each count use a uniform mixture. Write $P_h=\Pr(H=h)$.

These are the three count laws of the [exact majority calculation](../Copies/README.md). The comparison adds the ordinary independent product to show where an initially hidden difference in stress can arise.

| Count | A, exact through five | B, intermediate | C, sure majority |
|---:|---:|---:|---:|
| 0 | $1/9360$ | $1/18720$ | 0 |
| 9 | $521/2880$ | $107/576$ | $85/448$ |
| 12 | $7/12$ | $49/96$ | $15/32$ |
| 13 | $21/832$ | $147/832$ | $15/64$ |
| 14 | $9/80$ | 0 | 0 |
| 15 | $47/480$ | $61/480$ | $3/32$ |
| 16 | 0 | 0 | $3/224$ |
| Other | 0 | 0 | 0 |

For any specified $m$ readers, one particular pattern with $j$ correct has probability
$$
 b_{m,j}=\sum_h P_h\frac{\binom{16-m}{h-j}}{\binom{16}{h}},
$$
with impossible terms zero. The [exact check](../../../../papers/records-2026-12-25/Inside-R125/Root/correlated.py) verifies $b_{m,j}=(3/4)^j(1/4)^{m-j}$ for all $m\le4$ and every column. A diagonal preparation gives the entire reduced density matrix from these probabilities. Exact calibration through four cannot decide whether $\Pr(H\le8)$ equals $1/9360$, $1/18720$ or zero.

## 2. The original writer already gives a match

In the main comparison write $F=X^{\otimes16}$ and let $\Pi$ select all words except $H=8$. The helper starts maximally mixed. The conditional generators are
$$
 K_+=X_H\Pi,\qquad K_-=Y_H F\Pi .
$$
The subscript on the Pauli operators denotes the helper. The count $H$ is a separate scalar variable. Every law in the table has **zero** mass at 8. The subspace with $\Pi=1$ is preserved by $F$, including in coherent superpositions during the operation. Thus the full-area gate on the occupied space is $-iK$ and implements the required classical records. In the three experiments $K$ has probabilities $1/2,1/2$ on $+1,-1$ and zero on 0. This follows from the zero trace of either helper axis and the absence of middle strings.

Use exactly the same [material law](Matter.md), with uncompensated baseline or a common compensation calibrated at $w=1$. The root, pressure and evolution depend on the internal word only through $K$. Every load-only experiment has the same outcome probabilities and external density matrices, including adaptive coherent probes. This follows from the spectral projection argument in the main paper. The conditional integrated spread is $\pi/2$ in each experiment, with the same peak stress and fluctuations. Keep the initial external state and sign the same when comparing laws. Nothing here constrains the history of an apparatus used earlier to prepare the three mixtures.

The [product-state lower bound](Price.md) cannot simply be applied to correlated inputs. Instead observe that **each column separately has its initial word support disjoint from its complemented support**. In A and B the event $H=0$ is allowed but $H=16$ is absent. In C it is the reverse. All remaining supported counts are larger than eight and their complements are absent. Thus for the negative sign every initially populated vector must end in an orthogonal word subspace for an exact complement law. This remains true if a helper or waste space is kept. The pure-vector angle bound and mixture variance inequality in the cost proof give $\mathcal A\ge\pi/2$. The specified operation attains equality. This bound concerns the specified final word law. It is not inferred from marginal accuracy alone.

An independent product at the same single-reader accuracy has middle mass $\binom{16}8(3/16)^8$. The original writer then has an extra zero eigenvalue with that probability and an action about $0.9901211$ times the three-column value. The absence of middle weight matters.

## 3. A common law robust even to interventions on four readers

Remove the middle-sector shortcut **for every preparation** by replacing $\Pi$ with $I$. This leaves the three unperturbed experiments unchanged on their occupied subspaces. It also makes the product preparation externally indistinguishable. The product pays the full $\pi/2$ instead of the slightly smaller optimum, and its strict-majority failure is $116522275/4294967296$.

One can keep the two helper axes above. For a coherent controlled flip on a superposition of signs there is a convenient alternative. With logical projections $P_+,P_-$ take
$$
 K=X_H\big(P_+ +P_-F\big),\qquad K^2=I.
$$
At full area this implements the coherent controlled complement with a common helper factor $-i X_H$. The helper returns uncorrelated. Both versions have exactly the same load probabilities for every diagonal pointer preparation. The roots, pressure envelope and all sign-conditioned classical outputs above remain valid. No new subsystem beyond the main reader is needed.

**Joint intervention theorem.** Fix an accessible set $S$ with at least one hidden pointer. Permit arbitrary control of the logical pair, the helper, $S$ and any external probes or memories. The only access to the remaining pointers $R$ is through the untrimmed writer and its load. These operations can depend on earlier results. Their entire output process depends on the diagonal preparation only through its marginal on $S$.

To prove this, factor $F=F_S F_R$. In the hidden space use $D_\pm=(I\pm F_R)/2$. The only hidden operators appearing in the untrimmed generator are identity and $F_R$. Every branch of every allowed sequence consequently has the form
$$
 D_+\otimes J_+ +D_-\otimes J_- .
$$
The indices here refer to hidden flip eigenvalues, not to the sign. Indeed arbitrary accessible operations act identically on these two sectors, and the coupled operation is obtained by substituting $F_R=\pm1$ inside its two blocks. Taking spectral roots, time ordering and composing instruments all preserve this form.

For the initial diagonal pointer density $\rho_{SR}$, no hidden computational word equals its bitwise complement. Therefore

```math
 \mathrm{tr}_R(F_R\rho_{SR})=0,\qquad
 \mathrm{tr}_R(D_\pm\rho_{SR})=\rho_S/2.
```

Cross terms vanish under the hidden trace by orthogonality. The unnormalized accessible output is the equal mixture of the two $J$ branches applied to the same accessible input, including $\rho_S$. This proves the claim. The conclusion does not require that a probe leave the final records intact.

In particular A, B, C and the product pass **the same joint process tests** on any four named pointers. A and the product pass the same such tests on any five. The argument covers a classical adaptive choice if the union of pointers touched on each transcript has the specified size. It does not give an observer coherent access to all pointers under the name of a small query. It does not cover a device that moves from one group to another and retains information from the earlier group until the union is larger. With the original $\Pi$ a local intervention can move a word into the middle sector, so the strengthened claim uses the untrimmed law.

**A way to break the stronger claim on the original device.** Flip just one designated pointer before the comparison and resolve whether $K=0$ during the pulse. Only counts 9 and 7 can enter the middle sector, each with conditional probability $9/16$. The zero-eigenvalue probabilities become $521/5120$, $107/1024$ and $765/7168$ respectively. This is zero incremental interaction, with the common radiation background still present. A one-bit intervention has exposed a distinction absent from every passive four-pointer test. The untrimmed writer removes this route by giving the middle sector the same interaction spectrum as every other sector.

## 4. The first detectable difference depends on access

**Known sign.** For five final records the conditional total variation distance between A and C is $3/2912$. An observer collecting the final four records alone, with no sign label, has best fair-sign accuracy $27/32$ for all four preparations. This is the product majority rule with a fair tie break. The observer's unrestricted quantum measurement cannot improve it on diagonal states.

**Unknown fair sign and only raw final outputs.** For $m$ named readers the probability of a specified raw pattern becomes $(b_{m,j}+b_{m,m-j})/2$. At five the deviation from product alternates with parity of the number of errors. Complementing five bits reverses that parity, so it cancels. Even five raw outputs agree exactly. At six the raw total variation distance between A and C is $241/80080$, and all four preparations are pairwise distinct on six raw outputs. This is a distinction between data from one full trial and knowledge of the input during calibration.

**All sixteen with a known table.** A wrong majority need not mean loss of the sign. Since the two conditional supports are disjoint for each of A, B and C, every one of those tables permits perfect sign recovery. In A and B reverse a unanimous answer and accept any nonunanimous majority. In C trust every majority. This makes the hidden difference particularly sharp. Infallible recovery is possible in all three experiments, but there is no single infallible decoder that works for them all.

**Unknown one of the three tables, one trial, raw records only.** The optimal worst-case decision reverses a unanimous answer with probability $14/1769$. Its error is exactly $3/28304$. To see this, symmetrize the rule under complementing all outputs and swapping the sign names. This keeps the fair-sign error under each law. On nonunanimous words majority is always correct in all three. If the reversal probability on unanimity is $s$, the remaining errors are
$$
 (1-s)/9360,\qquad (1-s)/18720,\qquad 3s/224 .
$$
Balancing the first and last gives the optimum. This minimax statement excludes the independent product and any separate training data revealing the table.

## 5. What changes physically?

The preparation's entropy and largest word probability differ. For a word with $h$ zeros its probability is $a_h=P_h/\binom{16}h$. The entropy deficit relative to sixteen maximally mixed bits is $16+\sum_{h:P_h>0}P_h\log_2 a_h$. With free mixing of permutations and $k$ initially clean bits among sixteen, the exact minimum whole clean-bit count is $\lceil16+\log_2\max_h a_h\rceil$. Indeed the initial state is uniform on $2^{16-k}$ words. No mixture of permutations can exceed its peak. Conversely a probability vector with this cap lies in the convex hull of the uniform vectors on that many words. At a vertex two fractional entries could be perturbed in opposite directions, and normalization rules out just one fractional entry.

| Preparation | Entropy deficit in bits | Whole clean bits | Action with untrimmed writer |
|---|---:|---:|---:|
| A | 4.12657 | 9 | $\pi/2$ |
| B | 4.07941 | 10 | $\pi/2$ |
| C | 3.98953 | 10 | $\pi/2$ |
| Independent | 3.01955 | 10 | $\pi/2$ |

This specifies one resource convention, with randomness supplied. The table does not price an actual sampler, the number of gates, initial cooling or eventual reset. The gravitating comparison starts after preparation and uses the same bounded stress envelope as the collective reader. It distinguishes what the available records can certify from what their preparation may have cost.

Run `python -B correlated.py` with NumPy. [The transcript](../../../../papers/records-2026-12-25/Inside-R125/Root/correlated.txt) includes the exact rational tests, the two decoder calculations and enumerations of all 65,536 input words. It also simulates four coherent interventions. Write each hidden string as its first bit followed by the exclusive OR of that bit with a list of relative bits. A global hidden complement changes only the first bit, so the relative bits can be traced out before simulation. This reduction is exact for the untrimmed writer. The hidden-sector argument is a written proof. No physical trials are claimed.
