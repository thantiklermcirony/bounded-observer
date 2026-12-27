[Reading edition](../README.md) · [R304 overview](../R304.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R304/Absorb.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R304/index.html)

# Can the reader return every packet empty?

Daniel John Murray · R304 · 27 December 2026 UTC

[Guide](README.md) · [Integer checks](../../../papers/relay-2026-12-28/Inside-R304/absorb.py) · [Results](../../../papers/relay-2026-12-28/Inside-R304/absorb.txt) · [Source and survival bound](Inputs.md)

For the specified eight-site source, a coherent reader can unload each arriving packet into a fixed register of **3,257 states**, always returning the packet empty. No transcript of measurement outcomes is needed. With a prescribed sequence of controls this works at every horizon. It preserves the entire light state, including correlations with the remaining body and any reference.

The control qualification is essential. A fixed reversible reader, even one repeating a program every eight beats, needs **at least 70 additional states per full cycle after a constant allowance** if it must keep emptying the packets. A finite register cannot perform that task indefinitely. Both results concern one-way collection. Nothing is sent back into the source except the stipulated empty slot.

## 1. Exact capacity with scheduled controls

Start with an arbitrary state on the 70 four-occupied configurations. At each beat the body evolves as in R303, releases the next site in cyclic order $0,\ldots,7$ and receives an empty replacement. For each binary prefix $v$ let $K_v$ be its unnormalized amplitude map from the initial 70 states to the residual body. After $s$ beats the joint isometry is

$$
 \sum_{|v|=s}|v\rangle K_v .
$$

At a fixed emitted weight $j$, the rank of the average light state from the uniform input is exactly the dimension of the span of those $K_v$. Indeed its matrix entries are $\mathrm{Tr}(K_v K_u^\dagger)/70$. Different $j$ give orthogonal body weights. This support contains the light from every input.

The residual weight is $4-j$, and the last replaced site is empty. Write $d_w=\binom7w$. Split the prefixes according to the **first** emission bit. The first empty map and the first occupied map each have rank 35, with orthogonal input supports. Together they are one unitary followed by a splitting into two orthogonal sets of rows. Every later map factors through that same first map on its side, regardless of where any subsequent emission occurs.

| Emitted weight | First bit 0 | First bit 1 | Total bound |
|---|---:|---:|---:|
| 0 | 1 | 0 | 1 |
| 1 | $35\cdot35$ | 1 | 1,226 |
| 2 | $35\cdot21$ | $35\cdot21$ | 1,470 |
| 3 | $35\cdot7$ | $35\cdot7$ | 490 |
| 4 | $35\cdot1$ | $35\cdot1$ | 70 |

For one emission with first bit 1, the rest must be all zeros. This is why the general 4,481-state bound in R303 can be reduced. The present sum is 3,257, below twelve qubits of capacity if the charge sectors are encoded logically.

**Implementation.** Allocate the indicated memory sizes by emitted weight. Initially use the weight-zero state. After every arrival, the new support is contained in the old support tensored with the packet. Rotate the new support onto memory states tensored with the empty packet. This is an isometry on that support and extends to a unitary separately at each total weight. It needs the indicated memory charge multiplicities if the gate must conserve bare charge. To compute the next rotation, append the two new body maps to the current list of amplitude matrices and orthogonalize their vectorizations within each weight. This uses no growing list of observed histories. The rotations can depend on the beat number and the law. Their generation and precision are not priced by the storage bound.

**Necessity for exact unloading.** Purify the uniform input into an untouched reference. The light support rank is the Schmidt rank across the light versus body and reference. Returning every packet exactly empty by unitaries with a pure starting memory and no other stores forces that rank into memory. Section 3 proves that all five bounds hold with equality from beat 16,913 onward. Thus the scheduled capacity is sharp for long streams. Exact ranks count arbitrarily small nonzero amplitudes. The result is not a lower bound for a particular approximate measurement, a classical transcript or a reader allowed to discard quantum information.

## 2. How accurately does the register receive a quantum state?

