# Does reversing the schedule reveal a current?

**A sharp controlled test for detailed balance**  
[Clock model](Switching.md) · [Exact checks](arrow.py) · [Output](arrow.txt)

[Static experiments](Static.md) cannot distinguish a chain from its stationary reversal. With time-dependent controls one can compare **the same clock signals in opposite orders**, recording only whether the port has seen a return by the deadline.

For a finite irreducible chain with $n\ge2$ interior states and distinct timing signatures as in [Switching](Switching.md), the following are equivalent.

1. The ordinary chain satisfies detailed balance.
2. Every clock schedule gives the same no-return probability as its reverse.
3. This holds for all schedules through **tick $2n-1$**, including the initial ordinary departure attempt.

The tick bound is sharp. A nonzero difference detects the failure of detailed balance within the model. It also calls for checks for invasive control, timing errors or hidden memory. The test assumes the schedule acts by the stipulated local delays and starts at a single port. It cannot locate physical currents without further information.

## 1. The exact reversal identity

Write $`P^*`$ for the chain reversed in its stationary law $\pi$ and $M=\mathrm{diag}(\pi_i/\pi_o)$ for interior sites. In the notation of [Switching](Switching.md), $a$ is the launch row, $L=I-K$ and $K_s=I-C_s L$ for a diagonal advancement pattern. Stationarity gives $L^\top M\mathbf1=a^\top$. For the reversed chain

```math
 a^*=(L\mathbf1)^\top M,\qquad
 K_s^*=M^{-1}L^{-\top}K_s^\top L^\top M .
```

Indeed $`K_s^*=I-C_s M^{-1}L^\top M`$ since $M,C_s$ commute. Multiplying and canceling adjacent factors, for any word $w$ with reverse $w^R$,

```math
 f_{P^*}(w)=a^*K_w^*\mathbf1
            =\mathbf1^\top K_{w^R}^\top a^\top
            =f_P(w^R).
```

Here $`K_w^*`$ denotes the product of reversed-chain controlled kernels in the original schedule order. An individual controlled step need not itself satisfy detailed balance in the original stationary law. The protocol starts with an ordinary departure attempt in both directions. Consequently $`P=P^*`$ implies agreement at every horizon.

## 2. Symmetry through one tick less than full reconstruction

Suppose $f(w)=f(w^R)$ for all $|w|\le 2n-2$. Form the array $H(u,v)=f(u^R v)$ for all words of lengths at most $n-1$. It is symmetric by assumption. Both factors, rows $aK_{u^R}$ and columns $K_v\mathbf1$, have rank $n$ by the distinct-signature argument in [Switching](Switching.md).

Choose independent columns of the second factor indexed by $v_0,\ldots,v_{n-1}$ with $v_0$ empty and $|v_i|\le i$. This is possible by strict dimension growth until full rank. These columns also give independent columns of $H$. By symmetry the same indices give independent rows. The square principal subarray is invertible because it is the product of two invertible factors.

For each symbol $s$ consider $H^s_{ij}=f(v_i^R s v_j)$. This smaller array is symmetric as well. For $i\ne j$ the word has length at most $(n-1)+(n-2)+1=2n-2$. The one potentially longer diagonal entry agrees with itself. Therefore the original and reversed chains have identical $H$ and $H^s$ on this basis by section 1. The explicit inverse in [Switching](Switching.md) gives identical matrices, proving detailed balance. The one longer diagonal entry need not be measured to decide symmetry. Its numerical value can be required to reconstruct the chain.

## 3. A current hidden until the last possible tick

Join the port to a hub by an undirected path of length $n-2$. Attach a directed triangle from the hub through two new vertices and back. For $n=2$ the hub is the port. Assign unit stationary flow to each directed arc, including both directions of each path edge, and normalize outgoing rows. The flows balance. Reversal flips only the triangle.

Before tick $2(n-2)+3=2n-1$ a completed port excursion cannot have used a triangle edge. Pauses only delay a return. Thus all shorter controlled survival probabilities agree under reversal. At exactly this horizon the sole returning route through the triangle uses the direct path in both directions and no pauses. Place a single nontrivial pulse where that route would step from the first triangle vertex to the second, using any pattern that distinguishes them. All other steps are ordinary. The absolute difference between the two no-return probabilities equals the absolute difference of the two advance probabilities times $2^{-2(n-2)}$. This proves sharpness for the first possible schedule asymmetry. Other diagnostics can use different properties of the short-record distribution. The construction makes no claim that a reversible chain reproduces every shorter record.

## 4. A two-setting screen

The exhaustive criterion tests equality of exact laws. A cheaper randomized screen for one fixed chain uses a schedule of $2n-2$ independent instruction slots, each a mixture of the available steps and a skip as in [Switching](Switching.md). Choose the slot probabilities once, then compare independent repetitions of this design and its reversal. Their difference is a polynomial of degree at most $2n-2$ in the chosen probabilities. For a fixed nonreversible chain it is not identically zero. A distinguishing deterministic word exists by section 2, and skips can pad it. Therefore on an independent uniform $L_0$-point grid the chance of selecting a blind design is at most $(2n-2)/L_0$. This is a design bound for one fixed alternative. Equality in a single pair of trials or settings does not certify detailed balance.

The calculation illustrates the precision cost. A sampled schedule pair on the 12-site interior example differs by only about $2.7\times10^{-18}$. Run **python -B arrow.py** alongside [switching.py](switching.py) with assertions enabled. The standard-library calculation checks 10,816 word comparisons on synthetic positive chains, the small directed triangles exhaustively below the sharp horizon, and longer explicit examples. The probabilities are computed with exact fractions. Only the two small-gap decimal displays use floating point.
