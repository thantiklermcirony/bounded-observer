# Finding the start without a shared clock

R521 asked who supplies the boundaries of a record. Here are two ways to obtain them with physical resources. The first allows overtaking. The second allows a receiver to enter a stream partway through a transmission. Neither requires a time reading or a particle name.

We assume a known group size $k\ge2$, countable two-state arrivals in modes with one qubit per occupied slot, and storage preserving the required spin sectors. Labels of individual particles within a group are unavailable. An allowed observation on a collected set is the spectral measurement of

```math
J^2=\frac{k(4-k)}4 I+\sum_{a<b}\mathrm{Swap}_{ab}
```

in units $\hbar=1$. This exchange observable is unchanged by a common rotation and by permuting the slots. Its measurement is a device assumption. Measuring all pair swaps successively would in general change the experiment. Space for distinct modes matters, since identical particles forced into one orbital can have restrictions on their allowed spins.

## A passive physical boundary

Conserve exactly $k$ signal carriers between two collectors. Initially Alice holds all of them. She prepares any permitted spin sector and empties her collector towards Bob. Bob's collector closes when full. It records the sector and releases the same carriers back to Alice. Alice can prepare the next group only when her collector is full again. The return is automatic for every outcome. Alice can discard the returned internal state and prepare anew.

Full occupancy at either end implies that both the other collector and the path are empty. Induction separates consecutive transmissions even with arbitrary internal permutations, overtaking and finite delays. A reset must finish before a collector can receive the next group, for example by interlocking reset with release. For $d$ known data groups the cost including the final return is $2kd$ one-way carrier traversals, $d$ sector readings and room for $k$ occupied slots at each end. A blind return latch and a fullness counter suffice for flow control.

For an unknown finite length choose two sectors $A,B$. Use $A$ for end and $B$ followed by any sector for a data item. The same accounting uses $2d+1$ groups. Termination now has a positive physical observation. Unbounded delays give no upper bound on elapsed time. Without a stop convention or an equivalent promise, any finite silence could be the prefix of a longer transmission.

The initially full collector supplies a start condition. A carrier lost in transit can stall the device permanently. An extra carrier can falsely close it. With the carriers stranded in two partly full collectors there is no start theorem. The resource doing the work is exclusive possession certified by conservation.

## Joining an unmarked stream

Now there is no collector handshake per group. Alice emits successive groups down a lossless line. Their order is preserved across groups, with arbitrary permutations inside each group. Bob sees individual arrivals and no group marker. He starts counting at an arbitrary arrival in a pilot stream, at an unknown residue modulo $k$. We supply order, finite local memory, and the ability to hold or discard arrivals. We assume the channel preserves the stated pilot law and the data sector, as happens for independent pilot preparations with collective rotations and permutations within groups. Arbitrary cutting across groups by the channel is excluded.

Let $P_h$ be the fully symmetric projector on $h$ slots. Each pilot independently has state $P_k/(k+1)$. One possible preparation projects $k$ maximally mixed qubits onto that sector, keeping successes. Success probability is $(k+1)/2^k$, so the cost below counts transmitted carriers separately from source preparation. The pilot has no preferred direction.

In one sweep Bob tests $k$ successive windows, each containing $k$ arrivals, discarding one extra arrival after each window. The starting positions advance by $k+1$, visiting every residue exactly once. Mark a residue impossible whenever its test fails full symmetry. Repeat sweeps until only one residue survives. The true residue survives every test.

### Exact false-pass law

A wrong window consists of $r$ old slots and $k-r$ fresh slots from the next pilot, with $`1\le r<k`$. Earlier outcomes can disturb the old fragment. Its conditional state is still supported on $P_r$ because the untouched fragment began there. The next fragment is independent with reduced state $P_{k-r}/(k-r+1)$. The partial trace of $P_k$ over the fresh slots is $(k+1)P_r/(r+1)$ by rotation invariance on the irreducible symmetric subspace and its trace. Conditional on every preceding history of positive probability, the chance of passing is therefore

$$
p_r=\frac{k+1}{(r+1)(k-r+1)}\le\frac{k+1}{2k}\le\frac34.
$$

This is why touching a pilot with two successive probes does not invalidate the calculation. The second fragment in each crossing test is always fresh. With $R$ the first sweep leaving one candidate, the chain rule for the fixed schedule gives

$$
\Pr(R>m)=1-\prod_{r=1}^{k-1}(1-p_r^m).
$$

