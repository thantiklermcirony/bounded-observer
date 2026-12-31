# How much does the missing order cost to measure?

**Daniel John Murray · Bounded Observer · R482 · Research draft**

[Main paper](Main.md) · [Access model and first protocol](Three.md) · [Exact certificates and simulations](cost.py) · [Transcript](cost.txt)

## Result

Use the [three-reference experiment](Three.md). The three active carriers undergo a unitary product $V=A\otimes B\otimes C$ once per trial. Triples are independent draws from the same unknown distribution. The three bypass carriers are untouched. The inputs to the procedure are maximally mixed. The available controls are slot permutations and projective two-slot swap measurements with Lüders update. Across trials the reader keeps classical records. Let $D\ge2$ be the local dimension.

The [R481 conventions](../Draft-R481/Six.md) use ordinary traces. Put $x=A^\dagger B$, $y=B^\dagger C$, $z=C^\dagger A$, and write

```math
K=\mathrm{Re}\,\mathrm{Tr}(xzy),\quad
T=\mathrm{Re}(\mathrm{Tr}\,x\mathrm{Tr}\,y\mathrm{Tr}\,z),\quad
\Delta=T-K,\quad J=1-K/D.
```

The memory fidelity $F$ includes failures. Our targets are ensemble means. Require absolute error at most $\varepsilon$ with probability at least $1-\delta$ for every ensemble. For $0<\varepsilon\le1/12$ and $0<\delta\le1/3$, the necessary and sufficient numbers of trials up to universal constant factors are

| Target mean | Worst-case number of trials |
|---|---:|
| $\Delta$, $T$ or $K$ | $\Theta(D^6\varepsilon^{-2}\log(1/\delta))$ |
| $J$ | $\Theta(D^4\varepsilon^{-2}\log(1/\delta))$ |
| $F$ | $\Theta(\varepsilon^{-2}\log(1/\delta))$ |

This is an order result. The gap between the explicit constants remains large. The means in the table have different normalizations. The contribution of an order-one change of $K$ to $F$ at fixed other terms is proportional to $1/(D^3-D)$. High precision on $F$ can still be expensive. The lower bounds use the freedom to vary the triple distribution. They need not apply to a promised pair, fixed motions, or drift restricted to a common final rotation of fixed motions.

## Four rows with smaller coefficients

Choose a row and independently relabel the three active slots on each side by a uniform permutation from the six possibilities. Do not relabel the bypass slots 4, 5 and 6. In the initial column read from left to right. In the final column **perform the swaps from right to left** because the column is in backward effect order. Each entry means a swap parity measurement of the indicated pair. Record the product of all parity outcomes multiplied by the signs of the two relabellings. Denote the expectation of this bounded sign by $N_j$.

| Row | Initial measurements | Final measurements in backward order |
|---|---|---|
| 1 | 12 45 14 | 12 14 35 15 |
| 2 | 12 45 14 | 12 45 14 |
| 3 | 12 34 56 15 | 12 34 13 56 16 |
| 4 | 12 34 13 56 45 15 | 12 34 56 15 35 36 |

Then
$$
 \boxed{\mathbb E\Delta=\frac{D^3}{D^2+1}
        (8D N_1-4N_2+8D N_3+64D^2 N_4).}
$$

The longest row uses six measurements on each side. A search over words using at most six measurements per side found these rows by minimizing the sum of absolute coefficients numerically for selected dimensions. The result below uses only the displayed rows. No claim of optimal numerical constants or uniqueness depends on that search.

**Proof by exact finite enumeration.** Use the wiring convention of [Three](Three.md). Write $Z_j$ for the alternating average of the formal contractions, omitting the maximally mixed factor $D^{-6}$ and omitting the factor $1/2$ at every measured sign. If $R$ cycles three slots and $Q=R-R^\dagger$, the identity checked in [cost.py](cost.py) is
$$
   4D Z_1-4Z_2+D Z_3+D^2 Z_4=-32(D^3+D^5)Q\otimes Q.
