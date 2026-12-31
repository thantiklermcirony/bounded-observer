# Attaining the local cost and evading it with all pairs

**Daniel John Murray · Bounded Observer R456 · 30 December 2026 · Written construction for review**

[Main theorem](Main.md) · [Earlier stream construction](../Draft-R455/Stream.md) · [Local gates](Operate.md) · [Finite counts](build.py) · [Results](build.txt)

Assume $a\ne0$ and a fixed finite alphabet as in Main. We first specify the free storage Hamiltonian and the reversible map. All its states count. The construction can use one fixed unitary per incoming port as in R455. A separate [implementation](Operate.md) uses a schedule of spatially bounded gates.

## 1 · The information to retain

Shift the port energies so the minimum is zero. Write $u_j=1/d$, $v=p-u$, and $a=e\cdot v$. Divide the inputs into blocks of $b=\lceil\sqrt N\rceil$ and round the horizon up as in R455. In the proof of [Stream, section 3](../Draft-R455/Stream.md) include in the typical sets the condition that **every** letter count is within $b^{3/4}$ of its corresponding expected value. This adds at most a fixed multiple of $\exp(-2\sqrt b)$ to the discarded probability. Exclude letters of zero target probability from the rounded output.

The reversible correspondence sends uniform words $x$ to pairs $(y,z)$, an approximate target word and an index among its copies. All indices fit in
$$
 \log R_b\le bD+O(b^{3/4})
$$
nats by conditioning and integer rounding. The count vector $n(y)-n(x)$ is $bv+O(b^{3/4})$ componentwise for typical inputs. We will retain $z$ **inside the energy sector reached at the end**, supplemented by zero-energy cells. This is what allows simultaneous attainment.

## 2 · Choose a finite set of cell energies

Use storage cells of $Q$ states. Set $Q=q$ for individual sites or $Q=q^2$ for disjoint nearest-neighbour pairs of $q$-state sites. In each cell single out one product basis state. The energy term is a constant times its rank-one projector. A constant shift is immaterial and a negative coefficient is allowed.

Choose a large fixed positive integer $K$. Round each component of $Kv$ randomly to its neighbouring integers preserving its mean. This defines a finite list of integer vectors $r$ with weights $\lambda_r>0$ summing to one and
$$
 \sum_r\lambda_r r=K v,\qquad |r_j-Kv_j|\le1 .
$$
No random draw is needed during operation. Choose $K$ so that $K|a|>\sum_j|e_j|$, and

```math
 \frac{Q\log Q}{K(Q-1)}<D .
```

Thus every coefficient $g_r=e\cdot r$ has the sign of $a$. All coefficients are fixed as $N$ grows, even for incommensurate port levels. The second condition leaves room for zero-energy storage.

## 3 · A shell at the mean

Per conversion use $Q l_r$ cells of type $r$ where
$$
 l_r=\left\lfloor\frac{b\lambda_r}{K(Q-1)}\right\rfloor .
$$
Launch them all in the singled-out state of energy $g_r$. Finish with exactly $l_r$ singled-out cells of that type. The final energy equals the normalized trace for the group. The released energy is $e\cdot R$ where
$$
 R=\sum_r (Q-1)l_r r=bv+O(1).
$$
The whole free width of the active part is
$$
 \sum_r Ql_r |g_r|=\frac Q{Q-1}|e\cdot R|
 = b\frac Q{Q-1}|a|+O(1).
$$
When $a>0$ this is also the starting energy above the ground. For $a<0$ the active part starts at its ground.

The final sector contains
$$
 M_r=\binom{Ql_r}{l_r}(Q-1)^{(Q-1)l_r}
 \ \ge\ Q^{Ql_r}/(Ql_r+1)
$$
words, since this is a most frequent count among the $Ql_r+1$ possibilities in the uniform distribution. The logarithm of the full active dimension is below $bD$, and the loss from using one sector is only $O(\log b)$ across all types. Add zero-energy qubits so that the combined sector has room for $R_b$ ranks. For example increase the full memory to $bD+b^{9/10}$ nats, up to integer rounding. Then the rank fits for large $b$. Map it injectively to the selected sector and the auxiliary labels.

## 4 · Exact conservation instead of rounded energy

Provide a separate reserve of two-state cells with gaps $e_j$, initially half occupied for each $j$. For the conversion the required additional discharge vector is
$$
 n(y)-n(x)-R.
$$
Its entries are signed integers of order at most $b^{3/4}$ on typical inputs. A bank of twice a sufficiently large rounded bound per letter suffices. Discharge negative counts by adding occupations. This exactly matches real energies without a rationality assumption. These reserves add $O(b^{3/4})$ log dimension and width per block. They can be prepared in known energy eigenstates.

Together the map sends each typical input and its prescribed fresh storage to the assigned output and the rank label with the adjusted reserves. Recoverability of $x$ from $(y,z)$ gives an injection. Complete within each energy eigenspace by a permutation. The atypical part can fail. Its probability and the rounding error summed over the blocks tend to zero as in R455.

## 5 · Sequential release

Prepare the first target block with an untouched purification carrying complementary energy. Swap port letters into the outgoing buffer one by one. At each completed block except the last, convert the filled buffer using its fresh cells and reserves. A zero-energy cyclic counter selects the step, so the entire operation can be one fixed energy-preserving unitary per encounter. A $d$-level letter can be encoded by one occupied bit among $d$ qubits of respective gaps $e_j$. Complementary copy levels work the same way. Include every unused state. The initial buffer, copy, counter and their energy scales contribute $o(N)$ log dimension and width. The source launch is pure and stationary. For a pure launch ergotropy equals energy above the ground.

These facts establish the three claims together,

```math
 \frac{\log m}{N}\to D,\qquad
 \frac wN\to\frac Q{Q-1}|a|,\qquad
 \frac{\mathcal E_B}N\to\frac Q{Q-1}[a]_+ .
```

The extra cells have bounded gaps and each site lies in at most one nonconstant source term. All contact norms are bounded. The energy ceiling is chosen with the law and alphabet. A prescribed ceiling can obstruct the construction. [Cells](Cells.md) treats that question.

## 6 · Keep bounded contacts and change the graph

Use the same finite vector list with $K$ sufficiently large. Now take even $n_r=2\lfloor b\lambda_r/(2K)\rfloor$ and give $n_r$ qubits of each type the collective term
$$
 H_r=\frac{g_r}{n_r}\left(\sum_{i=1}^{n_r}Z_i\right)^2
$$
omitting empty groups. It expands into an identity and two-site terms. Start aligned and finish in the balanced sector. The released vector is $R=\sum_r n_r r=bv+O(1)$. The balance sector has dimension at least $2^{n_r}/(n_r+1)$. Use the same rank allocation, reserves and buffer. The whole active width is $|e\cdot R|$ because all coefficients share a sign. The contact of one spin is $2|g_r|(n_r-1)/n_r$, at most $2|g_r|$. Every term uses at most two sites.

This family attains the unrestricted R455 rates $`D,|a|,[a]_+`$ with bounded site sizes, bounded site contacts and pair energies. Its growing cliques violate the bounded-colour premise. The result distinguishes the role of the graph from a maximum speed at a single port. It does not show that all highly connected graphs suffice.
