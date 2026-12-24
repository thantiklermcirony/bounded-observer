[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R120/Finite/Build.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Constructing the reader and returning the signal

[Experiment](README.md) · [Lower bounds](Bound.md) · [Checks](../../../../papers/records-2026-12-25/Inside-R120/Finite/check.py)

Write $X=\sqrt N$. Frequency $x$ lies in $`\{\sqrt n:1\le n\le N\}`$. Settings are chosen before the placement. For background on using interference to read phases see [Cleve, Ekert, Macchiavello and Mosca](https://arxiv.org/abs/quant-ph/9708016).

## 1. A finite phase measurement

Prepare equal amplitude on $d$ program states with areas $0,\Delta,\ldots,(d-1)\Delta$. In a $J$ eigenstate with eigenvalue $s x$, the program acquires phase $s\Delta x$ per step. Use the effects $`|y\rangle\langle y|\,dy/(2\pi)`$ where $|y\rangle=\sum_{j=0}^{d-1}e^{-ijy}|j\rangle$. Integration gives the identity. Integrate over the two or three decision regions first, so no continuous register is needed.

Circular error has density $F_d(u)=|\sum_{j=0}^{d-1}e^{iju}|^2/d$ relative to $du/(2\pi)$. From $|\sin(u/2)|\ge |u|/\pi$ for $|u|\le\pi$,

```math
 \Pr(|u|\ge r)\le \pi/(dr),\qquad 0<r\le\pi .
```

Reading the sign of $\sin y$ gives an odd mean at incident phase $\theta$,

```math
 R_d(\theta)=\frac4\pi\sum_{\substack{1\le j<d\\j\ {\rm odd}}}
           (1-j/d)\frac{\sin(j\theta)}{j}.
```

This follows by integration against the finite density. In particular $`\int_0^u R_d(\theta)\,d\theta\ge0`$ for every $u>0$, since each integral contains a positive multiple of $1-\cos(ju)$.

## 2. Covering a chosen part of the band

Fix $0<\delta<1/8$. For an interval $[a,b]\subseteq[1,X]$ choose $\Delta$ uniformly in $[0,\pi/(2b)]$ and $d=\lceil 2 b/(a\delta^2)\rceil$. At every positive frequency the expected contrast is nonnegative by the last integral. For $a\le x\le b$, the phase magnitude is uniform from zero to $\pi x/(2b)$. With probability at least $1-\delta$ it is at least $\delta\pi a/(2b)$ and at most $\pi/2$. The tail estimate then gives error at most $\delta$. Total error is at most $2\delta$.

Replace the randomization by equal weights on $P>2\delta^{-2}\log(2N)$ independent draws. At any frequency the probability that the empirical mean contrast falls below expectation by more than $\delta$ is at most $\exp(-P\delta^2/2)$. Indeed, for a variable in $[-1,1]$ the log centered moment generating function has second derivative equal to a tilted variance at most one. Integrate twice, use independence and optimize the exponential tail bound. Sum over the $N$ possible frequencies to obtain a fixed list with contrast at least $1-5\delta$ inside the interval and at least $-\delta$ elsewhere. Direct sums of programs and their effects implement mixtures in a single controlled exchange, counting all branch areas and choice labels.

For a split interval $[1,b]\cup[a,X]$ with $b\le a/4$, use that finite program on the lower interval. Independently add an upper register with $\Delta=\pi/(2X)$ and $d=\lceil8X/(a\delta)\rceil$. Use the sum of both area operators on the product space. The evolution factors conditional on the exchange eigenstate. Read the upper register first. If $|y|<\tau=\pi a/(4X)$ use the lower answer. Otherwise give the sign of $\sin y$. This is a single binary effect.

* At $x\ge a$ the upper phase magnitude is between $2\tau$ and $\pi/2$. It decisively reports correctly except with probability at most $\delta$.
* At $x\le b$ the upper phase magnitude is at most $\tau/2$. It passes the choice to the lower register with probability at least $1-\delta$.
* Between those bands an incorrect decisive upper answer requires an error of at least $\tau$. The lower register is independent conditional on $x,s$.

Hence contrast is at least $1-7\delta$ on the union and at least $-2\delta$ elsewhere. All the responses remain odd in signed frequency.

### A finite-grid pitfall

The transcript includes a deterministic alternative for small tests. Replace the uniform distribution on $[0,\pi/(2b)]$ by $P$ equally spaced midpoints. For harmonic $j$ in the response set $u=j x\pi/(4bP)$. Summing its sine over the midpoints gives
$$
 2\sin u\sum_{l=0}^{P-1}\sin((2l+1)u)=1-\cos(2P u).
$$
The identity telescopes by the cosine addition formula. Thus $P\ge dX/(4b)$ suffices for nonnegative contrast throughout the full band, since every $`0<u<\pi`$. This count may grow too fast to obtain the asymptotic bound. With $X=64$, $d=48$, $[a,b]=[1,2]$, choosing only 32 midpoints gave contrast as low as $-0.09943$ outside the interval. The longer lists used for the six cyclic windows in the script avoid this aliasing. The statistical construction above requires a good list, not just any list of the indicated size.

## 3. Matching the fixed-pointer lower bound

Set $B=\lceil\log X\rceil$, $\delta=1/(8B)$ and $m=\lceil\eta B\rceil+1$. For sufficiently large $N$ we have $`m<B`$. Divide $[1,X]$ into $B$ equal intervals on a logarithmic axis. Uniformly choose a cyclic start and cover $m$ successive intervals. At least $m$ choices cover each point including the endpoints. A choice crossing the end gives two intervals separated by ratio $X^{1-m/B}$ tending to infinity, as needed above. Include the starting label in the program.

The average contrast is at least $m/B-7\delta\ge\eta$ everywhere. Unbroken choices each require $O(P\delta^{-2}X^{m/B})$ areas. For split choices the two frequency ratios multiply to $X^{m/B}$, so each needs at most $O(P\delta^{-3} X^{m/B})$ distinct sums. Taking the smallest permitted $P$ and including all choices gives
$$
 D\le O_\eta\left((\log X)^7 X^\eta\right).
$$
The largest area is $O(\delta^{-2})$. Pure preparation is possible by superposing the choice labels with amplitudes equal to square roots of their probabilities and using a block readout. Its dephased entropy is at most $\log D$. This gives both upper bounds for a fixed pointer. Constants can be large for small bands.

## 4. Matching the energy-resolved bound

Prepare a pure equal superposition on $D$ areas $t_j$ chosen independently in $[0,T_0]$. On the informative sector the two conditional program states have overlap
$$
 z_x=\frac1D\sum_j e^{2ixt_j}.
$$
The optimal contrast is $\sqrt{1-|z_x|^2}$ by diagonalizing their two-dimensional difference. The attaining eigenbasis can vary with sector. Set $a=\sqrt{1-\eta^2}$ and $T_0\ge2/a$. Then $|\mathbb E z_x|\le1/(xT_0)\le a/2$. Apply the preceding tail bound on both sides for each real and imaginary component with threshold $a/(2\sqrt2)$. For $D>16\log(4N)/a^2$ there exists a choice with every $|z_x|\le a$. This readout makes no promise to retain coherence across sectors.

## 5. A compact high-accuracy construction

Use a single grid $\Delta=\pi/(2X)$, $d=\lceil16X\rceil$. Sign error on every exchange eigenstate is at most $1/8$. For odd $r$ independent equal grids the majority error is at most $2^r(1/8)^{r/2}=2^{-r/2}$ by summing over wrong subsets. The grids can occupy one register with just $1+r(d-1)$ distinct areas because exponents add. Projecting the initial pure state onto each distinct sum gives one direction per sum. Compress the majority effect to these directions. Thus error at most $\epsilon$ uses $D=O(\sqrt N\log(1/\epsilon))$ with maximum area $O(\log(1/\epsilon))$ at small $\epsilon$.

## 6. Copy the answer coherently and undo the estimate

For a nonnegative real clock profile $x_j$ write $B_1=\sum_n x_n x_{n-1}$. Include a buffer so every signal sector used has $1\le n\le N$. Suppose a pure program has odd response with $v(\sqrt n)\ge\eta$. Dilate its binary effect to a unitary on the program and fresh blanks with a result register $c=\pm1$, for instance by attaching square roots of the effects to the basis labels. Let $W$ denote the preparation, exchange and dilation together. Softly copy the result by preparing a new degenerate bit in

```math
 \sqrt u\,|0\rangle+c\sqrt{1-u}\,|1\rangle,\qquad 0\le u\le1,
```

then undo $W$. Read the extra bit in the balanced basis. The inverse pulse, reversible processing and final memory are additional resources.

The observable $W^\dagger c W$ compressed onto the original blank registers acts in each paired sector as $v(\sqrt n)X_n$, where $X_n=J/\sqrt n$. Indeed $W$ preserves each exchange eigenvector up to its program state, and the two means are opposite. For the incident signal and clock its expectation times the true sign is therefore at least $\eta B_1$. Copying and undoing give

```math
 \begin{aligned}
 P_{\rm correct}&\ge\tfrac12+\sqrt{u(1-u)}\,\eta B_1,\\
 P_{\rm correct,\ returned}&\ge\tfrac12(\sqrt u+\sqrt{1-u}\,\eta B_1)^2 .
 \end{aligned}
```

The second event projects both signal and clock onto their incident state and all temporary registers onto blank. The first follows by tracing out the work registers. The second follows by projecting the two terms of the copied amplitude before squaring. Setting $u=1/(1+\eta^2 B_1^2)$ gives the stated return guarantee.

For several signals use the high-accuracy grid for each bit exchange, with a buffer and band covering all intermediate occupations. Compute a hard vote, copy it by reversible exclusive-or to a vote bit, and undo the estimate. On each exchange eigenstate the norm difference from the perfect comparison on blank work registers is at most $2\sqrt\epsilon$, since only the wrong component is copied differently. This holds even with arbitrary vote input and entangled spectators since exchange eigenvectors stay orthogonal. The comparison is self-inverse.

Compute the majority into one bit and undo the votes. With $l$ signals the vector error is at most $4l\sqrt\epsilon$ by telescoping along the ideal trajectory, in which every comparison has clean work space. This bounds the change in any test probability. Thus at fixed $l$ an ideal failure $O((M+1)^{-2\lceil l/2\rceil})$ for clock width $M+1$ stays of that order if $\epsilon\le(M+1)^{-4\lceil l/2\rceil}$. This transfers the accuracy powers of R119 to each finite band with explicit control cost. The lower bounds concern the single forward pointer, not arbitrary reversible circuits.
