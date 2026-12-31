# How much precision forces the reader to use all three pairs?

**Daniel John Murray · Bounded Observer · R482 · Research draft**

[Main paper](Main.md) · [Moving reader](Moving.md) · [Stationary comparison](Cost.md) · [Finite checks](movingcost.py) · [Transcript](movingcost.txt)

A reference that travels through its own unknown motion changes the statistical problem. Even the accuracy requested of the reader changes the answer. For the specified quantum memory the dividing value of the absolute error is **one sixteenth**. The reason is a constraint on three inner products together with an ensemble that nearly saturates it.

## Trial counts

Each trial uses one fresh draw of six unitary motions on $D$-level carriers, $D\ge2$. Draws are independent and identically distributed. Arbitrary correlations within one draw are allowed. Write $U_i=A_i B_i^\dagger$ for the three relative arms. Use $x=U_1^\dagger U_2$, $y=U_2^\dagger U_3$, $z=U_3^\dagger U_1$ and define the following quantities as in [R481](../Draft-R481/Six.md).

```math
 K=\mathrm{Re}\,\mathrm{Tr}(xzy),\quad
 T=\mathrm{Re}(\mathrm{Tr}\,x\mathrm{Tr}\,y\mathrm{Tr}\,z),\quad
 S=\sum_{w=x,y,z}|\mathrm{Tr}\,w|^2,\quad
 \Delta=T-K,\qquad J=1-K/D.
```

Put $d=D^3$, $\ell=d-D$. The unconditional memory fidelity is
$$
       6\ell F=d-5D+DS+2T-K.
$$

Estimate the mean of a single chosen quantity to absolute error at most $\varepsilon$ with failure probability at most $\delta$, uniformly over all these ensembles. For $0<\delta\le1/3$, $0<\varepsilon\le1/12$, put $\eta=\max(0,\varepsilon-1/16)$. The worst-case trial counts up to universal constants are

| Target | Trial count |
|---|---:|
| $\Delta$, $K$ or $T$ | $\Theta(D^{12}\varepsilon^{-2}\log(1/\delta))$ |
| $J$ | $\Theta(D^{10}\varepsilon^{-2}\log(1/\delta))$ |
| $F$ | $\Theta(D^6\varepsilon^{-2}(1+D\eta)^{-2}\log(1/\delta))$ |

The fidelity row holds up to $\varepsilon=1/4$. At any fixed precision strictly above $1/16$ in that range the dimension cost grows as $D^4$. At or below $1/16$ it grows as $D^6$. The formula covers the interval where the precision itself changes with $D$.

The upper bounds use [the moving swap reader](Moving.md). The lower bounds hold even with arbitrary preparations, auxiliary systems, coherent memory across visits and joint measurements, provided one visit exposes only the product channel of that draw. Access to labels of the hidden motions or repeated visits to the same draw changes this experiment.

## Why a coarse memory estimate costs less

In [Moving](Moving.md) the centered signs have absolute product at most $(1+1/D)^3$. Each uncentered product has magnitude one. Randomizing the rows in proportion to their absolute weights gives individual bounds of order $D^6$ for $K,T,\Delta$, $D^5$ for $J$, and $D^3$ for the random part of $F$. The bounded-variable argument in [Cost](Cost.md) proves the corresponding upper counts.

There is a second estimator. Put $u=S/D^2$ and $v=T/d$. The relative traces divided by $D$ are off-diagonal inner products of the three unit vectors $U_i/\sqrt D$ in the matrix trace inner product. Their Gram determinant and the arithmetic–geometric mean inequality give
$$
    1-u+2v\ge0,\qquad |v|\le(u/3)^{3/2},\qquad 0\le u\le3.
$$
Thus $v\le u/3$ and $v\ge u/3-3/8$. For the latter inequality, at $u\le3/4$ use $v\ge-u/6$, and above it use $v\ge(u-1)/2$. The two affine bounds survive averaging over arbitrary ensembles. In the fidelity formula replace $v$ by the midpoint $u/3-3/16$ and $K$ by zero. Since $|K|\le D$, the absolute bias is at most
$$
           \frac{d}{16\ell}+\frac D{6\ell}
           =\frac1{16}+\frac{11}{48(D^2-1)}.