Let $E_s$ be the effect on the input for the body still having positive weight. Write $`e=\|E_s\|`$. The memory block with four emissions has amplitude $W\sqrt{I-E_s}$ with a known isometry $W$ by polar decomposition, extending on a kernel if needed. Align this block with the logical input. Keep the remaining weights as orthogonal failure sectors. Tracing the body removes all coherence between success and failure. No measurement of which of the 70 inputs arrived is required.

**The worst trace distance from ideal coherent transfer, even with a reference, equals $e$** for this decoding with a retained failure sector. For a pure input including a reference put $b=\langle E_s\rangle$ and $A=\sqrt{I-E_s}$, suppressing the identity on the reference. The failure block contributes $b$ to the trace norm. The difference within the success block is a difference of two rank-one operators, giving total distance

$$
 \frac{b+\sqrt{b^2+4\mathrm{Var}(A)}}{2}.
$$

On $0\le x\le e$ one has $(\sqrt{1-x}-\sqrt{1-e})^2\le e(e-x)$ by rationalizing the difference. Hence the variance is at most $e(e-b)$ and the distance at most $e$. Convexity covers mixed inputs and a top eigenvector attains equality.

R303 gives $e\le0.112(0.12)^{k-1}$ after $192k$ beats, hence at most $0.000193536$ after 768. It also proves a common positive empty-light probability at every finite time. One-way collection alone cannot deliver an exact label by a deterministic finite deadline.

## 3. Why every available direction is eventually needed

Count eight-beat cycles starting just after port zero, so the next ports are $1,2,\ldots,7,0$. In the space of weight $w$ with port zero empty define

* $A_w$ as the map for no emissions in one cycle, of size $d_w$, with $A_0=1$,
* $B_w$ as the map for emission only on the first beat of the cycle, from size $d_w$ to $d_{w-1}$.

For this device the [integer replay](../../../papers/relay-2026-12-28/Inside-R304/absorb.py) certifies that all $A_w$ have simple nonzero spectra. For each adjacent pair of weights the $d_w d_{w-1}$ ratios of eigenvalues of $A_w$ to eigenvalues of $A_{w-1}$ are distinct. In the corresponding bases of right eigenvectors every entry of $B_w$ is nonzero.

Put $m=d_wd_{w-1}$. A single emission in a run of $m$ cycles gives, among other possibilities, the $m$ maps

```math
 A_{w-1}^{m-1-i} B_w A_w^i,\qquad 0\le i<m .
```

In those bases each entry is a nonzero fixed number times its eigenvalue ratio to power $i$. The Vandermonde determinant shows that the maps span **all** rectangular matrices of that size. Concatenating stages gives the entire space between the first and last weights, since rectangular matrix units multiply through any fixed intermediate index. Pad shorter runs with invertible empty cycles. Extra partial cycles preserve the span too, since each square one-beat empty map in an invertible cycle must itself be invertible.

The largest total is $1225+735+147+7=2114$ cycles. Including the first beat gives 16,913 beats. This proves the table for every column with one or more remaining emissions. The two no-further-emission cases each give one nonzero map. The two first-bit spans add directly by their orthogonal initial supports. The stated time is sufficient, with no claim of being earliest.

### Certificate without taking powers to 2,114 cycles

