# Can the same source be prepared without knowing the overlap?

**R352 companion · Access to the two detectors**  
[Full-control benchmark](Blank.md) · [Source](../Inside-R352/Source.md) · [Replay](access.py) · [Results](access.txt)

**One blank bit suffices to approach the best coverage allowed by coherent detector reflections, without ever supplying the overlap.** At the two-copy dimension this approaches the full-control benchmark for every fixed overlap strictly below one. There is a discontinuity at one. Ordinary private gate words alone leave the two coverages unchanged.

## 1. Separate the operations

Use the exact two frames of R352 with rank-$`n`$ projections $P,Q$, $PQP=c^2P$, $QPQ=c^2Q$ and $d\ge2n$. Start from $I/d$ with one pure register. Absorb every preparation step into one joint unitary, then discard the register. Write $w$ for the smaller of the two coverages.

Each tested gate preserves both frame spaces and therefore commutes with both projections. This remains true for memory-controlled versions and memory-only gates with the projections extended by identity. With only these operations **both coverages stay at $n/d$**, for any register size. More generally a single output state chosen independently of both frame orientations cannot improve the worst case. Averaging the first projection over common coordinate permutations and sign changes gives $(n/d)I$ at fixed $c$.

Now supply coherent controlled reflections $R=2P-I$ and $S=2Q-I$ and arbitrary one-qubit gates. This is additional access. For example a controlled phase reversal at one return detector, conjugated by exact inverse and forward frame words, marks one axis. Multiply such reversals over the orthogonal axes to obtain $I-2P$. Correct the overall sign on the controlling branch. Repeat for $Q$. A destructive detector record by itself supplies neither a coherent mark nor the inverse gates.

All these operations preserve the span of both frames. At $c<1$ it contains mass $2n/d$, and $(P+Q)/2$ has largest eigenvalue $(1+c)/2$ there. At $c=1$ the span collapses to rank $n$ and its mass is fixed. Thus

```math
w\le W(c)=
\begin{cases}
(n/d)(1+c),&0\le c<1,\\
n/d,&c=1 .
\end{cases}
```

The inaccessible complement explains the difference from [Blank](Blank.md) for larger apparatuses. At $d=2n$ and $`0<c<1`$, even one blank qubit permits a strict majority with sufficiently accurate control. With no blank the initial state stays uniform.

## 2. A common sequence for unknown overlap

Use the normalized sums and differences of paired frame axes as coordinates. In each of the $n$ identical two-dimensional blocks, with the usual Pauli matrices $X,Y,Z$ and $s=\sqrt{1-c^2}$,

$$
R=cZ+sX,\qquad S=cZ-sX,\qquad A=(R+S)/2=cZ,\quad B=(R-S)/2=sX .
$$

At zero choose any pairing and at one append $n$ orthogonal directions to the shared frame. These are proof coordinates. The circuit sees only the two controlled reflections. The first tensor factor below is the block and the second is memory.

Let $C_R$ apply $R$ when the bit is one. Then $C_R(I\otimes X)C_R=R\otimes X$. Conjugating memory rotations therefore implements the Hamiltonians $R\otimes X,S\otimes X$ with either sign. Their sums and differences generate $A\otimes X,B\otimes X$ in the limit. All limits here are uniform in $c$ at each fixed polynomial degree. Indeed for bounded skew generators $F,G$, products of short exponentials add their generators to first order. The group commutator at step $t$ is $I+t^2[F,G]+O(t^3)$. Repeating with steps proportional to $1/L$ for sums or $1/\sqrt L$ for commutators gives the desired exponentials as $L$ grows. The Taylor remainders are uniform on these bounded families. Finite nested products can be approximated to any fixed accuracy by telescoping their unitary errors.

Twice bracketing the skew generator of $B\otimes X$ with that of $A\otimes X$ multiplies it by $-4c^2$. Exchanging them gives $-4s^2$. Consequently the available limits include Hamiltonians $aZ\otimes X,bX\otimes X$ with

```math
p_N(x)=\sum_{j=0}^N 4^{-j}\binom{2j}{j}x^j,\qquad
a=c\,p_N(s^2),\qquad b=s\,p_N(c^2).
```

One more bracket gives $abY\otimes I$ up to a known factor. Since $RYR=-Y$, conjugation by $C_R$ changes $Y\otimes I$ into $Y\otimes Z$. A fixed memory rotation takes $Z$ to $Y$. Hence the same instructions at every overlap approximate

$$
V_N=\exp(-i\pi b X\otimes X/4)\exp(-i\pi ab Y\otimes Y/4).
$$

On inputs $|00\rangle,|10\rangle$ the two rotations mix the even and odd parity pairs through angles $\pi b(1-a)/4$ and $\pi b(1+a)/4$ respectively. Discarding memory leaves a diagonal block from the uniform mixture. Its $Z$ expectation is the product of sines below. Both coverages equal

$$
w_N=\frac nd\left[1+c\sin(\pi b/2)\sin(\pi ab/2)\right].
$$

The binomial series for $(1-x)^{-1/2}$ gives $0\le a,b\le1$ and both increase to one at every $`0<c<1`$. At zero and one the formula already equals $W(c)$. The convergence is uniform on every $[0,1-\delta]$ with $\delta>0$, by uniform series convergence away from the endpoints and the factor $c$ near zero. Taking circuit error tending to zero gives **one sequence of finite programs** converging pointwise to the upper bound. The construction requires no state resets, measurements, estimate of $c$ or external randomization.

## 3. Why the endpoint costs unbounded access

For a fixed finite program, hold $P$ still and rotate $Q$ toward it with $`\|Q-P\|=\sqrt{1-c^2}`$. Use the tensor-copy example of R352 so that all common gates stay fixed. Replacing each of $L$ controlled calls to $S$ by a controlled $R$ changes the total unitary in operator norm by at most $2L\sqrt{1-c^2}$. At coincidence the first coverage is $n/d$. Its change is bounded by the same norm, by purifying the input and bounding the distance between the two output rays. Thus no finite program reaches the ceiling for every overlap. No sequence can converge uniformly up to one. This obstruction concerns a common program without overlap data.

## 4. If rejection is allowed

With an additional heralding measurement a three-level register can implement the successful branch $K=(P+Q)/2=I/2+R/4+S/4$. Prepare register amplitudes $(1/\sqrt2,1/2,1/2)$, apply the three controlled alternatives and test for the same register state. Require $j\ge1$ consecutive successes with fresh blanks. With $u=(1+c)/2,v=(1-c)/2$, the success probability and both conditional coverages are

$$
p_j=(n/d)(u^{2j}+v^{2j}),\qquad
w_j^{\rm cond}=\frac{u^{2j+1}+v^{2j+1}}{u^{2j}+v^{2j}}.
$$

The deficit from $u$ is at most $c(v/u)^{2j}\le c e^{-4jc}\le1/(4ej)$. Rejection can be expensive. At zero overlap the success probability is $(n/d)2^{1-2j}$. At coincidence it is $n/d$ with perfect conditional coverage.

**Circularity check.** These preparations consult both physical detectors on a common system. Even the single-filter success rate $n(1+c^2)/(2d)$ contains the transfer parameter. They are ways to create evidence using additional interactions. They cannot turn the original private records into evidence that two copies coincide.

Run **python -B access.py** with NumPy. The replay checks the partial swaps and heralding formulas. For $N=0$ it also approximates the two exponentials using genuine controlled reflections, symmetric splitting and paired commutators at opposite steps. At 13,826 calls the largest coverage error over 101 sampled overlaps was below $10^{-4}$. The sample gives no optimal call count or physical validation.
