# Learning a quantum step from one return detector

**Daniel John Murray · Bounded Observer · R349 · 29 December 2026 · Research draft**

[PDF](Port.pdf) · [Guide](README.md) · [Lean theorem](Port.lean) · [Algorithm](Algorithm.md) · [Limits](Limits.md) · [Verification](Checks.md)

## 1. When can a finite record be enough?

An observer at a single opening can launch a signal, change its phase at that opening between ticks and ask whether it came back. Each trial ends in one bit. The experiment never reads a complex amplitude, skips a tick or compares two different elapsed times in superposition.

**Result.** Assume a repeatable unitary step, one prepared ray and exact probabilities for the available experiments. If the orbit of that ray spans $d$ dimensions, the probabilities through

```math
H=\max\{d,d(d-1)\}
```

ticks determine the step on that span up to a unitary identification and one phase per tick. They determine every later return probability under the same controls. The observer can discover when to stop without knowing $d$. If the one-tick amplitude is nonzero, $d$ ticks suffice. In general the quadratic order is necessary.

The dimension here counts independent directions the launch can reach. A larger system can contain additional motion invisible to every experiment in this paper. This distinction matters for a physical observer trying to infer its own surroundings.

**Scope.** Exact probabilities are ideal data. The duration bound does not limit the number of trials needed to estimate them. A numerical rank decision can fail, even in two dimensions.

## 2. What the observer has to supply

Let $v$ be a unit vector, $P=|v\rangle\langle v|$ and $U$ the step. After any of the first $t-1$ steps, allow the local plate $D_z=I+(z-1)P$, with $z$ one of $1,-1,i$. Define

$$
f_t(\mathbf z)=\langle v|U D_{z_{t-1}} U\cdots D_{z_1}U|v\rangle,
\qquad p_t(\mathbf z)=|f_t(\mathbf z)|^2 .
$$

Only $p_t$ is supplied. Write $\mu_t=\langle v|U^t|v\rangle$ and $\mu_0=1$. The plate acts coherently. Measuring after each step would change the experiment. The orientation of the quarter turn is calibrated relative to the rest of the system. With only real signs, complex conjugating the entire apparatus preserves every reading.

**Link to the founding law.** The finite representation in the Bounded Observer programme gives a matrix trace $F$ under its stated conditions. Suppose the representation contains an accessible projection $P$ with $F(P)=1$. Then it has rank one. Filtering the normalized trace state on $P$ succeeds with probability $1/F(I)$. Conditional on success, the return for a unitary word $W$ has probability

```math
\frac{F(PW^*PWP)}{F(P)}=|\langle v|W|v\rangle|^2 .
```

This calculation uses the linear extension of the trace to operator combinations. Formally $P=(D_i-I)/(i-1)$. The ability to prepare that ray, apply the plates, count ticks and retain an outcome is additional physical input. The trace formula alone supplies none of this apparatus.

**Relation to R348.** The previous argument started with complex comparisons of equal-length histories. Here a smaller family of coherent comparisons is recovered from intensities. The controls and the preparation have changed. There is no claim to reconstruct the entire R348 algebra from one detector.

## 3. Recovering interference even at zeros

Fix every plate except the one after step $j$. Expanding that plate gives $f_t=A+zD$. Because $P$ has rank one, $D$ is the product of the shorter amplitudes to the left and right of the cut. Thus $|D|^2$ is already known. If $p_+,p_-,p_i$ denote the three readings on this line, direct expansion gives

$$
D\overline A=\frac{p_+-p_-}{4}
 +\frac{i}{4}(p_++p_--2p_i).
$$

Now $|A|^2=(p_++p_-)/2-|D|^2$. These numbers give every product $f_t(x)\overline{f_t(y)}$ along the line.

**A zero does not break the comparison.** Join two nonzero programs when they differ at just one cut. The resulting graph is connected. To prove this, take two programs with the same initial settings up to some cut. Holding the rest of either program fixed, the amplitude is affine in the next setting. Each line has a nonzero value, so each forbids at most one of the three choices. There is a common choice keeping both amplitudes nonzero. Change to that setting on both sides and repeat with the longer common prefix. Induction ends when the programs agree.

At a nonzero intermediate program with amplitude $b$, compose edge products by

$$
a\overline c=\frac{(a\overline b)(b\overline c)}{|b|^2}.
$$