$$
Choose two of the three pairs uniformly. Measure the two within-pair swaps before the visit and the two across-pair swaps after it, once on the $A$ outputs and once on the $B$ outputs. The product of signs has mean $\mathbb E u/(3D^2)$ by the two-cycle contraction in [Moving](Moving.md). The random part of the midpoint estimate is bounded by $3D^2\cdot5d/(18\ell)$. If $D\eta\ge1$, the bias leaves at least $\eta/2$ for statistical error. This costs $O(D^4\eta^{-2}\log(1/\delta))$ trials. When $D\eta<1$ use the full estimator. In the former regime $\varepsilon$ lies between $1/16$ and $1/4$, so these bounds give the stated uniform upper count.

## How to hide the relative motions

The lower bounds need only a restricted family of ensembles. Choose a triple of target motions. Mix it equally with its entrywise conjugate, and multiply it on the left and right by two independent common Haar unitaries. Denote the resulting triple by $U_i$. Both operations preserve the targets in each draw. Independently draw three Haar unitaries $G_i$ and implement
$$
              A_i=U_i G_i,\qquad B_i=G_i.
$$
The relative arms are exactly $U_i$. The observer sees the channel obtained after the unrecorded draws.

### Active triple

On the active triple write $P_{ij}$ for transpositions, $C$ for a cycle, and define

```math
 Z_{ij}=P_{ij}-I/D,\quad L=(C-C^\dagger)/(2i),\quad
 H_0=(C+C^\dagger)/2-\sum_{i<j}P_{ij}/D+2I/D^2.
```

