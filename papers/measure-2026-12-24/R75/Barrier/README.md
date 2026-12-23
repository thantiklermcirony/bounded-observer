# Can a fluctuating geometry pay for a moving clock?

**R75 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [Moving clock](../../R74/Walk/README.md) · [Stationary reference](../../R74/Sharp/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Barrier.lean) · [Compiler](Lean-log.txt)

A clock changes which part of an experiment has happened. Can a second system carrying uncertain but mutually compatible gravitational readings match the local cost of that change exactly?

**For an independent commuting set of prices the answer is no, on every state.** Matter and geometry may be entangled. At every chain length used in R74, at least one local root mean square mismatch exceeds 0.000243 times the fastest individual exchange rate. With the shortest clock the bound exceeds 0.01959 times that rate.

A second obstruction concerns **motion**. Even prices that depend on the current cut cannot absorb the same generator that moves the cut if they are diagonal in its labels. A signed conversion of energy into a spatial difference can change which operator the geometry must match. Section 4 identifies that distinction and a failure of one particular conversion when the clock is made longer.

## 1. Specify which equality is being tested

Use the [R74 finite sector](../../R74/Walk/README.md) in the basis that removes its data gates. The clock has $2m$ slopes, exactly $m$ up. $X_j$ exchanges unequal adjacent slopes and gives zero on equal slopes. On each physical slot $s$ put

$$
Y_s=\sum_{1\le j<2m,\ j\equiv s\bmod64}g_jX_j,\qquad
g_j=\gamma\sqrt{j(2m-j)},\qquad \Omega=m\gamma>0.
$$

Assume known field costs and fixed positive offsets have been subtracted. In this section any remaining metric price $G_s$ acts on a separate finite system and the $G_s$ are mutually commuting Hermitian operators. The displayed expressions suppress identity factors. Put

```math
\epsilon_s=\|(Y_s-G_s)\Psi\|,\qquad
\delta=\max_s\epsilon_s/\Omega
```

for a unit vector including any other data. For a mixed state use a purification. The squared norm is the mean square of the operator difference, which includes correlations. Independence refers to **where the operators act**, with no product-state assumption. This assumption is made in undressed coordinates. A metric register changed by the data gates can violate it.

### Exact contradiction

In each joint spectral sector of the $G_s$, zero residual requires a simultaneous eigenvector of the $Y_s$. Unused data can be included as a multiplicity. No such vector exists for $m\ge2$ on the balanced chain with nonzero real weights.

Here is a short proof. On three successive bits,

$$
[X_i,[X_i,X_{i+1}]]=X_{i+1}
$$

and the reflected identity holds. The two outer terms project onto activity of the first exchange at opposite ends of the second. Exactly one end is active, and the middle triple product vanishes. Distant terms commute. To separate a folded slot, start with $Y_1$. The operation $Z\mapsto[Y_0,[Y_0,Z]]$ multiplies each term at $j\equiv1$ by $g_{j-1}^2$, with $g_0=0$. No cross terms survive the spacing of 64. Apply the polynomial $\prod_{j>1,\ j\equiv1}(1-z/g_{j-1}^2)$ over those bonds in this operation to retain just $g_1X_1$.

A common eigenvector of the original generators is killed by their commutators, including nested commutators. It is therefore an eigenvector of $X_1$. Taking the double commutator of $X_1$ with the next group isolates $g_2X_2$ and kills that vector. Continue to the right, then recover $X_1$ from $X_2$ by reflection. All $X_j$ would annihilate the vector. But $X_j^2$ projects onto an unequal adjacent pair, and every balanced word has at least one.

An **additional noncommuting reference** changes this result. A maximally correlated copy of the whole clock gives an exact solution with $G_s=Y_s^T$ on the copy. The state is stationary under the sum of the differences. Commuting extra labels on a third system cannot turn that construction into a localized start. In each joint sector they merely add scalars to the arbitrary independent reference operators already covered by [Sharp](../../R74/Sharp/README.md).

