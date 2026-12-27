# How much of a stationary quantum stream can a finite observer certify?

R287 · Daniel John Murray's Bounded Observer programme · 27 December 2026 UTC · Working mathematical note

[Guide](README.md) · [Endpoint proof and tests](breaks.py) · [Error calculations](robust.py) · [Experimental design](Lab.md)

## Statement

Fix the width $S\ge1$ of a proposed emitter. Allow the actual source to have any memory. Assume only a consistent stationary quantum stream over the same four letters, with arbitrarily long finite blocks. Stationary means that the state on any consecutive block depends only on its length. The cells are paired slots with an agreed phase convention. Their ordered basis is $h=01,k=10,u=00,d=11$. An off-code outcome must count as a failure if the alphabet is enlarged.

One binary test on $L=S+1$ neighboring cells suffices, except at $S=2$ where $L=4$. No shorter test that always accepts the target suffices, even with all such short tests available. For $S=0$ the target is a pure product and a one-cell test suffices.

Let $\epsilon$ bound the population failure probability of this test. For fixed $S$, the worst possible trace distance of the next **unconditional** $n$-cell state from the target satisfies

```math
 \sup_{\rho\,:\,\mathrm{fail}\le\epsilon} D(\rho_n,\sigma_n)
 =\Theta_S\!\left(\min\{1,\sqrt{n\epsilon}\}\right),
 \qquad 0\le\epsilon\le1,\quad n\ge1 .
```

Here $D$ is half the trace norm of the difference, equivalently the largest discrepancy in the probability of any effect. Constants may depend strongly on width. Zero population error fixes every finite marginal. Finite runs without failures cannot establish zero population error. The result assumes no bound on how much the observer cannot see. It does require an ideal calibrated joint measurement, or a separately justified measurement error budget.

## Where the test comes from

Supply one unit of charge per contact. The hidden height in the target moves up on $u$, down on $d$ and stays put on $h,k$. Let $A_s$ have diagonal 2 and adjacent entries 1 on levels $0,\ldots,s$. At $s=S$ its largest eigenvalue and unit positive vector are

$$
 \eta=2+2\cos(\pi/(S+2)),\qquad
 v_i=\sqrt{2/(S+2)}\sin(\pi(i+1)/(S+2)).
$$

On every allowed letter from $a$ to $b$ use amplitude $\sqrt{v_b/(\eta v_a)}$. Normalization follows from $A_S v=\eta v$, and different input columns are orthogonal. The initial distribution $v_a^2$ is stationary by detailed balance. Write $D_{ab}^{(n)}$ for the unnormalized sum of all legal word kets from $a$ to $b$ in $n$ contacts. Put $\Gamma_n|b,a\rangle=\eta^{-n/2}D_{ab}^{(n)}$ and $G=\mathrm{diag}(v_bv_a)$. Telescoping the amplitudes and tracing the store gives

```math
 \sigma_n=\Gamma_n G\Gamma_n^\dagger,\qquad
 V_n=\mathrm{ran}\,\Gamma_n,\qquad
 \mathrm{fail}=\mathrm{Tr}[(I-P_{V_L})\rho_L].
```

Each column has one total charge. The test needs no interference between different total charges. The alternative stream need not be charge diagonal. At $S=4$ the allowed space has dimension 25 inside 1,024 at length five. This is a subspace test, not a list of forbidden classical words.

## Why exactly this length?

Here is the intersection argument, expanded with the boundary cases in the [support calculation](breaks.py). Use identity matrices for holds, raising shift $U$ and lowering shift $B=U^T$. The entries of a word product are zero or one. On displacement $e\ge0$ the valid start indices form an interval in $0,\ldots,S-e$. At length $S$, either end can be cut back by at most $\lfloor(S-e)/2\rfloor$ steps, since each step beyond the necessary excursion costs a return step. Each such cut can be made separately by a single detour, padding with holds. Differences of interval indicators isolate the outer entries. Only the central pair when $S-e$ is odd stays unresolved. At $S+1$ all entries separate. Reflect for negative displacement. Consequently products at length $S+1$ and above span the full matrix algebra. At length $S$ the trace annihilator is exactly

```math
 K=\mathrm{span}\{E_{rc}-E_{r+1,c+1}:r+c=S-1\}.
```

We claim $(V_l\otimes\mathcal H)\cap(\mathcal H\otimes V_l)=V_{l+1}$ for $l\ge L$, with $\mathcal H$ one cell. For this calculation only multiply the letters left to right. This transposes the original product and conjugates it by height reflection, preserving the relevant spans and annihilators. Fixing the outer letters $i,j$ leaves a middle product $M$. The two representations of the same amplitude give
$\mathrm{Tr}(M U_j R_i)=\mathrm{Tr}(M L_j U_i)$, writing $U_h=U_k=I,U_u=U,U_d=B$. The two hold coefficients agree on either end because they agree throughout a tested block.

