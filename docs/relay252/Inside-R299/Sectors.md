[Reading edition](../README.md) · [R299 overview](../R299.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R299/Sectors.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R299/index.html)

# How long can one binary population look fully mixed?

Daniel John Murray · Bounded Observer · R299 · 27 December 2026 UTC

[Guide](README.md) · [Calculation](../../../papers/relay-2026-12-28/Inside-R299/sectors.py) · [Results](../../../papers/relay-2026-12-28/Inside-R299/sectors.txt)

A three-state closed room can return exactly the population of a fresh uniform reset at one, two, three and four steps. Five such readings are impossible in that room, no matter which constant unitary is used. At larger sizes, a 48-state construction gives **63 consecutive reset readings**, then a perfect return. The input is uniform within a chosen sector. Each trial ends in a single binary measurement.

## 1. The resource being counted

Take complementary projectors $P,Q$ of ranks $n,m$ in dimension $D=n+m$. Write $p=m/D$. Repeat one fixed unitary $U$ without intervention and ask whether the final state lies in $Q$. For $B=Q-pI$ the centered correlation is

$$
c_k=\frac{\mathrm{tr}(B U^k B U^{-k})}{D p(1-p)} .
$$

The probabilities from $P/n$ and $Q/m$ are $p(1-c_k)$ and $p+(1-p)c_k$ respectively. Thus either uniform start tests the same requirement $c_1=\cdots=c_N=0$. This is the fully mixed special case of R298, with an isolated reversible imitation in place of its repeated channel.

There is no control program changing $U$ with the step. One can use a static Hamiltonian by taking an eigenphase logarithm. The horizon counts repeated calls or a final read at an agreed whole tick. No independent clock is required to drive the sequence. An instrument that decides when to read or certifies the spacing of those ticks requires separate accounting.

The $N+1$ translates $U^j B U^{-j}$ for $0\le j\le N$ are mutually orthogonal. In an eigenbasis of $U$ they have a common diagonal and at most $D(D-1)$ off-diagonal coordinates. In particular $N\le D(D-1)$. The same argument rules out an unlimited exact imitation. R243 counts a coherent round trip, and R295 concerns near-zero **return** at specified times. Here it is the deviation from the mixed population that vanishes.

## 2. A stronger bound for the two-to-one room

For $m/n=1/2$, so $p=1/3$, the bound improves to

$$
\boxed{N\le D(D-1)-2.}
$$

**Proof.** Put $K=D(D-1)$. Suppose the first $K-1$ correlations vanish. Write $u_i$ for the eigenvalues of $U$. The phase $u_i/u_j$ has weight $|B_{ij}|^2/[Dp(1-p)]$, adding contributions at equal phases. By R298 these form a probability law with moments $c_k$. The monomials $1,z,\ldots,z^{K-1}$ are orthonormal, so the number of distinct occupied phases is $K$ or $K+1$.

* With $K$ phases the weighted evaluation matrix is square unitary. Row norms force equal weights. Row orthogonality makes every ratio of distinct phases a nontrivial $`K`$th root of unity. The support is a rotated set of all $`K`$th roots. It contains 1. Otherwise all $K$ ordered off-diagonal ratios occur and the product $(u_1/u_2)(u_2/u_3)=u_1/u_3$ forces the rotation itself into the root group.
* With $K+1$ phases all ratios occur and are distinct off the diagonal, and 1 is occupied. Their monic root polynomial $R$ has real coefficients by inversion symmetry and constant term $-1$ by pairing. For $2\le j\le K-1$, integrating $z^{-j}R(z)$ isolates the coefficient of $z^j$ and gives zero. Inversion symmetry therefore gives

$$
R(z)=z^{K+1}+a z^K-a z-1 .
$$

  Take $x=u_1/u_2$, $y=u_2/u_3$. All of $x,y,xy$ are roots different from 1. Multiplying $z^K(z+a)=1+az$ for the first two roots and using the third gives

$$
a(1-a)(x-1)(y-1)(xy-1)=0.
$$

  At $a=1$ the root $-1$ repeats since $K$ is even. Thus $a=0$. All $`(K+1)`$th roots occur, with uniform weights by Fourier inversion, since the missing moment at $K$ is the conjugate of the first.

In both cases each occupied phase has weight at most $1/K$ and 1 has positive weight. Write $v_i=Q_{ii}$. Its diagonal contribution satisfies

$$
\sum_i(v_i-p)^2\le Dp(1-p)/K=2/[9(D-1)]\le1/9 .
$$

Every $v_i<2/3$ since equality would exhaust the variance and violate $\sum_i(v_i-p)=0$. Yet $Q^2=Q$ gives

$$
v_i(1-v_i)=\sum_{j\ne i}|Q_{ij}|^2
\le(D-1)Dp(1-p)/K=p(1-p).
$$

Consequently $v_i\le p$ for all $i$, so all equal $p$. The phase 1 then has zero weight because the eigenvalues of $U$ must be distinct. Indeed a repeated eigenvalue would leave at most $`1+(D-1)(D-2)<K`$ phases. This is the contradiction.

**Attainment in dimension three.** Use $U=\mathrm{diag}(1,\omega,\omega^2)$ for a primitive fifth root $\omega$. Let $Q$ project onto $(\sqrt a,\sqrt b,\sqrt c)$ where

$$
b=\frac{1-\sqrt{7/15}}2,\qquad a+c=1-b,\qquad ac=2/15 .
$$