For a uniform cost bound,

$$
\mathbb E R\le2+\sum_{r=1}^{k-1}\frac{p_r^2}{1-p_r}\le11.
$$

Indeed for $r\le k/2$ each summand is at most $9/[2r(r+1)]$, since $(k+1)^2/[(k-r)(k-r+1)]\le4+4/[k(k+2)]\le9/2$ for $k\ge 2$. Pair the two sides and telescope. Thus the mean acquisition cost is at most $11k(k+1)$ observed arrivals and $11k$ readings. Storage uses $k$ slots, a $k$-bit mask and modular counters. No unbounded sweep counter is needed.

For two slots there is a faster pilot. Prepare independent singlets and test for a singlet. The fresh half has state $I/2$ and the old half can be arbitrary, so the false pass probability is $1/4$. With the same sweep rule the mean is eight arrivals and $\Pr(R>m)=4^{-m}$.

### Passing from acquisition to data

* **One return event.** Alice keeps sending pilots. Once Bob has one candidate he discards at most $k-1$ further arrivals to reach the next true boundary, then returns a single ready signal. Alice finishes any partial pilot, emits a delimiter in a different sector and starts the data. Bob reads whole groups until he sees the delimiter. The method is exact with probability one under eventual delivery and continuing pilot supply. A finite bound on the acquisition work does not bound the number of surplus pilots before the ready signal takes effect. To bound those as well one needs flow control or a delay budget. For example a pull line can issue one arrival credit at a time, with a separate ready event before the next credit is served. Then at most one partial pilot remains at Alice. Credit and ready are additional physical resources.
* **Finite one-way release.** Guarantee at least $mk(k+1)+k-1$ pilot arrivals after Bob joins. Use at most $m$ sweeps, declare inconclusive if several candidates remain, then on success seek the delimiter. The inconclusive probability is the formula above. This needs a coarse join window, such as entry somewhere in the first group of a sufficiently long pilot. A known amount of pilot remaining exactly would reveal the phase by counting. A lower bound need not reveal it.

For a fixed budget Bob can save discards by performing all $m$ tests of a residue consecutively, then skipping one arrival before testing the next residue. The same conditional proof gives the same inconclusive probability with $mk^2+2(k-1)$ arrivals including final alignment. For singlet pilots $42$ arrivals suffice for an inconclusive probability below one in a million. This is a failure to decide, with zero false identifications under the model.

After the delimiter, the same in-band end convention as above works. Entry arbitrarily late into unrestricted data is a different problem.

## How much did the apparatus tell us?

1. Keep the count, release rule, route and carrier preparation costs visible to the receiver independent of the chosen data sector for equal length messages. The pilot and ready event occur before the payload. In a control replace every data group by the same state. All message dependence then vanishes. A shutter operated differently for each letter would defeat this control. Returning the original carriers can echo information to Alice and is no secrecy guarantee.
2. Independence of the pilot groups matters. If all pilots are copies of the same polarized product, every offset passes full symmetry forever. Even randomizing that common direction once gives the correct single-group density while hiding the phase perfectly.
3. For the independent symmetric pilots no finite sample can *guarantee* exact phase identification. For $n$ arrivals at any offset the state is a tensor product of normalized symmetric projectors on the group fragments. Every such state dominates $(k+1)^{-\lceil(n+k-1)/k\rceil}P_n$. This common positive part is present under every phase. A zero-error procedure limited to $n$ arrivals must sometimes abstain. This argument is specific to these pilots.
4. Dropping both the causal separation and the order promise permits an adversary to permute two whole groups. The ordered words $AB$ and $BA$ can give exactly the same received state with randomized group order and identical delivery metadata. Even the distinction between two singlets and two triplets can fail for particular unmarked four-carrier preparations. The two singlets on slots $(1,2),(3,4)$ have overlap of magnitude $1/2$ with the product of triplets $|00\rangle_{13}|11\rangle_{24}$. A perfect decoder for those alternatives would have to distinguish nonorthogonal states. These examples concern reconstructing a particular grouping or ordered word. They allow coarser functions of the entire batch to survive.

The passive collector replaces an agreed clock by conservation and a reset. The stream instead uses order and a statistically identifiable change in the state. Neither gives a dynamics that builds such devices. [Exact arithmetic checks](arrival.py) and [their output](arrival.txt) verify the crossing formula and the finite costs.