## 2. A quantitative obstruction with no bound on the metric dimension

Work in units of $\Omega$. Set $A_s=Y_s/\Omega$, $w_j=g_j/\Omega$ and $w_0=w_{2m}=0$. Let $e_s=\epsilon_s/\Omega$.

### How much exchange has to be present?

Every balanced string has $m^2$ unordered pairs of opposite signs. Each such pair has an adjacent change somewhere between its endpoints. An active bond $j$ lies between at most $j(2m-j)$ pairs. Counting these possibilities gives the diagonal operator inequality

$$
\sum_{j=1}^{2m-1} w_j^2 X_j^2 \ \ge\ I .
$$

Equality holds on the initial sorted word. If both end bonds are omitted, apply the same count to interior positions only. At least $m(m-2)$ opposite pairs remain and their multiplicities are no larger than the original ones. The right side can then be replaced by $(1-2/m)I$.

### How to separate a single exchange

For a bond $j$ in slot $s$, choose a neighbor direction $b=+1$ or $-1$ and write $A=A_{s+b}$ and $\mathcal L Z=[A,Z]$. For every bond $k$ in slot $s$,

$$
\mathcal L^2 X_k=w_{k+b}^2 X_k .
$$

Thus $X_k$ splits into frequencies $\pm w_{k+b}$ for $\mathcal L$, by taking $(X_k\pm\mathcal L X_k/w_{k+b})/2$ when the weight is nonzero. If it is zero the operators commute. Choose $b$ so that $\omega=w_{j+b}>0$ and this frequency is unique in the group.

Form the list $R$ containing zero, $-\omega$ and both signed frequencies for every other bond in $s$. Repetitions are harmless. The filter

$$
\mathcal F_\omega=\prod_{\nu\in R}\sin\left(a_\nu(\mathcal L-\nu I)\right),
\qquad a_\nu=\frac{\pi}{2(\omega-\nu)}
$$

returns exactly the positive-frequency part of $w_j X_j$ from $A_s$. It gives one on the target and zero on every rejected frequency. The reflected filter recovers the negative part.

The important issue is how much this amplifies error. Expanding the product of sines gives a sum of unitary conjugations $Z\mapsto e^{itA}Ze^{-itA}$ with times $t=\sum_\nu\pm a_\nu$. Before merging terms each coefficient has modulus $2^{-|R|}$. The coefficients sum to zero since zero is rejected. The average $|t|$ over sign choices is at most $\sqrt{\sum_\nu a_\nu^2}$ by Cauchy–Schwarz, since the mixed terms cancel.

### Pay for the filter in the physical state

In one nonzero metric sector take the normalized conditional vector $v$. Denote the mean of $A_s$ by $a_s$ and put $`r_s=\|(A_s-a_s)v\|`$, likewise for neighboring slots. Write $L_s=\sum_{k\equiv s}w_k$. Then

```math
\|(e^{itA}A_s e^{-itA}-a_s)v\|
\le r_s+2L_s|t|r_{s+b}.
```

Indeed the incoming vector under $e^{-itA}$ differs from its mean-phase multiple by at most $|t|r_{s+b}$, and $`\|A_s-a_s\|\le2L_s`$. Combining both filters yields

```math
\|w_jX_j v\|\le 2(r_s+B_jr_{s+b}),\qquad
B_j=\pi L_s\sqrt{\sum_{\nu\in R}(\omega-\nu)^{-2}} .
```

Sector by sector the mean minimizes square error against any scalar price. Taking the root mean square over sectors and using the triangle inequality therefore gives

```math
\|w_jX_j\Psi\|\le 2(e_s+B_je_{s+b})\le 2(1+B_j)\delta .
```

The two errors on the right already refer to the complete state. There is no need to choose different worst slots separately inside each sector.

For retained bonds $J$ and counting bound $p=1$ or $1-2/m$ the result is

$$
\boxed{\delta\ \ge\ \sqrt{\frac{p}{\sum_{j\in J}4(1+B_j)^2}} } .
$$