Products involving a zero endpoint are already known. Thus the entire table of amplitudes at duration $t$ is fixed up to a single common phase. The identically zero table requires no choice.

**Formal result.** Counts349.counts\_determine\_overlaps proves this step in Lean for linear dynamics with one input and one linear output. Neither invertibility nor finite dimension is needed for this part.

## 4. Why all durations share one phase convention

Expand each plate in $x_j=z_j-1$. The amplitude is affine in each variable. Choosing a set of cuts partitions the duration into positive lengths $k_1,\ldots,k_s$. Its coefficient is exactly

$$
\mu_{k_1}\mu_{k_2}\cdots\mu_{k_s}.
$$

Repeated differences at $x_j=0,-2$ recover these coefficients. All carry the same unknown phase for that duration.

Consider two candidate machines. For each nonzero moment through $n$ write $`r_j=\mu'_j/\mu_j`$. Bare probabilities give $|r_j|=1$ and the same zero set. For two such indices $j,k$ let $g=\gcd(j,k)$. At duration $jk/g$ compare the coefficient for repeated blocks of $j$ with the one for repeated blocks of $k$. This gives

$$
r_j^{k/g}=r_k^{j/g}.
$$

**Compatibility.** Let $h$ be the greatest common divisor of the nonzero indices and choose integers $b_j$ with $\sum_j b_j j=h$. Set $q=\prod_j r_j^{b_j}$. Raising each pair relation to $g/h$ gives

$$
q^{k/h}=\prod_j r_k^{b_j j/h}=r_k .
$$

Any unit root $z$ with $z^h=q$ works simultaneously for all indices. Consequently $`\mu'_k=z^k\mu_k`$ through $n$, including zeros. Empty support needs no restriction. Conversely replacing $U$ by $zU$ multiplies a whole program by $z^t$ and leaves its probability unchanged.

For unequal $j,k\le n$ the required duration never exceeds $n(n-1)$. If $\mu_1\ne0$, comparing only with repeated blocks of length one suffices. The Lean proof implements coefficient comparison by closure under multiplying two shorter derived expressions at a cut. It needs no numerical root choice.

## 5. The first dependence is a stopping rule

At stage $n$ gather the required tables, recover the moments up to phase and form the Gram matrix

$$
G_{ij}=\langle U^i v|U^j v\rangle=\mu_{j-i},\qquad 0\le i,j\le n,
\qquad \mu_{-k}=\overline{\mu_k}.
$$

Changing phase conjugates this matrix by a diagonal unitary and preserves its rank. At the first singular stage, $U^n v$ is in the span of the earlier vectors. Solve for its coefficients $c_j$ using the first $n$ columns. Applying any further power of $U$ gives

$$
U^{k+n}v=\sum_{j=0}^{n-1}c_jU^{k+j}v,
\qquad
\mu_{k+n}=\sum_{j=0}^{n-1}c_j\mu_{k+j}.
$$

Hence the span is invariant and $n=d$. Conversely a finite orbit span guarantees such a stage. Any other model matching the original probabilities has the same Gram matrix after the phase correction. The last diagonal entry ensures the residual vector has norm zero in that model too. The same recurrence fixes all later moments. Expanding the plates fixes all subsequent experiments, even with other known phases.

The linear map identifying corresponding orbit vectors preserves inner products and intertwines the steps after phase adjustment. It extends to a unitary between the two cyclic subspaces. No part of the argument constrains an orthogonal summand never reached from the input.

**Formal boundary.** Port349.predict in Lean takes exact agreement through the stated horizon and a dependence in one model. It proves equality of all later Gram entries after phase adjustment and equality of every three-setting probability. The theorem permits isometries of different ambient dimensions. The search for a dependence, the shorter schedules and numerical implementations are separate arguments.

## 6. Why a quadratic wait can be necessary

Take two cyclic shifts of coprime lengths $p,q\ge2$ with phases $x,y$ acquired on a complete circuit. Launch at their origins with weights $w$ and $1-w$. The moments are

```math
\mu_k=w\,\mathbf1_{p\mid k}x^{k/p}+
(1-w)\,\mathbf1_{q\mid k}y^{k/q},
```

where each term is used only when its exponent is integral. Below $pq$ the equation $ap+bq=t$ has at most one nonnegative integer solution. Every contributing path in any plate expansion therefore has the same phase $x^a y^b$. No settings, even arbitrary phase angles, reveal the relative circuit phase sooner.

