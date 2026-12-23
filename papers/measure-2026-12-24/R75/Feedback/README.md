# Why a reliable clock can miss perfect arrival

**R75 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [Coupled model](../Geometry/README.md) · [Receiver](../Geometry/Receiver.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Feedback.lean) · [Compiler](Lean-log.txt)

The unperturbed R74 processing clock could reach its final position with certainty. In the [coupled model](../Geometry/README.md) time evolution changes the momenta on the links. Their kinetic price changes the subsequent evolution. This changes what the clock can accomplish, even with a perfectly tuned device.

**Theorem.** With 36 clock slopes on the 64-site ring, the prescribed two-sign flux spectrum, nonzero coupling and the stated exchange amplitudes, no initial flux pattern satisfying the periodic scale law permits perfect transfer from the initial to the final cut at any time. Yet a particular balanced arrangement admits a report with total failure below $5.4\cdot10^{-6}$ at a specified time under the calibrated meter assumptions.

The proof uses the difference in the first few operations accessible from the two ends. It requires no diagonalization of a nine-billion-dimensional system.

## 1. What perfect arrival would imply

Use the gate-free basis from [Geometry](../Geometry/README.md). Let $a$ and $b$ denote the initial and final basis vectors, the slope words with all down signs on the left and all up signs on the left respectively. In each conserved flux sector the Hamiltonian up to a constant is

```math
H=A+V,\qquad A=\sum_{j=1}^{35}\gamma\sqrt{j(36-j)}\, X_j,\qquad
V(x)=\nu\sum_{i=-32}^{31}n_i Z_i(x).
```

Here $X_j$ exchanges unlike neighboring slopes, $n_i=\pm1$ with $\sum n_i=0$, $Z_i=d_{i+1}-d_i$, and both $\gamma$ and $\nu$ are positive. We use $i$ as shorthand for the edge starting at that physical site. $A$ is entrywise nonnegative, connects opposite rank parity, and is invariant under reversing all slope signs, which exchanges $a$ with $b$.

If $e^{-itH} a$ is $b$ up to phase, the expectations of every polynomial in $H$ must agree at the two ends. This follows by commutation with the time evolution. Different endpoint values of $V$ thus suffice to exclude perfect arrival. Otherwise subtract the common value from $H$. We continue to call the diagonal remainder $V$.

Suppose $V$ vanishes at every word within $k$ moves of $a$, and the first nonzero value near $b$ is at distance $k$. Then
$$
H^{k+1}a=A^{k+1}a,\qquad H^{k+1}b=A^{k+1}b+VA^k b .
$$
The last term is nonzero. At a witness word all shortest paths in $A^kb$ have positive products. The two terms on the right have opposite parity, hence are orthogonal. The two free norms agree by sign reversal. The expectations of $H^{2k+2}$ therefore differ by $`\|VA^kb\|^2>0`$. This remains true for either sign of the perturbation.

[Lean](Feedback.lean) proves **freeUntil**, **equalMoment** and **noTransfer** for an abstract evolution with these agreement and norm hypotheses. The next calculation establishes those hypotheses in our graph.

## 2. The starting and finishing ends

The raw height at position $i$ is $2K-(18+i)$, with $K$ the number of ones in the first $18+i$ slots. From the initial word reaching that count requires at least $K(K-i)$ exchanges. To attain the minimum, place the $K$ needed ones at the rightmost sites of the prefix. Their first $K$ starting positions are $19,\ldots,18+K$ and each has to move $K-i$ places to the left. Ones cannot pass one another in this representation.

Only sites $-16,\ldots,16$ can advance the actual data. To change the first height there requires at least $2+(i\bmod2)$. Consequently the minimum number of moves is at least $(20^2-i^2)/4\ge36$. The bound is attained at $|i|=16$. Thus $V$ is constant on the initial ball through radius 35.

From the final word lower the central peak by two, then the new peak next to it on a chosen side, and continue. Lowering site $i$ this way takes $|i|+1$ moves for $|i|\le16$. The last step changes $V$ by
$$
2\nu(n_i-n_{i-1}).
$$
If $V$ is constant through radius 17 about the final word, the 33 steps require
$$
n_{-17}=n_{-16}=\ldots=n_{16}.
$$
These are **34 equal signs**, but the ring has only 32 signs of either kind. Thus some first difference occurs at $k\le17$ and section 1 applies. The argument excludes every one of $\binom{64}{32}=1,832,624,140,942,590,534$ balanced sectors. Coherent superpositions do not evade the result for the final-cut probability, since the sector labels are orthogonal and conserved.

