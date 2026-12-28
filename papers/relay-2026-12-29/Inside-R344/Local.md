# How long before one observer can read two distant records?

**Daniel John Murray · Bounded Observer · R344 · Conditional results on local operations**

[Two-copy protocol](../Two-copies-R343/Pair.md) · [Single-pointer alternative](Probe.md) · [Run the checks](local.py) · [Results](local.txt)

A laboratory with 240 individual readouts could inspect them all at once. When can **one location** have a reliable answer? The answer depends on whether the apparatus is allowed to leave a trace of which rejected input it saw.

| Interaction graph on 240 sites | Earliest local record | Earliest record that also preserves all failure coherence |
|---|---:|---:|
| Every pair can interact | 8 rounds | Between 8 and 15 rounds |
| Path, output near the middle | 120 | 239 |
| Path, output at an end | 239 | 239 |
| Star, output at the hub | 239 | 477 |

A different restriction gives a sharp memory cost. If only one reversible register travels past the inputs once, it needs **241 independent states** to report both orders separately. If the orders may be merged, 240 suffice and are necessary. None of these counts measures a laboratory device.

## 1. What has to be recorded

For the two-copy calibration test, each copy has 60 signal spins and 60 reference spins. Write $O$ for a completely empty copy and $F$ for one filled at all 120 sites. A participant must distinguish the ordered strings $(O,F)$ and $(F,O)$ from one another and from everything else. The two distinguished inputs are one-dimensional. Recording the order prevents unwanted interference between orders when using the strings to calibrate two independent readers.

Mask the input logically against the target $(O,F)$. A correct site has label 0 and a mismatch label 1. The three answers are all zeros, all ones and mixed. No physical spin is flipped to apply the mask. The controls know which copy is which. The same logic works for any pair of complementary targets.

More generally use $n\ge 3$ sites. Each has one data spin with occupations 0 and 1. The fixed interaction graph specifies which two sites can share an operation. A round consists of disjoint calls along edges, with any local operations folded into those calls. A call may act on a bounded number of wires at the two ends. The constructions below use no more than 12 wires per call for the three-answer task, independently of $n$. They permit data-controlled operations on neutral memory. Neutral means both memory levels have the same particle count. The data occupations commute individually with every call in the classifiers. Energy degeneracy, control precision and a clock to enact the chosen schedule are separate assumptions.

The same schedule serves all inputs. Scratch starts independent of the data. There are no free long-range signals, including classical ones. The output is an ordinary localized register at a specified vertex $r$. We do not assume a spatial metric, an embedding, a dimension or a speed in metres per second. A temporal path in this graph is a sequence of permitted contacts in strictly increasing rounds. One physical interpretation of a round costs time only after the contact durations have been specified.

### Two specifications for the same answer

* **Early record.** The output labels every basis input correctly and data occupations remain unchanged. The construction works coherently before the record is read, but extra workspace can retain details of failures. The two distinguished one-dimensional inputs are undisturbed. This suffices for the first success rate when every other pair is a failure and the later readers have no access to the workspace.
* **Clean record.** The only information left in the apparatus is the answer. For every input the operation acts by linear extension of $|x\rangle|0\rangle\mapsto |x\rangle|f(x)\rangle$, with the same blank scratch at the end. The labels are orthogonal. In particular the operation preserves every superposition of failures, with its relative phases.

The extra requirement is physical. An apparatus that inadvertently keeps a detailed measurement on a discarded wire may produce the right success count and still fail the second specification.

## 2. Exact time to the early record

