[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R137/Law/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# From reactions to relative energy

**Daniel John Murray · R137 · Mechanics in one direction**

[Seven-state classification](../Rank/README.md) · [Lean](../../../../papers/signal-2026-12-25/Inside-R137/Law/Law.lean) · [Reports](../../../../papers/signal-2026-12-25/Inside-R137/Law/Law-log.txt) · [Overlap calculations](../../../../papers/signal-2026-12-25/Inside-R137/Law/check.py) · [Replay](../../../../papers/signal-2026-12-25/Inside-R137/Law/check.txt)

## A single reaction pattern

For the upper case the same parent $B$ can become three pairs $A+x,C+w,z+y$. The two outer parents split as $A=x+y$ and $C=z+w$. Subtract the equations for any conserved additive reading. They give $z=2x$ and $y=2w$. The lower case gives exactly the same endpoint readings. Only the value of $B$ changes, by a factor of two.

Suppose we can use $C$ as the first outer parent of the next comparison. Its two children must be identified again, including their preparation and any conserved offsets. Write $R_i,L_i$ for the two labels of the $`i`$th outer parent $A_i$, with the convention that this edge doubles $R$. On one edge take $x=R_i,y=L_i,z=R_{i+1},w=L_{i+1}$. For every additive conserved reading $q$,

$$
q(R_{i+1})=2q(R_i),\qquad q(L_{i+1})=q(L_i)/2,\qquad
q(A_i)=q(R_i)+q(L_i).
$$

The two directions here are inferred from the equations. A physical identification with spatial beams requires more. If the next cell doubles $L$ instead, the two steps return the original profiles. **Law.fold** proves that cancellation. States with hidden differences could remain. A chain of genuinely new profiles therefore has consistent orientation. Overlap means the same whole reaction is admitted wherever reused. Different specimens giving similar-looking lines are insufficient.

## A statement about two observers

Call a positive additive reader balanced at station $i$ if it reads $R_i,L_i$ equally. No scale comparison between readers is needed. From the recurrence, for any such reader,

$$
\frac{q_i(A_j)}{q_i(A_i)}=\frac{2^{j-i}+2^{i-j}}{2}.
$$

A reader balanced at $j$ gets the identical ratio on exchanging the two stations. **Law.twoReaders** proves the cross-multiplied identities. This equality of normalized readings follows without a common physical clock or a preassigned conversion matrix. Existence of those readers in moving laboratories remains a physical hypothesis. The reaction table implies which assignments would be consistent.

For an observer balanced at zero set $M=E(A_0)>0$. Suppose an independent signed additive comparison $P$ can be calibrated on that pair as $P(R_0)=M/2$, $P(L_0)=-M/2$. Algebraically such a solution exists. Only measurement can make it a momentum. Then

```math
\binom{E_{i+1}}{P_{i+1}}=\frac14
\begin{pmatrix}5&3\\3&5\end{pmatrix}\binom{E_i}{P_i},\qquad
E_i^2-P_i^2=M^2,\qquad E_i\ge M.
```

In physical beam units $P$ would represent $cp$. Both the linear action and the minimum on the observed outer sequence are conclusions here. Subtracting $M$ gives the corresponding affine change on kinetic costs. This supplies **one concrete way** to satisfy the affine input to R136. The transition $A_i+x\to B\to A_{i+1}+w$ uses different packets at different rungs. It does not prove that an identical external motor push implements the map or that a moving laboratory must reproduce all reaction rows.

**Law.fromReactions** verifies the high-centre implication on any finite chain. For a lower centre **Law.lowToHigh** uses twice its measured charge as the corresponding algebraic high value. The endpoint law is unchanged. For the high centre $E_B^2-P_B^2=2M^2$. For the low centre this equals $M^2/2$. These are constrained by the specified pattern. They give no mass predictions for particles whose reaction pattern has not been identified.

## A measurement on three stations

| Relative energy in local rest units | Station 0 | Station 1 | Station 2 |
|---|---:|---:|---:|
| Reader 0 | 1 | 5/4 | 17/8 |
| Reader 1 | 5/4 | 1 | 5/4 |
| Reader 2 | 17/8 | 5/4 | 1 |

Subtract 1 to compare kinetic costs. Each neighbouring cost is $1/4$. The end-to-end cost is $9/8$, **4.5 times** either neighbour. If kinetic cost were a squared Euclidean distance, the triangle inequality on square roots would cap the ratio at 4 in any dimension. The discrepancy is about representing costs by distances. Local Euclidean measurements still have ordinary uses. In particular the log of the packet ratio is additive along this line.

The ratio is also the standard relativistic result for successive collinear boosts of rapidity $\log 2$. The distinguishing demand on this proposal is to infer the ratio from a separately verified reaction list, with no velocity or dispersion put into the cost measurement. A test could identify the reactions and calibrate stations 0 and 1, then independently measure the work or energy ratio for station 2. A measurement inferred from the target formula would be circular.

## Where the proof can fail

* **Count the support.** In the upper roster put $x=2,y=2,w=1,z=5,A=4,C=6,B=7$. The missing unit in $B=A+x$ is exactly what an external supply could contribute. All balances hold with that extra input. The ratio $C/A$ becomes 1.5. Each of the five rows is individually essential to fix the two-dimensional solution space.
* **Repeat existing checks on fresh preparations.** If the five equalities each miss by at most $\epsilon$ in a given scalar, the two doubling defects are at most $3\epsilon$ by **Law.stability**. Over $n$ steps the expanding error can reach $3(2^n-1)\epsilon$. Small local discrepancies require propagation before any global claim.
* **Seek extra channels.** If the upper and lower centres $H,U$ both occur on the same daughters, they must satisfy $H=2U$ in every additive record. To see what can be withheld, let $r,s,t,g,h,m$ be residuals (parent minus daughters) on $A=x+y,C=z+w,H=z+y,H=A+x,H=C+w,U=x+w$. The remaining two residuals on $A=U+w,C=U+x$ must equal $r+s+h-t-m$ and $r+s+g-t-m$ respectively. The script verifies these identities on a basis. They bound a possible mismatch. Existence of either coupling and independent measurements of the states are still required. Computing all residuals from a single fitted table cannot test that table.
* **Watch the moving packet.** The same numbers allow different transport speeds. [A finite unitary and a proposed measurement](../Flight/README.md) exhibit the distinction. The passage from a discrete ladder to fine control has a separate [resource cost](../Extension/README.md).