At the first meeting, only pure circuits contribute. Summing their possible cuts gives

```math
\begin{aligned}
f_{pq}={}&w x^q\prod_{j=1}^{q-1}(1-w+w z_{jp})\\
 &+(1-w)y^p\prod_{j=1}^{p-1}(w+(1-w) z_{jq}).
\end{aligned}
```

Set $w=1/2$ and $x=1$. Compare $y^p=-1$ with $y^p=i$. The unmodified return probabilities are zero and $1/2$. Both devices have cyclic dimension $p+q$ because the two sets of eigenvalues are disjoint and each eigenmode has nonzero weight. Taking consecutive lengths gives $pq=(d^2-1)/4$ for odd $d$.

For $y^p=i$ versus $-i$ the bare probabilities agree. A single quarter turn at step $p$ gives probabilities $5/8$ and $1/8$. This also exhibits information missing from real signs alone.

## 7. A local question about an entire network

A distinct experiment connects the result to geometry. Consider one real scalar wave on the complete graph of four vertices. Use an oriented incidence matrix $B$ and the step generated by

```math
H=\begin{pmatrix}0&B^\top\\ B&0\end{pmatrix},
\qquad U=\exp(-i\pi H/6).
```

Prepare and detect on the same bond $e$. Two additional marked bonds $f,g$ are available for sign flips. The three form either a star or a triangle. Every pair looks alike under relabelling. Wait two ticks, flip $f$, wait three, flip $g$, wait two, and read $e$.

**Prediction.** Write $\Pi=BB^\top/4$. Since the nonzero singular values of $B$ are two, the bond block after $t$ steps is $I-(1-\cos(\pi t/3))\Pi$. Expanding the two flips gives

$$
A=\frac9{16}-18s,\qquad s=\Pi_{ef}\Pi_{fg}\Pi_{ge}=\pm\frac1{64}.
$$

The sign is positive for the star. The return probabilities are $81/1024$ and $729/1024$. Under this two-layout promise the probability predicts a change never made during the test. Doubling the marked weights changes the weighted spanning-tree sum by a factor

```math
\det(I+\Pi_{\{e,f,g\}})=\frac{99}{32}+2s
=\frac{101}{32}-\frac{\sqrt{p_{232}}}{9}.
```

The sum goes from 16 to 50 or 49. The accompanying Local and Web notes give the general inverse under a band and visibility restriction, and a counterexample with an invisible bond. This example supplies a wave generator and two extra contacts. It demonstrates how an assumed geometry can be probed. It does not derive that geometry.

## 8. What an internal observer still needs

The result separates exact identification, experimental precision and physical realization. In 25 simulated devices the adaptive procedure predicted 1,250 later programmed probabilities within the stated tolerance. These are tests of an implementation against known matrices. No measurements of a natural system enter this result.

**Two failures.** A two-frequency system fools a numerical rank threshold after one tick. Its forecast of almost certain return at tick 32,768 is wrong. A separate nine-frequency system has a well-conditioned orbit basis yet almost no interference in short tests. In the latter example, repeated sign changes can amplify a specified difference. One simulated comparison takes 5,697 ticks and 1,262 sign changes. Longer coherent access is a physical cost.

**What has been assumed?** The proof needs a stable step, a reproducible starting state, coherent local changes and an observer able to distinguish and store the outcomes. It says how far those resources reach. It leaves open how they are sustained in the world being inferred and which world dynamics actually produce them. Even complete predictive knowledge at one contact cannot exclude all additional degrees of freedom.

**Related work.** Monitored recurrence and first-arrival amplitudes are treated by Grünbaum and colleagues [1]. Here the intervening operations are coherent plates. Burgarth and colleagues [2] infer couplings of a specified spin chain from one end. Here the inference target is the cyclic step of an otherwise unspecified unitary. These precedents motivate the comparison. No priority claim is made.

[1] F. A. Grünbaum, L. Velázquez, A. H. Werner and R. F. Werner. [Recurrence for discrete time unitary evolutions](https://arxiv.org/abs/1202.3903).

[2] D. Burgarth, K. Maruyama and F. Nori. [Coupling strength estimation for spin chains despite restricted access](https://arxiv.org/abs/0810.2866).
