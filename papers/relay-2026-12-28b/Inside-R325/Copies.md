# How many witnesses does it take to erase the clue?

**Daniel John Murray · The Bounded Observer · R325 · Operational consequence**

[Construction](Memory.md) · [Calculation](memory.py) · [Output](memory.txt)

In the binary sequence in [Memory](Memory.md), the only surviving interference is between a word and its bitwise complement. Copies of the individual labels can hide exactly that evidence. The reliability of each witness taken separately does not determine how much evidence survives.

## 1. Independent copies

Let each call write its basis label without changing that input, into a new private tag. The two pure normalized tag states have real overlap $\lambda_j$ between zero and one. Phases can instead be included in a calibrated signal correction. No subsequent interaction uses these tags. The investigating laboratory cannot read them coherently. Their owners could read them locally.

Tracing out one tag gives $\lambda_j$ times identity evolution plus $1-\lambda_j$ times complete dephasing. Expand the product across calls. Every term with any dephasing is exactly the fresh process by the full adaptive result in [Memory](Memory.md). The other term has weight $\prod_j\lambda_j$. The fresh reference is unaffected by the tags. Hence the full gap is exactly

$$
 \mathcal D_K=\tfrac12\prod_j\lambda_j.
$$

For equiprobable bits, the two pure states have optimal success $(1+\sqrt{1-\lambda_j^2})/2$, from the two eigenvalues of their density-matrix difference. With optimal read error $p_j\le1/2$, $\lambda_j=2\sqrt{p_j(1-p_j)}$. A single perfect unread tag removes the entire signal. Unlimited readable classical copies of that tag do not restore the phase under this access restriction.

## 2. Copies sharing one uncertainty

Suppose the $K$ private tags start instead in the coherent state $\sqrt{1-p}|0^K\rangle+\sqrt p|1^K\rangle$. Each arriving signal controls a flip on its own tag. On history $x$ their final state is

$$
 f_x=\sqrt{1-p}|x\rangle+\sqrt p|\bar x\rangle .
$$

Each owner can read their own label with accuracy $1-p$, exactly as for independent coherent tags launched from the corresponding one-qubit superpositions. But now the overlap for **every complementary pair** is $\lambda=2\sqrt{p(1-p)}$. All other off-diagonal pairs were already absent. Multiplication of the history matrix by the tag overlaps therefore produces exactly the mixture with a single weight $\lambda$ on the coherent device and $1-\lambda$ on fresh dephasing. The full gap is $\lambda/2$ at any length.

| Six contacts | Error of each tag | Best equal-prior success in detecting the rival |
|---|---:|---:|
| No marks | 50% | 75% |
| Independent coherent tags | 10% | 51.1664% |
| Tags sharing one coherent error | 10% | 65% |
| Any one perfect inaccessible mark | 0% on that mark | 50% |

The shared preparation is an additional physical resource. A purely classical mixture of all zeroes and all ones has the same read errors but loses this interference upon tracing out the tags. The coherence of the shared source matters.

## 3. Why the shared result is extremal

Suppose the unread tag for each definite history is a pure joint state $f_x$. A purification of a mixed launch may be included. Assume a fixed local decoder of at least one bit is correct with probability at least $1-p$ for **every** definite word. Then for every pair $x,\bar x$ this same measurement distinguishes the two joint states at least that well. Hence $|\langle f_x,f_{\bar x}\rangle|\le 2\sqrt{p(1-p)}=\lambda$.

For an arbitrary coherent tester, purify the tester's operations and denote its terminal path vectors by $v_x$ before tracing the history tags. The diagonal reference has total probability $`\sum_x\|v_x\|^2=1`$. The difference of terminal density matrices is a sum of $|v_x\rangle\langle v_{\bar x}|$ with coefficient magnitudes at most $\lambda$. Its trace norm is bounded by $`\lambda\sum_x\|v_x\|\|v_{\bar x}\|\le\lambda`$. This proves the sharp upper limit $\lambda/2$ on every event gap. The shared coherent tag construction attains it.

The guarantee is uniform over words. Mean accuracy on an uncontrolled input ensemble would allow a tester to deliberately probe a weakly marked pair. These calculations concern the cost of copying a record and which degrees of freedom remain accessible. They make no claim about subjective experience.
