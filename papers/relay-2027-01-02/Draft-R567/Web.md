# Two trips distinguish a nearby swap from a distant one

**R567 · A finite permutation result from a parallel review**  
[Exhaustive examples](web.py) · [Results](web.txt) · [Group algebra](Reader.lean) · [Other reviewer tests](Audit.md)

A parallel investigation, *Room or bend*, reported an apparent problem. A reward big enough to favor a regular web over a loose one also suppresses changes to its links. A nearby change breaks 23 returns and a distant one 24 on a regular five-door example. **The second trip through the same ring separates them exactly.** It is possible to define contact here with no Euclidean embedding. Whether the dynamics favors this contact is still open.

## 1. Exact count

Take a finite abelian group of $N$ sites and $d\ge3$ translations $U_i:a\mapsto a+e_i$ between copies of the sites. Arbitrary common relabelings of each side are harmless. Suppose all directed differences $e_j-e_k$ with $j\ne k$ are distinct and nonzero. This excludes differences of order two. For each unordered triple use the six-door return of [Pulse §1](Pulse.md). Count as a failure each starting site it moves. Orientation and starting point on the loop only invert or conjugate the permutation, preserving every power's count.

Swap the two outgoing destinations of door $i$ at sites $a,b$, so $U_i'=U_i t$ with $t=(a\ b)$. Call this swap **adjacent** if $b-a=\pm(e_j-e_k)$ for two other doors. It then spans a two-step return path in the unchanged doors. The word “distant” here means only failure of this adjacency test.

A triple without $i$ closes. For a triple with $i$, the ring is conjugate to a product of two transpositions. Indeed, express it as the group commutator of $U_i' U_j^{-1}$ and $U_k U_j^{-1}$. The original relative translations commute. Moving the unchanged factors outside leaves a transposition times its translate by $e_k-e_j$, up to conjugation. The [Lean lemma](Reader.lean) one_swap checks that step after moving $t$ across $U_j^{-1}$. No metric was used.

| Supports of the two transpositions | Permutation | Moved after one trip | Two trips | Three trips |
| --- | --- | ---: | ---: | ---: |
| Disjoint | Two disjoint swaps | 4 | 0 | 4 |
| One point in common | A three-cycle | 3 | 3 | 0 |
| Identical, excluded here | Identity | 0 | 0 | 0 |

Put $R=\binom{d-1}{2}$. At most one of the $R$ triples overlaps, and exactly one does for an adjacent swap. The three total losses are therefore

$$
 (4R-1,3,4R-4)\quad\text{or}\quad(4R,0,4R)
$$

respectively. This proves the reported 3, 11 and 23 for $d=3,4,5$ in this family. Crucially the second trip is silent on **every distant swap**, as well as on the original web. One trip distinguishes a distant swap from the original. A nearby swap can escape the second-trip test in a small quotient containing a direction of order two. The [finite checks](web.txt) retain four such counterexamples. Multiple defects and arbitrary permutations are outside the promise.

## 2. A construction and its cost

The first-trip reward alone prices the two types nearly equally. With the unmodified web as a fixed reference, count labeled single edits. Each door has $NR$ adjacent pairs and $\binom N2-NR$ distant pairs. At penalty $b$ per first loss and bonus $c$ per second loss, the exact edited weight relative to that reference is

$$
 d N R \exp[-b(4R-1)+3c]
 +d\left(\binom N2-NR\right)\exp[-4Rb] .
$$

The two terms count nearby and distant edits separately. For $d=5$, set $b=(3/10)\log N$ and $c=(59/30)\log N$ as a diagnostic. The nearby contribution becomes 30 while the distant contribution is $O(N^{-5.2})$. With $c=0$ both vanish. This is a tuned illustration within a restricted comparison. The positive bonus could favor unrelated permutations elsewhere, and no reflection-positivity property is claimed for it. Counting the two powers does not by itself fix the equilibrium or recover gravitational curvature.

**A coherent observer.** Assume coherent permutation and inverse queries, a reference of the same size, preparation of $\Omega=N^{-1/2}\sum_x|x,x\rangle$, reflection about $\Omega$, and a test of its span. If the two copies transform contragrediently, $\Omega$ is basis independent. Only one copy goes through the return. The overlap after the squared loop $L^2$ is $\mathrm{tr}(L^2)/N$. The probability outside the initial span is zero or $p=1-(1-3/N)^2$. The number of operations per trial of this overlap is twelve. This needs independent reference access, beyond paired transport of both copies.

Let $\theta=\arcsin\sqrt p$. Compose reflection about the output state with reflection about the initial line, choosing overall sign to rotate away from that line. In their two-dimensional span the angle increases by $2\theta$ per step, so after $k$ steps the probability outside is $\sin^2((2k+1)\theta)$. Reflection about the output uses the squared loop, the initial reflection and its inverse route. Take $k$ nearest to $\pi/(4\theta)-1/2$. Success on the affected triple is at least $1-p$ and tends to one. An unaffected triple never triggers. Trying all triples at fixed $d$ costs $O(\sqrt N)$ door calls. The observer needs the wiring operations and the group size, without knowing where the swap or its neighboring slots are. For context see [amplitude amplification](https://arxiv.org/abs/quant-ph/0005055).

**Lower bound.** Fix the edited door and a displacement of each type. Translate the two edited sites together by a uniformly random group element. Even with the original web given, an input to the unedited oracle has expected squared mass at the two altered positions at most $2/N$, including inverse calls where the two positions are the corresponding images. Replace queries along the unedited history one at a time, retaining all work registers. The mean output vector distance after $K$ calls is at most $2K\sqrt{2/N}$ by the triangle inequality and Cauchy–Schwarz. This bounds any acceptance probability change. Comparing the two random types through the unedited reference proves $\Omega(\sqrt N)$ coherent queries for fixed positive advantage. This uses the [quantum search hybrid method](https://arxiv.org/abs/quant-ph/9701001). A classical observer querying one site at a time encounters an altered entry with probability at most $2K/N$ along the original history and can scan all sites. Its order is $N$. Both claims concern the specified hidden edit, without advice about its location.

## 3. What was checked

The parallel reader's 78 diagnostics reproduced exactly in a separate directory and the six Lean statements checked with the standard axioms. The mass estimates there assume a comparison of total weights and an input cost per edit. A bound on the contribution of single edits cannot by itself rule out all multi-edit configurations. The new computation here enumerates 13,572 edits independently. It verifies the two-trip diagnostic directly in permutation arrays. The reference script and Lean source have the following SHA-256 identifiers, with private files retained separately.

~~~text
1df17d61f69ce63e0f28fb36131140d8ce2d29618eabbc67705139e1bc3a58d1  check_room_or_bend.py
cac5becf8f71ea3be034b5b12364b2614a7b809f53020a281dff10ba37e601fb  RoomOrBend.lean
~~~