The proof uses the original lower clamping of this clock, its reversible local prices, its endpoints and the two-sign spectrum. A different scheduler need not have the unequal neighborhoods. It does not imply that physical records in general must be unreliable.

## 3. A controlled regime

Take

```math
n_i=\begin{cases}
+1& -17\le i\le16,\ i\ne-1,0,\\
-1&\text{otherwise}.
\end{cases}
```

Its complete reversal also works for the following bounds. The 30 fixed outer edges have alternating signs with zero sum. Hence the dynamic potential for the displayed pattern is $-2\nu(Z_{-1}+Z_0)$ of norm $4\nu$. It vanishes at both endpoints.

Use $B=1/1024$, $\nu=10^{-8}$, and $18\gamma=B/2-5\nu/4$. This spends the controller's half of the base on a single clock, its exchanges and link momenta. The unperturbed $A$ has exact transfer at $T=\pi/(2\gamma)<58000$ by the [rank calculation](../../R74/Walk/README.md). Integrating the derivative of $e^{-i(T-t)H}e^{-itA}$ yields

```math
\|(e^{-iTH}-e^{-iTA})a\|\le T\|V\|\le4\nu T.
```

Project away from $b$ and square. The missing probability is at most $(4\nu T)^2$. On arrival the data are the exact completed circuit in this sector. [The receiver bound](../Geometry/Receiver.md) contributes at most $1.70\cdot10^{-18}$ conditional error. Counting every missing event as a failure gives
$$
\Pr(\text{missing, invalid or wrong at }T)
\le (4\nu T)^2+2\cdot10^{-18}<5.4\cdot10^{-6}.
$$
This concerns a single query at the specified processing time. Continuous monitoring and repeated requests would require a different calculation. The parameter $\tau$ is in the units of this model. There is no asserted conversion to laboratory seconds.

## 4. A small but strictly positive all-time floor

Work in units of $\gamma$, with $m=18$ and $v=4\nu/\gamma$. The perturbation first differs at distance two from $b$. The central lowering has amplitude $m$ and either subsequent side lowering has amplitude $\sqrt{m^2-1}$. Each of the two words has a unique shortest path and perturbation magnitude $v$. The sixth moment gap is therefore
$$
\Delta_6=2v^2m^2(m^2-1).
$$

For any time put $u=e^{-itH}a$ and choose the phase of $b$ to minimize $`d=\|u-b\|`$. In this paragraph the generator and time use reciprocal units. Subtract the two sixth moments and use Cauchy–Schwarz to obtain

```math
\Delta_6\le d(\|H^6a\|+\|H^6b\|).
```

Since $A$ is nonnegative and $|V|\le vI$ entrywise in these units, each of these two norms is at most $`L=\|(A+vI)^6 a\|`$ by termwise comparison and reflection. In the unnormalized ladder basis $U^j a$ of [Walk](../../R74/Walk/README.md), the upward coefficient is one and the downward coefficient is $j(m^2-j+1)$. The squared basis norms start at one and multiply by that same factor. Thus $L^2$ is computable with rational arithmetic in seven entries.

The probability of missing the final word is $1-|\langle b,u\rangle|^2\ge d^2/2$. It is at least $\Delta_6^2/(8L^2)>2.22\cdot10^{-21}$ for this pattern at every time. The interval between this small lower bound and the upper bound at $T$ is wide. The floor concerns missing a particular final cut. It does not imply an incorrect field label on successful arrival.

## 5. An escape and checks

Relax the common magnitude of $n_i$ on the exterior by extending the momentum spectrum to include $\pm5/2$. Put $+1$ on the entire inner set of 34, $-1$ on 26 outer edges and $-2$ on four outer edges in adjacent pairs. The signs now sum to zero with their magnitudes included. The signed kinetic correction on each link is

```math
\nu\{n_i+(n_i^2-1)Z_i\}.
```

The additional term is static on the exterior, and its sum vanishes for the adjacent pairs. The interior kinetic sum is constant since all inner coefficients agree and the endpoint heights at $-17,17$ are equal. The clock therefore recovers exact free transfer up to a common phase. This spends extra energy on the exterior and changes the allowed spectrum. It shows how much the obstruction owes to a physical restriction rather than just the presence of a clock.

[The check](check.py) verifies the prefix minimum, the independent 33-row certificate, the count and the two rational bounds. It also evolves two smaller analogous clocks with feedback and verifies the sixth moment directly. These small runs do not estimate the full-size failure probability. The proof above is what supplies the full-size bounds.