$$
In detail, start at the identity permutation. For each sign replace every permutation by the sum of its products with that swap on the left and on the right, keeping multiplicities. This is the expansion of twice the signed measurement update. For each pair of resulting permutations connect the bypass ports of one to the corresponding ports of the other in both directions. Follow the six active input paths to their endpoints and count the disconnected circuits. Each such circuit contributes one factor $D$. Conjugate the remaining permutation by the two independent active relabellings with their product sign. Multiply the whole identity by 36 to clear that average. The resulting integer coefficients vanish except at the four choices of cycle orientations in each of degrees 3 and 5. The two equal orientations each have coefficient $-1152$ and the unequal orientations each have $+1152$. The same enumeration independently verifies the three-row identity in [Three](Three.md).

The contraction of $Q\otimes Q$ with the active operation is $2(K-T)$. The omitted divisors in the four rows are $2^7,2^6,2^9,2^{12}$ respectively. Reinstating them and $D^{-6}$ gives the boxed formula. The small matrix checks build the signed measurement maps directly, separately from this coefficient calculation.

## From means to a trial budget

If $\sum_j a_jN_j$ is desired, draw row $j$ with probability $|a_j|/B$ for $B=\sum_j|a_j|$. Multiply the observed sign by $B\mathrm{sign}(a_j)$. This random variable has the desired expectation and lies in $[-B,B]$. For the four rows,
$$
 B=\frac{D^3(64D^2+16D+4)}{D^2+1},\qquad
 B_{\rm first}=32D^4(3+4D).