Both remaining weights are positive real by the quadratic formula. The squared return amplitude has Fourier coefficients $ab+bc=ac=2/15$ at each nonzero frequency modulo five. Its value is one at zero and $1-5(2/15)=1/3$ at every other residue. This proves the four-step optimum.

## 3. Building long horizons without a schedule

Take any reduced fraction $p=r/d$. Let $b$ be a prime admitting $d$ mutually unbiased bases in dimension $b$. An odd prime at least $d$ suffices. The bases with columns $b^{-1/2}\exp(2\pi i(ix^2+yx)/b)$ indexed by $y$ use $i=0,\ldots,d-1$ and rows $x$ modulo $b$. Orthogonality within one basis follows by summing characters. Between bases, square the absolute value of the quadratic sum and group by row difference. Every nonzero difference leaves a nonconstant linear character summing to zero, giving squared overlap $1/b$. For $d=3$ one may also take the three qubit bases of $X,Y,Z$ at $b=2$.

For an integer $L\ge1$ set

$$
T=b^{dL},\qquad h=b^{(d-1)L},\qquad D=dh.
$$

On $d$ blocks of size $h$, take $Q=\Pi\otimes I_h$ with $\Pi$ projecting onto $r$ columns of the $d$-point Fourier matrix, so $\Pi_{ii}=p$. Use $U=\bigoplus_i U_i$. Give $U_i$ the eigenbasis obtained by tensoring $(d-1)L$ copies of basis $i$. Two different block bases have squared overlaps $1/h$.

Assign eigenvalues $\exp(2\pi i a/T)$ in block $i$ to all base-$`b`$ integers $`0\le a<T`$ with digits at positions $j\equiv i\pmod d$ fixed to zero, numbering from the units place. All other digits vary independently. There are $h$ such integers. Set $f_i(k)=\mathrm{tr}(U_i^k)/h$. For $`1\le k<T`$, write $k=b^v k'$ with $b$ not dividing $k'$. In every block except one, digit $dL-1-v$ varies freely and its geometric sum makes $f_i(k)=0$. Thus for distinct blocks

$$
\mathrm{tr}(U_i^k U_j^{-k})=h f_i(k)\overline{f_j(k)}=0 .
$$

The diagonal blocks of $B$ vanish. Each remaining term in the correlation numerator is a multiple of one such trace. This gives exact imitation through $T-1$ and $U^T=I$. For the two-to-one room, rounding up $T=8^L$ gives $D<12(N+1)^{2/3}$ for any requested $N\ge1$. For equal ranks the same method has order $\sqrt N$, matching the dimension lower bound in power.

**Where this construction is optimal.** Require the stronger pairwise condition $f_i(k)\overline{f_j(k)}=0$ at every $`1\le k<T`$, with equal block sizes and $`T`$th-root spectra. For each $s=1,\ldots,dL$ at least $d-1$ blocks have a vanishing sum at $k=T/b^s$. Their integer polynomials counting eigenphase multiplicities are divisible by the cyclotomic polynomial $\Phi_{b^s}$, irreducible by Eisenstein after translating by 1. Some block therefore contains at least $(d-1)L$ distinct such factors. Evaluating their product at 1 gives $b^{(d-1)L}\mid h$. The construction attains this bound. General coherent rooms need only a weighted sum of traces to vanish. For $p=1/3$ the gap between the unrestricted powers $1/2$ and $2/3$ remains open here.

## 4. If the room must signal when to look

An autonomous power law and a readable internal alarm have different costs. Suppose a fixed effect must give zero probability at ticks $0,\ldots,N-1$ and certainty at tick $N$, for either uniform start. This requirement concerns the undisturbed evolutions at those ticks. The alarm can be read without disturbance when its result is certain.

Let a clock register of dimension $C$ start in one blank pure state. The two initial supports together span a $D$-dimensional space $S$. For any fixed joint step $W$, the space $W^N S$ must lie in the eigenvalue-one space of the effect and all preceding translates in its kernel. By reversing common powers, $S,WS,\ldots,W^N S$ are therefore mutually orthogonal. Hence $CD\ge(N+1)D$. A cycle of $N+1$ clock labels advanced in parallel with $U$ attains this bound. With just the $P/n$ start the same argument gives $CD\ge(N+1)n$.

Thus the bare room cannot also announce an exact deadline from those same preparations. With the clock one can test $Q$ conditioned on label $N$. This accounts for the timing register under an exact whole-tick specification, leaving continuous readout and detector dynamics outside the count.

## 5. The price of keeping the outputs

The room above can be regarded as a $d$-state signal and a uniform private register of size $h$. The binary question acts only on the signal. Now ask for a fresh **completely depolarizing channel** on that signal under arbitrary interventions for $N$ uses. Send halves of $N$ maximally entangled pairs, retaining all references and outputs. The ideal joint state is maximally mixed of rank $d^{2N}$. A unitary simulator with private dimension $H$ initially of rank $s$ leaves laboratory rank at most $Hs\le H^2$, by purification. Hence $H\ge d^N$. A cyclic queue of $N$ uniform $d$-state registers, exchanging one with the signal and rotating the queue by the same permutation every time, attains it. This counts the active memory and leaves its purification inaccessible.

That stronger demand changes the experiment. The two populations alone never certify a depolarizing channel. Even an immediate test from a nonuniform input can give different information. [Mixed](Mixed.md) treats a separate intervention target, dephasing.