Write $R=R_h$, $Z=L_h-R$, $X_i=R_i-L_hU_i$, $Y_j=L_j-U_jR$. Using a hold at either end puts $Z,X_i,Y_j$ in the middle annihilator. For $l\ge S+2$ this is zero. At $l=S+1$ it is $K$, and the remaining equations say

```math
 U_j Z U_i+U_j X_i-Y_j U_i\in K \quad (i,j\in\{u,d\}).
```

Parity of the row plus column index separates the last two terms from the first, giving $U_j X_i=Y_j U_i$. Also $U Z B\in K$ has no entries on the lower antidiagonal of $K$ and must vanish. All lower entries of $Z$ survive that shift, so $Z=0$. In $U X_u=Y_u U$ the two outer antidiagonals vanish separately, leaving $X_u=x(E_{S-1,0}-E_{S,1})=-Y_u$. Reflection gives $X_d=y(E_{0,S-1}-E_{1,S})=-Y_d$. Now $B X_u=Y_d U$ says

$$
 x(E_{S-2,0}-E_{S-1,1})=-y(E_{0,S-2}-E_{1,S-1})
$$

with absent indices omitted. The two coefficient matrices are independent for $S=1$ and $S\ge3$. Thus a single matrix $R$ represents the entire amplitude. The reverse inclusion follows from cutting a word. At $S=2$ we used the longer length. Positivity lifts support of each marginal to the full state. Iteration therefore fixes the allowed space on every larger interval.

**The shorter rivals.** Start uniformly on a cycle of $S$ ups followed by $S$ downs. Every length-$`S`$ basis word occurring in it belongs to $V_S$. For a turn $u^a d^b$, $a+b=S$, subtract the column going from $b+1$ to $a+1$ from that going from $b$ to $a$. Only that one word reaches excursion $a$ and disappears. A straight run is already a singleton and the reflected turn is the same argument. This stationary rival never holds. At width two, the all-hold product with local state $(|h\rangle+|k\rangle)/\sqrt2$ even passes three cells. Contract length-three products with $\mathrm{diag}(1,-1,1)$. The two allowed starts of every nonconstant returning path cancel. Every effect with zero target probability annihilates its support by positivity, so changing the test within this class cannot remove these rivals.

## How far an imperfect test reaches

**Boundary estimate.** Write $G_b=\Gamma_b^\dagger\Gamma_b$. Rearrange its four indices to give a power of $T=(2I+U\otimes U+B\otimes B)/\eta$. On each level difference this reduces to a shorter path matrix. The simple top eigenvector is $\sum_i v_i|i,i\rangle$. All other eigenvalues lie in $[0,r]$ with $r=\eta_{S-1}/\eta_S<1$, by the sine spectrum of the paths. Undo the rearrangement. Every entry of $G_b-G$ has modulus at most $r^b$, so

$$
 (1-e_b)G\preceq G_b\preceq(1+e_b)G,\qquad
 e_b=(S+1)^2r^b/\min_i v_i^2 .
$$