[The calculation](check.py) tests both neighbor choices using integer squared frequencies for exact equality, then bounds the coefficients using 192-bit balls. Only $m=34,66$ require dropping the endpoints. In all cases a direction is available on every retained bond. The following are conservative strict lower bounds.

| $m$ | Worst slot mismatch divided by $\Omega$ |
|---:|---:|
| 18 | 0.01959 |
| 32 | 0.01440 |
| 48 | 0.001828 |
| 64 | 0.000776 |
| 96 | 0.000243 |

The smallest computed bound on the whole integer range $18\le m\le96$ is at 96. This is a sufficient exclusion test. There is no claim of optimal constants or of a nonzero bound uniform in unbounded chain length.

## 3. An independent speed test, even with cut-dependent prices

Now allow any Hermitian $G_s$ diagonal in the **cut index**. They may have arbitrary actions on all other degrees of freedom, need not commute with one another and may vary in time. In this section the source being matched is the actual unsplit exchange $Y_s$ in the generator

$$
H=\sum_s Y_s+H_{\rm rest},
$$

where $H_{\rm rest}$ preserves cut labels. Let $P$ be the event that the central height has reached 18. Only the middle bond changes this event. Write $`s_*=m\bmod64`$, $p=\langle P\rangle$, and $`D=Y_{s_*}-G_{s_*}`$. Then

```math
|\dot p|=|\langle i[D,P]\rangle|
\le 2\|(P-p)\Psi\|\,\|D\Psi\|
=2\sqrt{p(1-p)}\,\epsilon_{s_*}.
```

Integrating gives

```math
\int_0^T\epsilon_{s_*}(t)\,dt
\ge |\arcsin\sqrt{p(T)}-\arcsin\sqrt{p(0)}|.
```

One can first clip the angle to the range corresponding to $p\in[\eta,1-\eta]$ and then let $\eta$ decrease to zero. A complete rise from zero readiness to certainty therefore costs at least $\pi/2$ in integrated residual. At a sorted launch the only enabled exchange has weight $\Omega$ and reaches an orthogonal cut, so the initial central mismatch is already at least $\Omega$.

**All slots together.** Apply the same commutator argument to the diagonal exchange rank $K$. For arbitrary motion,

```math
\left|\frac d{dt}\langle K\rangle\right|
\le 2\,\mathrm{sd}(K)\sum_s\epsilon_s.
```

In the [moving R74 solution](../../R74/Walk/README.md) this rank is binomial with $m^2$ trials and success probability $\sin^2(\gamma t)$. On the open transfer interval its mean rate is $2m^2\gamma\sin(\gamma t)\cos(\gamma t)$ and its standard deviation is $m\sin(\gamma t)\cos(\gamma t)$. Hence

```math
\sum_s\epsilon_s(t)\ge m\gamma,\qquad
\int_0^{\pi/(2\gamma)}\sum_s\epsilon_s(t)\,dt\ge\frac{\pi m}{2}.
```

Both are mismatch bounds, with energy units before integration and action units afterwards. They concern a clock that moves in the evolution parameter. A stationary state carrying relative records is a different specification.

**Why section 1 needs independence.** Let $u$ be the equal-amplitude superposition over all balanced words and take $G_s=\sum_{j\equiv s}g_jX_j^2$. These prices are diagonal and commute. A swap on $u$ gives precisely the amplitudes at active positions, so $Y_su=G_su$ for every $s$. The prices read the cut itself. This is an exact instantaneous solution of the matching equations. It does not propagate a localized start. Requiring just $\langle Y_s-G_s\rangle=0$ instead of zero mean square permits even the moving R74 trajectory with $G_s=0$, by its relative phases between ranks.

## 4. Which operator is the gravitational difference?

