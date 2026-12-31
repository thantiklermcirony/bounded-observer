# Can an observer calibrate the reference from ordinary records?

[R503 guide](README.md) · [Copies](Copies.md) · [Budget](Reference.md) · [Code](record.py) · [Transcript](record.txt)

**Two laboratories can show from their own correlations that a source will work as a reference. A perfect copy of one local bit kept elsewhere can make that same source useless for the joint sign task.** This is a statement about a specified two-level model and two distinct uses of a record. It does not assert that observation generally erases information.

## Test the reference before using it

Work in two real two-level systems per pair. Write

```math
X=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
Z=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad
R=XZ,\quad W=R\otimes R.
```

Here $Z$ denotes the local binary observable. The joint sign named $Z$ in [Shared](Shared.md) is called $W$ here. Use a repeatable reference source with arbitrary real density $\sigma$. Compare the local $X$ outcomes on one set of reference trials and the local $Z$ outcomes on another. Let $x,z$ be the means of the products, with $t=\mathrm{Tr}(\sigma W)$ the hidden reference correlation.

The joint signs $X\otimes X$ and $Z\otimes Z$ commute and their product is $W$. Their four simultaneous event probabilities are nonnegative. This gives the sharp interval from just these two means
$$
-1+|x+z|\ \le\ t\ \le\ 1-|x-z|.
$$
Every point in the interval is attained by $(I+xX\otimes X+zZ\otimes Z+tW)/4$, diagonal in the common eigenbasis. Thus $|x|+|z|>1$ is necessary and sufficient for **these two correlations alone** to certify a nonzero sign and gives $|t|\ge |x|+|z|-1$. If $z=1$ then $t=x$ exactly. With error bars use lower bounds on the magnitudes and require that their sum still exceeds one. The axes and the relation $R=XZ$ must be calibrated on each side. The tests cost extra pairs if the source is unknown.

This resolves a possible puzzle. The family $\rho_t=(I+tW)/4$ has $x=z=0$ and hides its orientation from all such tests. A different source can carry the same useful $t$ together with locally accessible evidence for its sign. Independent averaging over conjugation by $I$ or $R$ on **each** side converts any $\sigma$ into $\rho_t$. This kills the local $X,Z$ components, leaving only $I$ and $W$ in a symmetric real density. An initial attempt using one coin failed on $(I/2)\otimes((I+Z)/2)$ because the far marginal survives. The [script](record.py) preserves this failure. The single coin in the filtered theorem works there because each input is already confined to a definite joint sign.

## The exact value of one reference

Give the laboratories one target $\rho_{Hs}$, where $0\le s\le1$ is known and $H$ is an equally likely unknown sign, and an independent pair from $\sigma$. Assume $t$ or its sign is known. With the [local real operations and message rules](Copies.md), the optimal probability of guessing $H$ is
$$
P_{\rm target}=\frac{1+s|t|}{2}.
$$

**Proof.** Write $D=(\rho_s-\rho_{-s})\otimes\sigma$. Every permitted effect is invariant under the partial transpose $\Gamma$ on both of the first laboratory's halves. It therefore sees only $(D+D^\Gamma)/2$. The part of a real symmetric two-bit density odd under transposing the first side is exactly $tW/4$. Since $W$ itself changes sign, the visible difference is $st(W\otimes W)/8$. It has trace zero and trace norm $2s|t|$. With equal priors any binary effect $0\le E\le I$ gives an excess over chance of at most half the positive trace, hence at most $s|t|/2$. To attain it, each laboratory measures $R\otimes R$ on its target half and reference half and they multiply the replies, using the sign of $t$ to orient the guess. No assumption on the rest of $\sigma$ is needed. The conclusion is for a single reference. The multiple-draw allocation proofs explicitly use independent sources of the stated form.

## What if a third system retains the answer?

Let a memory $E$ be correlated with the reference pair, with arbitrary joint real state and marginal $\sigma$. It is inaccessible during the target task. In a separate prediction task the memory tries to guess the outcome of $Z$ on the first reference half. Denote its optimum by $P_{\rm memory}$, including any advantage due to a biased prior. Set $d=2P_{\rm memory}-1$.

For a memory decision observable $M$ with $-I\le M\le I$, the success bias is the expectation of $A=Z\otimes I\otimes M$. Put $B=W\otimes I_E$. The observables anticommute, $A^2\le I$ and $B^2=I$. Therefore $(aA+bB)^2\le(a^2+b^2)I$ for all real $a,b$. Taking the best memory decision and using $(a,b)=(d,t)$ gives
$$
d^2+t^2\le1,\qquad
(2P_{\rm target}-1)^2\le s^2\big[1-(2P_{\rm memory}-1)^2\big].
$$
These are alternative uses of the source. No simultaneous measurement of the incompatible tasks is assumed.

**The bound can be reached.** Take the normalized real vector
$$
(|00\rangle|e_0\rangle+|11\rangle|e_1\rangle)/\sqrt2
$$
with unit memory vectors of overlap $c\in[0,1]$. Then $z=1$ and $x=t=c$. The memory can distinguish the two equiprobable unit vectors with bias $\sqrt{1-c^2}$, since the difference of their half-weighted projections has nonzero eigenvalues $\pm\sqrt{1-c^2}/2$ when $c<1$. For a unit-strength target this gives

| Memory's chance of guessing the local bit | Labs' chance of guessing the target sign | Agreement on the ordinary $Z$ record |
|---:|---:|---:|
| 100% | 50% | 100% |
| 90% | 80% | 100% |
| 80% | 90% | 100% |
| 50% | 100% | 100% |

The last column never moves. The agreement everyone can see fails to say what the shared system can still do. The second local comparison supplies that missing information in this family.

The quadratic tradeoff belongs to the established family of path-information and visibility bounds. Compare [Englert, 1996](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.77.2154). Here the competing use is an optimal two-laboratory decision on a separate target. No priority claim is made. This is a written proof with synthetic checks. The physical source, independence, trusted real operations, memory access restriction and calibrated axes are hypotheses.