The collective unitary average projects onto the permutation span. [Collins and Śniady, Proposition 2.2](https://arxiv.org/pdf/math-ph/0402073#page=4) Its Hermitian part has orthogonal basis $I$, the three $Z_{ij}$, $L$, and $H_0$, omitting $H_0$ at $D=2$. Both $L$ and $H_0$ have zero partial trace on any single slot. Indeed tracing one slot of either cycle gives the remaining swap. Tracing a transposition gives $D$ times that swap if the traced slot is fixed, and the identity otherwise. The $Z_{ij}$ are traceless on their two indicated slots and identity on the third. Taking traces gives squared norms

```math
 \|Z_{ij}\|_2^2=\ell,\qquad \nu_L=\ell/2,\qquad
 \nu_H=(D^2-1)(D^2-4)/(2D).
```

The averaged active channel acts diagonally in this basis. Local conjugation preserves the sets of slots occupied by traceless factors. The only two full-support directions have opposite entrywise conjugation parity, so the conjugate mixture removes their cross terms. Write the nonconstant eigenvalues as $\lambda_{ij},\lambda_L,\lambda_H$, with the last omitted when $\nu_H=0$. Each has modulus at most one by contraction. For a given target triple, let $s_{ij}=|\mathrm{Tr}(U_i^\dagger U_j)|^2$. The trace contractions in [Three](Three.md) give
$$
 \lambda_{ij}=\frac{D(s_{ij}-1)}{\ell},\quad
 \lambda_L=\frac{T-K}{\ell},\quad
 \lambda_H=\frac{(T+K)/2-S/D+2/D}{\nu_H}.
$$
For example the uncentered symmetric cycle has self-pairing $(T+K)/2$. Subtracting its identity and pair components removes $`1/D+\sum_{i<j}(s_{ij}-1)/D=S/D-2/D`$. For mixtures average the displayed coefficients.

### All six slots

Let $W_i$ swap $A_i$ and $B_i$ and put $X_i=W_i-I/D$, $X=X_1X_2X_3$. Write $\Omega$ for the completely depolarizing channel on all six slots. The average over $G_i$ projects independently onto $I,X_i$ on each pair. The squared norms of $X_i X_j$ and $X$ in the six-slot space are $h_2=D^2(D^2-1)^2$ and $h_3=(D^2-1)^3$. Acting next with the active channel gives the following full six-slot channel on any operator $M$.

```math
\begin{aligned}
 \mathcal E(M)=\Omega(M)
 &+\sum_{i<j}\lambda_{ij}\frac D\ell
     (Z_{ij}\otimes Z_{ij})\frac{\mathrm{Tr}(X_i X_j M)}{h_2}\\
 &+\left(\frac{\lambda_L}{\nu_L}L\otimes L+
         \frac{\lambda_H}{\nu_H}H_0\otimes H_0\right)
       \frac{\mathrm{Tr}(XM)}{h_3}.
\end{aligned}
```

Here and below omit the $H_0$ term at $D=2$. To see the coefficients, take partial trace over the active triple after multiplying by one active basis operator. The full swap sends $Y$ to $Y$ under this contraction, with no transpose. Centering kills any term with an identity at a required slot. Thus $X$ sends the full-support $L,H_0$ to their copies on the other side, and $X_iX_j$ sends $Z_{ij}$ to $D Z_{ij}$ from the unused active slot. No single-slot term survives.

## A uniform distinguishability bound

Write $-b\Omega\le\Phi\le b\Omega$ for order of completely positive maps. This requires the corresponding operator inequalities for every input with every auxiliary system. For $M\mapsto Y\mathrm{Tr}(ZM)$ with Hermitian $Y,Z$, one can use $`b=D^6\|Y\|_\infty\|Z\|_\infty`$. Indeed tracing a joint state against $Z$ bounds its auxiliary output between plus and minus $`\|Z\|_\infty`$ times the auxiliary marginal. Diagonalize $Y$ to obtain the stated inequality.

For each of the five nonconstant terms of the six-slot expression with its $\lambda$ removed, one may therefore use
$$
 b_p=\frac{D+1}{(D-1)^3},\qquad
 b_L=\left(\frac D{D-1}\right)^3\frac{3}{4\nu_L},\qquad
 b_H=\left(\frac D{D-1}\right)^3\frac{(1+3/D+2/D^2)^2}{\nu_H}.
$$
Here $`\|X_i\|_\infty=\|Z_{ij}\|_\infty=1+1/D`$, $`\|L\|_\infty=\sqrt3/2`$, and the triangle inequality suffices for $H_0$. For $D\ge6$,
$$
  D^2 b_p\le3,\qquad D^3 b_L\le3,\qquad D^3 b_H\le12,\qquad
  3b_p+b_L+b_H\le1/4.
$$
Each left side decreases in $D$ by writing the factors in $1/D$. For example $D^3/\nu_H=2/[(1-1/D^2)(1-4/D^2)]$. At $D=6$ the last sum is less than $0.226$.

For two alternatives $\mathcal E_\pm$, use differences of their eigenvalues to set

```math
 a=b_p\sum_{i<j}|\lambda_{ij}^+-\lambda_{ij}^-|
   +b_L|\lambda_L^+-\lambda_L^-|
   +b_H|\lambda_H^+-\lambda_H^-|.
```

Then $a\le1/2$, the channel difference $\mathcal D$ lies between $\pm a\Omega$, and the midpoint $\mathcal C$ is at least $3\Omega/4$. For $a>0$ the fixed maps $\mathcal C\pm\mathcal D/(2a)$ are completely positive and trace preserving. Selecting the first with probability $(1\pm a)/2$ and the second otherwise gives the required alternative exactly. An experiment with quantum storage and joint readout is therefore a postprocessing of independent biased coins. These simulating maps need not be ensembles of product unitaries. Both actual alternatives are such ensembles.

The relative probability difference on either coin outcome is at most $2a/(1-a)\le4a$. The second-moment test in [Cost](Cost.md) gives
$$
        n\ge\log((1-\delta)^2/\delta)/(16a^2)
$$
whenever the separation in means is strictly greater than $2\varepsilon$. This follows by bounding the second moment of the likelihood ratio of the coins by $(1+16a^2)^n$ and applying Cauchy–Schwarz to the event that the estimate favors the first alternative.

### The order and the commutator

Use the [repeated two-level blocks with phases summing to one](Cost.md) as the relative triples. With $r=\lfloor D/2\rfloor$ they have equal $s_{ij}$, equal $K+T$ and differences $-2r,2r$ in $K,T$. Only $\lambda_L$ changes, by $4r/\ell$. Equivalently the raw channel difference is
$$
        M\mapsto\frac{8r}{\ell^2}
               (L\otimes L)\frac{\mathrm{Tr}(XM)}{h_3}.
$$
For each experiment mix these two witnesses with respective first weights $(1\pm\theta)/2$. Choose $\theta=\varepsilon/r$ for $\Delta$, $2\varepsilon/r$ for either $K,T$, and $2D\varepsilon/r$ for $J$. These are at most $1/2$ and yield gaps $4\varepsilon$. Now $`a=b_L\,4r\theta/\ell`$ is $O(\varepsilon/D^6)$ for the first three targets and $O(\varepsilon/D^5)$ for $J$. The test proves the required lower orders. For $2\le D<6$ the binary choice of witnesses itself supplies the biased-coin bound with parameter $\theta$, enough since these dimensions are bounded.

### A memory separation at the critical precision

The following construction gives a larger fidelity gap than a single repeated qubit example. Let $s=D\bmod 2$. Consider three relative-triple experiments, with the hidden rotations and conjugations above understood.

* **Aligned.** Use three identities. Then $S=3D^2$, $T=d$, $K=D$ and $F=1$.
* **Orthogonal.** Use $I$, the diagonal matrix of successive $`D`$th roots of unity, and the cyclic shift by one slot. Then $S=T=0$ and $K=D\cos(2\pi/D)$ because the last two operators commute up to that phase. The aligned and orthogonal fidelities differ by at least $5/6$.
* **Negative triple product.** Use $I,B,B^\dagger$, with $B$ diagonal and the two phases $e^{\pm i\pi/3}$ occurring equally often except for one additional positive-angle entry in odd dimension. Each squared pair trace is $(D^2+3s)/4$. In fact $B^{-2}=-B$ and $`\mathrm{Tr}\,B=(D+i\sqrt3\,s)/2`$, giving $T=(-D^3+9sD)/8$ and $K=D$.

The positive witness mixes aligned and orthogonal experiments with aligned probability $p=(D^2+3s)/(4D^2)$. The negative witness is the third experiment alone. All three squared pair traces match in expectation. Consequently the pair coefficients cancel in the channel difference. Yet the positive minus negative fidelity gap is
$$
       g=\frac{D^2-s}{8(D^2-1)}
          +\frac{(1-p)D(1-\cos(2\pi/D))}{6\ell}
          >\frac18.
$$
The strict inequality matters at $\varepsilon=1/16$. It holds in odd dimensions as well because of the small phase in the orthogonal example.

**Even complete data on every proper subset of outputs leave a gap.** For these two witnesses the six-slot channel difference contains only $L\otimes L$ and $H_0\otimes H_0$ on the output. Tracing away any one of the six outputs therefore makes the channels identical, including on inputs entangled with a retained auxiliary system. A reader can choose a different omitted output on each fresh trial. With no measurement on that discarded output, all such data agree. The same obstruction holds if one input is independently maximally mixed, because $X$ has zero partial trace there.

Let $e_{\rm omit}(D)$ be the smallest worst-case absolute error on mean $F$ given the exact collection of all channels with one output discarded. The midpoint estimate above uses only four outputs, and the witnesses give
$$
    \frac1{16}<\frac g2\le e_{\rm omit}(D)
    \le\frac1{16}+\frac{11}{48(D^2-1)} .
$$
Hence the lost precision tends to $1/16$ even with unlimited data of this kind. This statement concerns which outputs can be observed jointly in a single trial.

For $\varepsilon\le1/16$, mix the two witnesses with first probabilities $(1\pm16\varepsilon)/2$. The gap is strictly above $2\varepsilon$ and $a\le32\varepsilon(b_L+b_H)=O(\varepsilon/D^3)$. For $1/16<\varepsilon\le1/4$ mix the positive witness with weight $\beta=3\eta$ of aligned, and the negative witness with the same weight of orthogonal. The gap is strictly above
$$
       (1-\beta)/8+5\beta/6\ \ge\ 2\varepsilon .
$$
The three pair coefficients now differ by at most $2\beta$ each, while the two full-support coefficients differ by at most 2. Hence $a=O(D^{-3}+\eta D^{-2})$. Since $\varepsilon$ in this second case is bounded away from zero, the two tests give exactly the announced lower order. For $2\le D<6$ use aligned and orthogonal alone with first probabilities $(1\pm3\varepsilon)/2$. Their gap is at least $5\varepsilon/2$, and the binary choice gives a lower count of order $\varepsilon^{-2}\log(1/\delta)$ by the same second-moment argument, with probability ratio bound $24\varepsilon$.

The [finite precision theorem](Limit.md) tightens this bound and gives the exact error in every even dimension. The [odd-dimensional proof](Odd.md) completes all dimensions.

## What the checks establish

The [script](movingcost.py) independently uses the full permutation Gram matrix, including its degeneracy at $D=2$, to compare direct trace tables and the diagonal decomposition for five example triples in dimensions 2 through 7. It verifies every one of the eight surviving pair-input directions at $D=2,3$. Both witness gaps and the order constants are checked separately. The general proof is on paper. These tests are calculations on ideal quantum channels, with no claim of experimental calibration or a fundamental precision limit outside the stated access model.