Let $b(r)$ be the minimum number of rounds to broadcast from $r$ to all vertices under the call rule. A vertex informed before a round may inform one neighbour during it. This is the classical [telephone broadcast model](https://www.contrib.andrew.cmu.edu/~ravi/R-focs94.pdf). Write $`b_*=\min_r b(r)`$.

**The minimum early depth is $b(r)$.** Follow a local answer observable backwards through a circuit. Its possible support grows only by the matched edges incident on that support. If any site is missing, change that single input bit on a matching string. The correct answer changes while the localized output distribution stays the same. Hence even worst-case error strictly below one half requires all sites. Reading contacts backwards gives a broadcast from $r$. Input-independent entanglement in the apparatus does not change that support argument.

For equality, retain the first transmission into each new vertex of an optimal broadcast. This is a spanning tree with a timed schedule. Reverse it. A site initially represents the set of orders compatible with its own input. At each reversed contact the parent takes the intersection of its current set with the child's completed set. At the end the remaining set is either a singleton or empty. The result has reached $r$. Section 4 implements every update reversibly.

The same lower bound for a fixed schedule holds if the two orders are merged into a single yes. Every bit still matters. A disconnected graph gives no finite time. For a complete graph doubling is possible each round up to saturation, so the minimum is $\lceil\log_2 n\rceil$. A path needs one call per edge along each arm, with a one-round delay before the second arm starts. On a star the centre must take part in every call. Counting graph distance alone would miss this bottleneck.

## 3. Why a clean failure costs more

A coherent detector forces a dependency from **every site to every other site**. Fix distinct sites $i,j$. At $i$ prepare an equal superposition of a match and a mismatch. Set all other sites to match. One component gives success and the other failure, so a local test for the original superposition succeeds with probability $1/2$ after ignoring the answer. Change just site $j$ to a mismatch. Both components now fail, so the same local test succeeds with probability one. The condition $n\ge3$ excludes an accidental match to the opposite order.

This interference test can preserve particle number. At $i$ include one otherwise untouched spectator spin and superpose the alternatives 01 and 10 of data and spectator. The return test projects onto their equal superposition in the single-particle sector. Changing $j$ can similarly be balanced by a local spectator. These are diagnostic resources. The clean specification is a channel on arbitrary data, also when tested against a local reference. Restricting its promise to a particular charge sector of the data alone can invalidate this test.

Without a temporal path from $j$ to $i$, the local probability is unchanged. At least one of those probability errors is then at least $1/4$. So the dependency applies even to approximate devices that meet both interference tests uniformly within strictly less than $1/4$. A mere guarantee on the error of the answer label says much less.

### Exact depth on a tree

**For any tree and any output location, the minimum clean depth is $`2b_*-1`$.** The lower bound uses only the dependency just proved. Keep an abstract list at each vertex of the input sites that could have reached it. Lists start as singletons and both ends of every call take the union. The final lists must all be full. This classical problem is often called gossiping. Here is the argument for the present one-edge-per-call convention.

Let the first full list appear at a call on edge $uv$. Delete that edge, leaving sides $U,V$ rooted at $u,v$. Immediately before the call, $u$ must already have all of $U$. Any information about $U$ that reached $v$ previously had to pass through $u$ and remains on its list. Likewise $v$ has all of $V$. Neither list was full, so each side still lacks at least one input from the other side everywhere. Otherwise that input would already have crossed through the corresponding endpoint.

Let $h$ be the larger of the two rooted broadcast times inside these sides. Gathering the sides took at least $h$ prior rounds, by reversing their calls. After the call each side must still disseminate its newly arrived input from its root. That needs at least $h$ further rounds. Excursions through the single joining edge cannot speed a broadcast within either side. Finally $`1+h\ge b_*`$, because starting at $u$, informing $v$ first and broadcasting in the two sides is a valid schedule. The total is at least $`2h+1\ge2b_*-1`$.

For the matching upper bound take a fastest broadcast starting at a best vertex. Gather in reverse order, combine the final pair once and then undo all the earlier merges. The earliest broadcast edge is the last merge. It is the only edge of that original first round. Write the pointer on whichever endpoint lies on the desired output's side after that edge is cut. While undoing the remaining merges, move the pointer along the original broadcast path to the desired output. No extra edge calls are needed. This construction also gives an upper bound on a graph with cycles by using the timed spanning tree. The tree lower bound does not extend by deleting arbitrary edges of a cyclic graph.

For computing a rooted tree time, list the broadcast times $d_1\ge\cdots\ge d_m$ inside the child subtrees. The parent needs $\max_j(j+d_j)$ rounds, with indices starting at one and leaves taking zero. Each child has to be called, and interchanging neighbouring calls to put the slower subtree first cannot increase the finish time.

## 4. Circuit and memory accounting

Here is a constant-storage implementation. Give each vertex a two-bit active tag and two spare neutral bits. A tag is a set of possible orders represented by two bits. Initially zero, it receives 01 or 10 by controlled XOR from the local occupation at its first contact. At an ordinary merge with parent tag $a$, child tag $b$ and child spare $c$, apply

$$
(a,b,c)\longmapsto (c\mathbin{\mathrm{XOR}}(a\mathbin{\mathrm{AND}}b),b,a).
$$

This is invertible on all 64 input triples of the three two-bit registers. The child's spare is blank on its unique call into its parent. Therefore the new parent tag is the intersection. The old parent tag remains on the child's spare, without piling up memory at a high-degree hub.

At the last merge, XOR the intersection directly into a fresh two-bit answer register. The early version can stop here. In the clean version, invert the other merges in reverse order, including the local tag loads. A site that was loaded at the final merge can undo that load immediately after writing the answer. Transfer the answer by swaps with waiting blank pairs along the delivery route. The two local data controls, four active-tag bits, two spare bits at the child and four route bits at most use 12 wires in an edge operation. This counts a composite call as one round. Restricting the primitive gates further changes the constants.

Both versions use $n-1$ merges. The clean version adds $n-2$ inverse calls. A simple sufficient allocation is $4n+2$ neutral bits for early classification and $4n+2(1+\ell)$ for a clean record routed through $\ell$ edges after the last merge. No site needs more than six such bits. For 240 inputs and output at the merging endpoint this is 962 neutral bits. These storage counts are upper bounds. They exclude the physical scheduler and the later readers. The data themselves never supply an extra particle. The schedule, blanks and occupation-controlled gates are explicit resources.

The same timing handles both success rates of the two-copy protocol together. Give the four candidate ordered strings $(O,F),(F,O),(A,B),(B,A)$ one mask bit each, where $A$ is full signal and empty reference, and $B$ the reverse. Replace each two-bit mask and answer by four bits. The intersection procedure, clean reversal and routing are unchanged. At 240 sites the nearest two targets differ at 120 sites, so the one-bit and two-bit disturbances used above still yield failures. This extension is a paper construction. The script implements the two-order version.

## 5. One reversible register travelling without a trail

Now forbid distributed scratch. A pure neutral register of dimension $D$ visits each data spin once in a preset order. Each input controls a unitary on that register, possibly different at each step. It leaves the spin unchanged. All extra internal degrees of freedom count towards $D$. There is no intermediate measurement, fresh randomness carrying input information, or discarded memory. The final register is measured at one location. Local controls know which occupation is a mismatch.

**The exact minimum is $D=n+1$ for the ordered test, and $D=n$ for the unordered event.** Consider the $n+1$ masked words $0^i1^{n-i}$ for $0\le i\le n$. For $`i<j`$, delete the identical suffix after position $j$ and replace it by zeros in both words. This preserves the overlap of the final register states, since either suffix applies the same sequence of unitaries to both. The new words have $j-i$ and zero mismatches. The ordered answers differ, so their register states must be orthogonal. Thus the original $n+1$ states are pairwise orthogonal. For the unordered event discard the last word, leaving $n$ orthogonal states since $j-i$ can no longer be $n$.

A cyclic counter started at zero reaches these minima. Increment on mismatches. Modulo $n+1$, output residues 0 and $n$ identify both orders separately. Modulo $n$, residue 0 identifies their union. The latter by itself can preserve coherence between the two successful inputs. That is not enough for the ordered calibration rates without another dephasing mechanism.

At $n=240$ a register of 241 levels fits in eight neutral qubits. This is a memory count for a carrier that moves. If implemented by swaps at fixed sites, provide a blank eight-bit slot at each visited site and count the transport gates too. A connected graph admits a tour along a spanning tree with at most $2(n-1)$ edge traversals. On revisiting a site, the schedule simply skips its data interaction. Only the carrier contains input information. A reversible counter keeps the mismatch number even on failures. Copying just the two order flags to a fresh pointer and retracing the circuit erases the count, but uses a second pass.

For two copies of $m$ sites each the mismatch number is $h=m+N_1-N_2$, where $N_i$ counts occupied spins of copy $i$. There is an equivalent phase version. Prepare a uniform superposition of labels $j=0,\ldots,D-1$. On each mismatch apply the phase $e^{2\pi i j/D}$ to component $j$. The inverse discrete Fourier transform maps the final register to $h\bmod D$. Equivalently add a known offset $m$ and accumulate opposite signed phases controlled by the two copy counts. Only relative phases of a neutral memory are needed. Neither the moving register nor the basis conversion is supplied by particle conservation alone.

### A finite-error version

For uniform error at most $\epsilon\le1/2$ on basis inputs, any two of the preceding distinguishable words have final overlap magnitude at most $2\sqrt{\epsilon(1-\epsilon)}$. After replacing the suffix, group the first word's correct outcome against the rest. The two probabilities satisfy $p\ge1-\epsilon$ and $q\le\epsilon$. Cauchy–Schwarz applied separately to the effect and its complement bounds the overlap by $\sqrt{pq}+\sqrt{(1-p)(1-q)}$, largest at the nearest allowed endpoints.

Put $M=n+1$ or $n$ according to the task. The Gram matrix of the chosen register states has trace $M$, squared Frobenius norm at most $M+4M(M-1)\epsilon(1-\epsilon)$ and rank at most $D$. Cauchy–Schwarz on its eigenvalues yields

$$
 D\ge\frac{M}{1+4(M-1)\epsilon(1-\epsilon)} .
$$

At $\epsilon=0.0004$ the ordered test needs at least 175 directions. This is an example of a worst-case classification tolerance, distinct from a bound on the average error of an entire experiment. The moving model is a unitary read-once branching program. See [related work on quantum decision diagrams](https://arxiv.org/abs/1405.7849) for the importance of changing the acceptance rule and input promise.

## 6. What changes the answer?

* **A promise of total count.** If exactly $m$ excitations are guaranteed across the two copies, reading every bit of one copy is enough for basis classification. This can halve the number of inputs needed. Conversely, if one spin in each copy is missing from the output's past, exchanging their opposite occupations on $(O,F)$ produces a failure with the same total. Thus an early detector must reach a whole copy in this promised model. The usual two-copy test does not supply that promise.
* **Different access.** A global display, free communication or an externally postselected subensemble changes the locality problem. Random schedules require separate care for approximate lower bounds. The bounds here use a fixed schedule. A source restricted to a few known preparations need not be a detector for all strings.
* **The bank exchange.** On a graph containing the 60 corresponding reference edges, the exchange is one additional disjoint layer of number-preserving swaps. Elsewhere its routing needs a separate budget. If the graph isolates the two copies, an exchange is unavailable. Bringing the two later reader outcomes to the stored pointer is another communication problem.
* **Noise.** If each composite call deviates from its ideal channel by at most $\eta$ in worst-case output trace distance including any reference, the early detector error is at most $(n-1)\eta$ by telescoping and contractivity. For the clean construction the corresponding bound is $(2n-3)\eta$. These are sufficient budgets. They do not include preparing the input, the bank exchange, reader calibration or independence between trials.

The point for the larger programme is that an allowed projector, a localized answer and an undisturbed failure state are three different promises. A graph of permitted operations supplies calculable timing constraints before any claim that it describes physical space. The existence of that graph and of the necessary controls remains an assumption.

## Checks

Run **python -B local.py** with assertions enabled. The script uses only the standard library. It checks all 47 unlabelled trees of sizes two through eight against an independent search of the classical dependency schedules. The search keeps maximal matchings because extra contacts only increase reachability. Untouched sibling leaves are interchangeable. The reversible circuits are then checked on all basis inputs and output sites on these trees. At 240 sites it tests the three displayed graph families on both targets and all one-bit flips, checks every pair of copy counts, and verifies the Fourier residues numerically. These finite checks support the constructions. The general dimension arguments, interference witness and timing proofs are on paper. No new laboratory measurement is claimed.