A known scalar sign can be absorbed into a price. A sign depending on the moving cut has different algebra. If an involution $Z$ multiplies a constraint on the **left**, the norm of $ZY_s\Psi-G_s\Psi$ equals that of $(Y_s-ZG_s)\Psi$. When $ZG_s$ is Hermitian and preserves the cut, the speed test still applies. In general $ZY_s$ is not Hermitian. Using the symmetrized product alone can erase a hop entirely when its endpoints have opposite signs.

Consider instead the Hermitian conversion

$$
J_Z(P)=\tfrac12(ZP+PZ)-\tfrac i2(ZP-PZ).
$$

For a matrix element from sign $v$ to sign $u$ the multiplier is $(u+v-i(u-v))/2$. It is $-i$ on a rise from $-1$ to $+1$, $i$ on the reverse, and the unchanged sign on an idle move. Its modulus is always one. This is an ordering choice with a commutator response.

### A local phase change for the shortest chain

Take the original $m=18$ padding. Let $h_i$ be the raw height and $d_i$ the clamped data height at $i=j-m$. Let $Z_L=d_i-d_{i-1}$ and $Z_R=d_{i+1}-d_i$. Split $g_jX_j$ equally between the two neighboring prices. Before clamping, a rise increases the central height by two. The maximum possible height is $18-|i|$, its upper data cap. There are two cases.

- The data height actually rises, $Z_L$ changes from $-1$ to $+1$, and $Z_R$ changes oppositely.
- Both raw heights are at or below the base $i\bmod2$. The two clamped neighbors are then at their bases. The left sign stays $\eta_i=(-1)^{i+1}$ and the right sign stays $-\eta_i$.

Consequently the contribution to the left directed increment is $Q_i=J_{Z_L}(g_jX_j/2)$ and to the right it is $-Q_i$. On active entries $Q_i=i[H,d_i]/4$ for $H=\sum_sY_s$. On idle ones it is $\eta_i g_jX_j/2$, where the height commutator vanishes. Keeping the idle terms matters.

For each site choose a unit phase $p_i(h)$ on its allowed raw heights. Start at the lowest height with phase one. In increasing steps of two set

```math
\frac{p_i(h+2)}{p_i(h)}=
\begin{cases}
-i & h\ge i\bmod2,\\
\eta_i & h<i\bmod2 .
\end{cases}
```

Since just one raw height changes on a hop, the **same** diagonal unitary $D(x)=\prod_i p_i(h_i(x))$ gives

$$
Q_i=\frac12 D(g_jX_j)D^\dagger
$$

for every interior vertex. Thus neighboring potential corrections generally fail to commute. Indeed their commutator is a nonzero multiple of the conjugated commutator of adjacent exchanges. A word having three consecutive signs $001$ gives a direct witness. The two-hop entry connecting $001$ and $100$ cannot be canceled by adding cut-diagonal operators to the potentials, since their cross commutators change the cut by at most one hop.

There is a quantitative uncertainty test. On the three signs $[X_j,X_{j+1}]$ exchanges $001,100$ and $011,110$ with opposite signs within each pair and vanishes on the four other words. Its norm is one. Consequently

```math
\|[Q_i,Q_{i+1}]\|=\frac{g_jg_{j+1}}4 .
```

Choose the same remaining signs to balance the two words in $v=D(|001\rangle+i|100\rangle)/\sqrt2$. The expectation of the commutator in this state has modulus equal to its norm. Applying Cauchy–Schwarz to the two centered operators gives
$`\mathrm{sd}_v(Q_i)\mathrm{sd}_v(Q_{i+1})\ge g_jg_{j+1}/8`$,
with equality here since each exchange is active on just one of the two words and has zero mean. Adding mutually commuting cut-diagonal baseline potentials preserves this lower bound for the total potentials on the same state. Their cross commutators connect only one-hop pairs, absent from the support of $v$. This is a particular coherence test. It does not assign that uncertainty to every launch.

This result also tests an **independent commuting geometry** against the signed differences. Set the endpoint corrections to zero. If every link difference $Q_i-Q_{i-1}$ matches an independent commuting link label up to norm $\epsilon$ on the state, sum from the nearer end with the corresponding sign. This gives a commuting estimate of each $Q_i$ within $18\epsilon$. Conjugate by $D^\dagger$ and double. Section 2 at $m=18$ then forces