The replay uses [R303's beat](Inputs.md) with operator error below $2\cdot10^{-21}$, and integer complex products floored componentwise on scale $10^{30}$. Each flooring has norm cost below $10^{-28}$ for sizes through 70. Restrictions to rows and columns do not increase norm. Eight factors of norm at most one before rounding give error below $2\cdot10^{-20}$ for each cycle map.

Floating eigenvectors only propose a coordinate matrix $V$. The program refines and checks integer-grid matrices $V,W$ satisfying $`\|V\|_F<7`$, $`\|W\|_F<200`$, $`\|WV-I\|<2\cdot10^{-24}`$ including rounding. Hence $`\|V^{-1}\|<201`$ and $`\|W-V^{-1}\|<5\cdot10^{-22}`$. For each $A_w$ the computed transformed matrix has off-diagonal Frobenius norm below $10^{-18}$. Write $D_w$ for its diagonal. For $B_w$ write $Y_w$ for the computed rectangular transform. The true $V^{-1} A_w V$ and $V_{\rm lower}^{-1}B_w V$ are respectively within $4\cdot10^{-17}$ of $D_w,Y_w$. Indeed the principal error is at most $201\cdot7\cdot2\cdot10^{-20}$, with the inverse error, product roundings and off-diagonal allowance still inside the bound.

The diagonal moduli exceed $10^{-10}$ and distinct entries are separated by more than $5\cdot10^{-7}$. The resolvent bound for a diagonal matrix puts every eigenvalue in a disk of radius $4\cdot10^{-17}$ about one entry. Continuously turning on the perturbation gives one eigenvalue per disjoint disk. To compare two ratios the script cross-multiplies their proposed entries. The two products differ by more than $10^{-3}$ times the larger modulus, while each factor has relative error below $4\cdot10^{-7}$. Thus the ratios remain distinct.

For each eigenvector in these coordinates set its matching coordinate to one. Solving on the other coordinates bounds their norm by $4\cdot10^{-17}/(5\cdot10^{-7}-8\cdot10^{-17})<10^{-10}$. The further matrix change of basis differs from identity by less than $6\cdot10^{-10}$ in Frobenius norm. Each $Y_w$ has norm below 20 and every entry has modulus above $10^{-7}$. The two further basis changes together with the transform error cost less than $3\cdot10^{-8}$ in norm. This proves the required nonvanishing without resolving extremely small late probabilities.

## 4. The cost of a fixed reversible reader

Now require a single fixed reader action or an eight-beat periodic one, with all changing internal controls counted in its memory. Each outgoing slot must be returned in the same pure empty state at every beat. No discarded systems, measurements, feedback to the body or external timer with a longer period are allowed. The slot can then be reused in a closed joint unitary cycle $U$. Exact unloading for each of the 70 basis states implies it for superpositions by linearity. For an independent mixed reader seed the condition holds separately on every positive-weight eigenvector by positivity, so choose one pure seed $m$. Let $J$ insert this initial reader and blank alongside the body input. After $N$ complete cycles of exact unloading,

$$
\boxed{\dim(\text{reader})\ \ge\ 70\max(0,N-47).}
$$

Take $F$ to be the weight-four body's no-emission amplitude for a cycle beginning at port zero, now on the original 70 states. The final integer check gives $`\|F^\dagger F\|_F<0.12`$ up to less than $10^{-18}$ error, hence $`\|F\|<0.35`$. Let $C$ be the reader's compressed amplitude on eight empty inputs and eight empty returns. It is a contraction. For $k\le N$,

```math
 J^\dagger U^k J = F^k\,\langle m| C^k |m\rangle
```

with $m$ the initial memory. Returning to weight four requires no emission at all. On this component the reader sees only empty inputs. To justify compression at intermediate beats, the actual returned slot is always blank, so its blank projection can be inserted after each beat before expanding paths.

The Gram matrix of the maps $U^iJ$ is therefore a compression of the block matrix with upper blocks $T^{j-i}$, $T=F\otimes C$, and adjoint lower blocks. This matrix is bounded below by $(1-0.35)/(1+0.35)=13/27$ times identity. Indeed for a finite list $x_i$ set $z_i=x_i+Tz_{i+1}$ with zero terminal value. Its quadratic form is $`\sum_i(\|z_i\|^2-\|Tz_{i+1}\|^2)`$, and the list norm of $x$ is at most $`(1+\|T\|)`$ times that of $z$.

Retain only $48\le i\le N$ and project the body onto vacuum. The discarded Gram contribution has norm bounded by the sum of the squared operator norms of the discarded maps, by Cauchy–Schwarz. These are precisely the worst nonempty probabilities. The body is unaffected by one-way reading. Nonempty probability cannot rise between complete 192-beat blocks, so the discarded cost is at most

$$
24\sum_{k=2}^\infty 0.112(0.12)^{k-1}
=24\cdot0.112\cdot0.12/0.88<13/27 .
$$

The projected Gram matrix remains positive definite. Its $70(N-47)$ independent vectors now have the same vacuum body and empty slot and therefore live in the reader. With conserved total charge and a definite initial reader charge they even lie in a single reader charge sector. At 768 beats the bound is already 3,430 states. This bound is on exact repeated unloading, regardless of the later decoding accuracy. A scheduled sequence avoids the argument because different start times need not have the same future action.