$$
For independent trials, the [two-sided Hoeffding bound](https://repository.lib.ncsu.edu/bitstreams/d0e6ed15-3e1c-432f-8419-e55ffb6f3171/download) gives a sufficient number
$$
    n=\left\lceil2 B^2\varepsilon^{-2}\log(2/\delta)\right\rceil .
$$
At $D=6$, the bound on an individual estimate drops from $1{,}119{,}744$ to $519264/37$, about $14{,}034$. The squared ratio is about 6,366. This compares conservative sufficient budgets. Actual variances depend on the device. Even the improved bound can be enormous. At the same dimension, a uniform additive bias of $\eta$ on the row means can bias the result by as much as $B\eta$.

Write $d=D^3$ and $\ell=d-D$. The two adjacent swap signs measured on both sides without bypass carriers give a single sign of mean $h=\mathbb E(T+K)/(2d)$. Thus $\mathbb E K=dh-\mathbb E\Delta/2$ and $\mathbb E T=dh+\mathbb E\Delta/2$. Both have range bound $d+B/2$ for the random-row estimator. Divide by $D$ for $J$ and add the known constant. For $`S=\sum_{w=x,y,z}|\mathrm{Tr}\,w|^2`$, a uniformly chosen pair with a swap sign on both sides gives mean $\mathbb E S/(3D^2)$. Consequently

```math
  6\ell\,\mathbb E F=d-5D+D\mathbb E S+dh+\tfrac32\mathbb E\Delta .
```

The bound for the random part of $F$ is $(4d+3B/2)/(6\ell)$, uniformly bounded in dimension. These estimators prove the upper bounds in the table.

## A lower bound even for arbitrary measurements within a trial

Allow any preparation entangled with an auxiliary register, one parallel visit to the unknown triple, and any final measurement. Still keep only classical information between visits. A lower bound here covers the swap reader.

### A pair with a large hidden separation

Take $r=\lfloor D/2\rfloor$ and $s=D-2r$. Write $X,Z$ for the Pauli matrices. Use the following two-level blocks
$$
 b=(I+i\sqrt3 Z)/2,\qquad
 c_+=(I+i\sqrt3(Z+2\sqrt2 X)/3)/2,\qquad c_-=b^\dagger .
$$
Choose phases $w_j$ summing to 1. For $r=1$ use 1, for $r=2$ use $\exp(\pm i\pi/3)$, and otherwise use one copy of 1 and all $`(r-1)`$st roots of unity. Set $A=I_D$. On block $j$ set $B=w_jb$ and $C=w_jc_\pm$. On the last dimension, if present, set $B=e^{i\pi/4}$ and $C=e^{3i\pi/4}$.

The two-level blocks have traces $`\mathrm{Tr}\,b=\mathrm{Tr}\,c_\pm=1`$, $\mathrm{Tr}(b^\dagger c_\pm)=\pm1$. Direct multiplication gives $`\mathrm{Re}\,\mathrm{Tr}(b c_\pm^\dagger b^\dagger c_\pm)=0,2`$ respectively. The three full traces are
$$
     1+s e^{i\pi/4},\qquad \pm r+is,\qquad 1+s e^{-3i\pi/4}.
$$
Their squared magnitudes agree between alternatives. Since the real part of the first times the third is 1, we have $T_+-T_-=2r$ and $K_+-K_-=-2r$. This pair can also be used in the three-reference necessity proof.

### Isolating a single direction of the channel

For each alternative mix equally with the entrywise conjugate triple. Independently multiply all arms by one common random Haar unitary on the right and another on the left. These operations preserve each target. The average channels $\mathcal U_\pm$ thus have a collective unitary average on both input and output. This average is the orthogonal projection in the trace inner product onto the permutation span. [Collins and Śniady, Proposition 2.2](https://arxiv.org/pdf/math-ph/0402073#page=4)

On the Hermitian part that span is the real symmetric list from [Three](Three.md), together with the orthogonal direction

```math
          L=(R-R^\dagger)/(2i),\quad
          \mathrm{Tr}(L^2)=\ell/2,\quad
          \|L\|_\infty=\sqrt3/2 .
```

These values follow from $R^3=I$ and $`\mathrm{Tr}\,R=D`$. Mixing with the conjugate removes all transitions between the real symmetric list and the purely imaginary $L$. The entire real symmetric table agrees by the squared pair traces and $K+T$. The remaining entry is $\mathrm{Tr}(L V L V^\dagger)=(T-K)/2$, by expanding the two cycles. The difference in this entry is $2r$. By linearity this proves the full channel identity

```math
 (\mathcal U_+-\mathcal U_-)(M)=
 \frac{4r}{\ell}\,L\,\frac{\mathrm{Tr}(LM)}{\ell/2}.
```

Dependence of the real list for $D=2$ does not affect the argument. The exact coefficient is fixed by the nonzero orthogonal direction $L$.

### Turning an amplitude bound into a trial bound

Let $\Omega$ be the completely depolarizing channel obtained by independent Haar rotations on the three arms. These random triples are allowed. For $0<\theta\le1$ compare the ensembles
$$
 \mathcal E_\pm=\tfrac12\Omega+
   \tfrac14(1\pm\theta)\mathcal U_+
  +\tfrac14(1\mp\theta)\mathcal U_-.
$$
For any joint input state $\rho$ with auxiliary marginal $\rho_B$, put
$`M_B=\mathrm{Tr}_{\rm active}((L\otimes I)\rho)`$. Testing against any positive operator on the auxiliary register shows
$`-\|L\|_\infty\rho_B\le M_B\le\|L\|_\infty\rho_B`$.
The same argument in an eigenbasis of $L$ bounds $L\otimes M_B$ on both sides by $`\pm\|L\|_\infty^2 I\otimes\rho_B`$. The output under either ensemble is at least $I\otimes\rho_B/(2d)$ from the depolarizing component. The channel identity therefore bounds the corresponding outcome probabilities $p,q$ of **any** measurement by
$$
      |p-q|\le\alpha q,\qquad
      \alpha=6d r\theta/\ell^2 .
$$
This inequality is uniform even after conditioning the trial choice on previous outcomes. It also holds for arbitrary events and hence almost surely for likelihood ratios.

For each conditional likelihood ratio $Z=p/q$ under the minus experiment, its mean is 1 and its second moment is at most $1+\alpha^2$. Iterating conditional expectation bounds the second moment of the full likelihood ratio after $n$ trials by $(1+\alpha^2)^n$. If an event has probability at least $1-\delta$ under plus and at most $\delta$ under minus, Cauchy–Schwarz then requires
$$
     n\ \ge\ \frac{\log((1-\delta)^2/\delta)}{\alpha^2}.
$$
An estimate accurate to $\varepsilon$ supplies exactly such a test by thresholding when the targets differ by more than $2\varepsilon$.

The separations for $\Delta$, $K$ or $T$, and $J$ are respectively $2r\theta$, $r\theta$ and $r\theta/D$. Choose $\theta$ in the respective cases to be $2\varepsilon/r$, $4\varepsilon/r$ or $4D\varepsilon/r$. All are at most 1 on the stated range. Each gap is $4\varepsilon$. Since $\ell$ is between $3d/4$ and $d$, these bounds give the first two orders in the table.

### Even coherent storage between visits

The lower orders still hold when a stronger reader keeps quantum memory between trials. Each visit must expose only the channel on the three arms. Access to a purification of the hidden draw, another visit to the same draw or a controlled implementation of the hidden operation would change this model.

Let $\mathcal C=(\mathcal E_++\mathcal E_-)/2$ and $\mathcal D=\mathcal E_+-\mathcal E_-$. The auxiliary-register bound above gives

```math
  -\alpha\,\Omega/2\ \le\ \mathcal D\ \le\ \alpha\,\Omega/2
```

in completely positive order. Indeed the bound holds as an operator inequality on the output of every positive input with an arbitrary auxiliary system. Since $\mathcal C$ contains $\Omega/2$ as a positive summand, the two maps $\mathcal C\pm\mathcal D/\alpha$ are completely positive. Both preserve trace because $\mathcal D$ has zero trace on every input. For the chosen parameters $\alpha\le 2D^2/(D^2-1)^2\le8/9$.

Simulate one visit by choosing the first map with probability $(1\pm\alpha/2)/2$ and the second with the remaining probability. This gives exactly $\mathcal E_\pm$. Each visit needs one independent biased coin. Conditional on the full coin sequence, every subsequent operation of the experiment has the same law under the two alternatives, including an arbitrary joint measurement. Hence the entire experiment is a postprocessing of the coins. Their probability ratio bound is $\alpha/(1-\alpha/2)\le2\alpha$. Replacing $\alpha$ by $2\alpha$ in the trial lower bound preserves the orders claimed. The two simulating channels are mathematical tools. Only the original alternatives must be ensembles of product unitaries.

### The memory score

Use a separate pair of binary mixtures. The identity triple gives $F=1$. Independent Haar motions give mean $F=\ell/(6d)$ because the probability of landing in the code is $2\ell/(3d)$ and the uncorrelated Bell overlap is $1/4$. Set the identity weights to $(1\pm3\varepsilon)/2$, with the other weight on the independent motions. The gap is at least $5\varepsilon/2$. Even if the hidden binary choice is revealed, its two outcome probabilities satisfy the same ratio bound with $\alpha=6\varepsilon/(1-3\varepsilon)\le8\varepsilon$. Conditional on that choice all further observations have the same law in the two experiments. Applying the preceding argument completes the lower bound.

### What a promise changes

The device in [the original six-state example](../Draft-R481/Trial.md) comes with a much stronger promise. In particular both alternatives have $T=0$. The adjacent-swap sign alone then gives a mean of $\pm1/216$ for those two alternatives. At one-sided error below $1/50000$, $1{,}010{,}000$ independent trials suffice by the same bounded-sign inequality. This test uses no bypass at all. It cannot identify $K$ for an unknown triple without that promise.