$$
36\epsilon/\Omega>0.01959,\qquad \epsilon/\Omega>0.00054 .
$$

The same claim applies to differences of independent commuting potential operators. It does not exclude adding the noncommuting $Q_i$ themselves to the geometry. That proposal ties geometry to the exchange. Additional physical tests are then needed.

### Why the ordinary speed test cannot be applied to this signed cost

For a single active hop take $H=gX$, with $X$ the two-state flip and $g>0$. At $\theta=gt$ the state $(\cos\theta,-i\sin\theta)$ has signed left cost

```math
Q=\frac g2\begin{pmatrix}0&i\\-i&0\end{pmatrix}.
```

At $\theta=\pi/4$ this cost is exactly $g/2$ while the upper probability changes at rate $g$. On the whole open interval $0<\theta<\pi/2$ the diagonal operator $`(g/2)\,\mathrm{diag}(\tan\theta,\cot\theta)`$ agrees with $Q$ on this state. It depends on the cut and on time and becomes unbounded near the endpoints. This counterexample concerns the speed test for a changed source. It supplies no finite autonomous solution at the endpoints.

### Departure still forces a signed mismatch on two links

The distinction between active and idle moves gives a further test in the $m=18$ chain. Let $P$ be the event that the **raw** central height exceeds $-18$. Its complement consists of the single sorted clock word. Only the central exchange changes that event, and every crossing between the two subspaces is the first idle rise or its inverse. On that matrix entry $Q_0=-g_m X_m/2$. Both neighboring vertex corrections preserve $P$.

For either adjacent difference $A=Q_0-Q_{-1}$ or $A=Q_1-Q_0$ this gives $[A,P]=\pm[H,P]/2$. Let $G(t)$ be any Hermitian estimate of that signed link correction which preserves the two event subspaces. Applying the commutator estimate of section 3 to $A-G$ yields

```math
\int_0^T\|(A-G(t))\Psi(t)\|\,dt\ge\frac{\pi}{4}
```

on **each** of the two links for a complete departure from the sorted word to its reverse. The initial residual on each is at least $\Omega/2$. This test does not require mutual commutativity of the estimates, and allows time dependence. A potential that itself hops between the two cut sectors need not satisfy the premise.

### A failure of the original R74 padding on longer chains

Keep **the original heights and clamping rule** of [Walk](../../R74/Walk/README.md). For every $19\le m\le96$ take the balanced slope word

$$
(-)^{m-18}(+)^{18}(-)(+)(+)^{m-19}(-)^{17}.
$$

Starting with height $m-18$ gives heights $(18,17,18)$ at positions $(0,1,2)$. The middle position can rise to 19. The clamped values are $(18,17,16)$ both before and after. On this hop the two physical signs are both $-1$. The two signed prices sum to $-g_j$ on that matrix entry. No other bond connects these two words. A periodic potential difference would sum to zero identically. Thus the two-edge prescription fails there even if the price is divided unevenly between those same edges. Different endpoint heights, padding, price assignments or compensating contributions require their own tests.

## 5. Verification and scope

Run [check.py](check.py) with Python, NumPy and python-flint. The [output](results.txt) gives the spectral bounds, a direct recovery of three folded terms by sine filters, the longer-chain witnesses and small full-sector controls. For $m=2,4$ the small tests use the short-clock geometry rescaled to that length. They check the joint phase change, the idle and active terms, the uncertainty witness, the velocity estimate and exact cancellation on a uniform cut superposition.

The [19 Lean statements](Barrier.lean) cover common-eigenvector implications, the frequency split, signed entries, counting and filter arithmetic, the residual conversion and rank cost. The [compiler log](Lean-log.txt) records all dependencies on axioms. The spectral estimates, graph counts and physical source assignments remain written arguments with computational checks. None of these tests selects a unique gravitational coupling.