In a vector $\Gamma_{2b+n}C$ cut the words into three pieces and sum over their two shared heights. Tracing out both $b$-cell ends inserts one $G_b$ at each end. With $G$ in their place the unnormalized middle is $\sigma_n$ times $\sum_{a,b'}v_a v_{b'}|C_{b'a}|^2$. An effect and its complement therefore each have unnormalized weights between $(1-e_b)^2$ and $(1+e_b)^2$ times those replacements for $e_b<1$. The largest change after normalization is $e_b$ by maximizing the two-outcome odds ratio. This holds for mixtures too. It already proves exact uniqueness by growing the buffers.

Choose $m\ge L$ with $e_m\le1/32$, so $e_{jm}\le32^{-j}$. A conservative integer test in [gap.py](gap.py) uses $x=S+2$, the sine chord bound to majorize the prefactor by $x^5/8$, and $r\le(1+9/(2x^3))^{-1}$. Indeed the derivative of $\log(2+2\cos(\pi/x))$ is $\pi\tan(\pi/(2x))/x^2\ge9/(2x^3)$. At width four the sufficient block size is 502.

**A uniform gap after grouping.** On $p\ge2$ tiles of $m$ cells let $H$ sum the adjacent failure projections $I-P_{V_{2m}}$. Its kernel is $V_{pm}$ by intersection, because each length-$`L`$ interval lies in an adjacent pair. On one tile $R=\Gamma_m G^{-1/2}$ is invertible onto $V_m$ with squared singular values in $[31/32,33/32]$. By concatenation $V_{2m}$ is the image under $R\otimes R$ of the space where the two touching endpoints lie on the line $\sum_i v_i|i,i\rangle$ and outer endpoints are free.

On three virtual tiles the two constraints act on disjoint endpoint factors. Their failure sum dominates projection outside their common kernel. Under $R^{\otimes3}$ squared distances to every subspace change by factors between $(31/32)^3$ and $(33/32)^3$. Thus adjacent physical failures $P,Q$ sum to at least $\gamma=(31/33)^3$ times projection outside their common kernel. Outside $V_m^{\otimes3}$ the pattern of tiles in $V_m$ or its orthogonal complement is invariant, and a bond touching a defective tile fails certainly. It follows that $(P+Q)^2\ge\gamma(P+Q)$. Expand, use commutation of disjoint terms and count each bond at most twice. Then

$$
 H^2\ge (2\gamma-1)H,\quad \alpha=2\gamma-1>3/5,\qquad
 \Pr(V_{pm}^{\perp})\le(p-1)\delta/\alpha .
$$

Here $\delta$ is the two-tile failure probability. On exactly $2m$ cells let $\Delta$ be the smallest positive eigenvalue of the sum of translated length-$`L`$ failure projectors. This is a positive **finite** number, independent of $n$ and of the source. Its kernel is $V_{2m}$, giving $\delta\le(2m-L+1)\epsilon/\Delta$. This comparison establishes the exponent. We do not assume a useful numerical value for $\Delta$.

**Summing the effect of the ends.** Pad an $n$-cell effect $O$ by identities to $q=\max(2,\lceil n/m\rceil)$ tiles and subtract its target mean, giving $F$. In a large finite window set $P_0=I$ and let $P_j$ project on $V_{(q+2j)m}$ around that center for $j\ge1$, extended by identity. Use stationarity to position the same test within arbitrarily large windows. The projections are nested. The boundary estimate gives $`\|P_j F P_j\|\le32^{-j}`$ including $j=0$. Expand the difference of consecutive compressions with one factor $P_j-P_{j+1}$ in each term. Cauchy–Schwarz on a purification bounds the absolute difference of expectations by

$$
 2\cdot32^{-j}\sqrt{\langle P_j-P_{j+1}\rangle}
 \le 2\cdot32^{-j}\sqrt{(q+2j+1)\delta/\alpha}.
$$

The last compression vanishes in the large-window limit. Since $q+2j+1\le(q+1)(j+1)^2$, summing gives

$$
 D(\rho_n,\sigma_n)\le 2(32/31)^2\sqrt{(q+1)\delta/\alpha}.
$$

This avoids an extra logarithm from optimizing a single buffer. The finite geometric summation is in [Record.lean](Record.lean).

## Why the exponent cannot improve

Multiply only $h$ by a phase $e^{i\theta}$. Every classical word distribution stays exactly the same, at every length. The stationary source still exists since the store channel is unchanged. Put $p=1/\eta$, $x=\sin^2(\theta/2)$. Because the hold Kraus operators are scalars, the positions of $h$ are independent Bernoulli draws of probability $p$. The overlap of a target purification with the rotated one is $(1-p+pe^{i\theta})^n$. Consequently support failure at length $L$ is at most $1-(1-4p(1-p)x)^L\le Lx$, and the $n$-cell distance is at most $\sqrt{1-(1-4p(1-p)x)^n}$.

Read which contacts are holds without reading their orientation. The hold count $K$ is binomial with parameter $2p$. Conditioned on the positions, the hold qubits are pure products, with local overlap modulus $\sqrt{1-x}$. Discard the remaining cells. Contractivity and concavity in $K$ give

$$
 D(\rho_n,\sigma_n)\ge\mathbb E\sqrt{1-(1-x)^K}
 \ge 2p\sqrt{1-(1-x)^n}.
$$

Take $x=\epsilon/L$. Since $1-e^{-t}\ge(1-e^{-1})\min(1,t)$ this proves the matching lower order. For a fixed nonzero phase even the simple rule “see at least one antisymmetric hold” distinguishes with a probability difference $1-(1-2px)^n$ tending to one. Both comparisons preserve charge.

The [numerical example](robust.txt) at $S=4$, $\theta=0.01$ radians gives local failure about 0.000080922 and distance about 0.927015 on 100,000 cells. With equally likely sources the best success probability is $(1+D)/2$. The trace calculation uses a signed Gram matrix of size $2(S+1)^2$, checked against literal small words. It does not assume that an observer can implement every optimizing measurement.

**Where forecasts stop.** Mix a small stationary weight $w$ of an all-hold source into the target. Every target-dark effect fails with probability at most $w$. After a run of $k$ holds the target's posterior weight is $(1-w)(2p)^k/[w+(1-w)(2p)^k]$. Thus the conditional probability of a step can approach zero where the target predicts $1-2p$. Also no emission test here applies a different input to the source. A change in its response to a returning signal can be invisible to all these observations.

## Relation to existing work and proof status

The representation, parent constraints and intersection method belong to matrix-product state theory. See [Pérez-García et al.](https://arxiv.org/abs/quant-ph/0608197), [Schuch, Cirac and Pérez-García](https://arxiv.org/abs/1001.3807) and [Garre-Rubio, Turzillo and Molnár](https://arxiv.org/abs/2501.17109). The specific claims to audit here are the shortest length in this family, the exceptional width, and the matching two-parameter forecast bound. No priority claim. This is a paper proof with selected machine-checked steps. The source model, measurement assumptions, stationarity and quantum formalism are inputs. Nothing here derives universal dynamics from bounded observation alone.
