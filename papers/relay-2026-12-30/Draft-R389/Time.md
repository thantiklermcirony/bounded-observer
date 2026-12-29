# How to read a duration without a clock display

**Daniel John Murray · Bounded Observer · R389 · 29 December 2026**

[Guide](README.md) · [Lean conclusion](All.lean) · [Counts](Pack.lean) · [Calibration](Time.lean) · [Calculations](timecheck.py) · [Results](timecheck.txt)

A clock hand can return to where it started. Comparing only its endpoints loses every completed turn. Suppose an observer can also compare marks **inside** the interval. Count how many successive changes of a specified size can be fitted into it. Compare that count with the count in a reference interval. On the assumptions below, finer and finer comparisons determine the same unique clock.

## 1. What is assumed

Let $X$ be a linearly ordered set of opportunities to compare, called cuts. It has a least element $e$ and at least one other element. $E_j(x,y)$ says a difference is detectable at sensitivity $j$ between $`x<y`$. Sensitivity is indexed by natural numbers. A detection remains a detection at every finer sensitivity. There are three further inputs.

* **Visibility.** In every interval $[a,b]$ with $`a<b`$, some pair $`a\le x<y\le b`$ is detectable at some sensitivity. The endpoints themselves may look identical.
* **Finite packing.** For each fixed $j$ and $b$ there is a finite maximum number of detectable pairs in $[e,b]$ in the order $`x_1<y_1\le x_2<y_2\le\cdots`$. Neighbouring pairs can meet. There is no uniform cap across sensitivities.
* **Replay.** From any $a$, there exists an increasing bijection $p_a$ from $X$ onto the entire tail starting at $a$ which preserves and reflects every detection. It sends $e$ to $a$. Take $p_e$ to be the identity. This assumes exact repeatability of the comparison structure, including that no cuts are omitted. It does not prescribe numbers for delays or a composition law for replays.

These are ideal properties of an experiment family. A finite stored log cannot establish them. In particular, finite memory alone places no limit on how many times it can be overwritten.

**Conclusion.** For any chosen $u>e$ there is exactly one strictly increasing real-valued $T$ with

$$
T(e)=0,\qquad T(u)=1,\qquad T(p_a b)=T(a)+T(b).
$$

Either the cuts constitute a regular sequence of ticks, or their durations form a dense subset of the nonnegative reals. In the dense case counts alone determine duration. The image need not contain every real number. A spatial ruler, differentiability, equally spaced readings, a group law and numerical time are absent from the data. Ordering, exact homogeneity and the restriction on accumulation are substantial inputs.

## 2. The one-interval error

Write $N_j(a,b)$ for the maximum count and $N_j(x)=N_j(e,x)$. Replay transports a best packing in both directions, so $N_j(a,p_a b)=N_j(b)$. Concatenate packings at $a$ for one inequality. Split an optimal packing at $a$ for the other. At most one interval has $a$ strictly inside it. Thus

$$
N_j(a)+N_j(b)\le N_j(p_a b)\le N_j(a)+N_j(b)+1. \tag{1}
$$

Prefix counts are monotone. If $`x<y`$, append a visible pair in $[x,y]$ to an optimal prefix at the corresponding sensitivity. Some prefix count strictly increases. Two replays onto the same tail would differ by a surjective order automorphism preserving all prefix counts. The identity is the only one. This proves uniqueness and $p_a p_b=p_{p_a b}$ by composition. We will not need associativity to build the clock.

## 3. Calibrating the clock

Write $x^0=e$ and $x^{n+1}=p_{x^n}x$ for repeated replay. For $n>0$, induction in (1) gives

```math
nN_j(x)\le N_j(x^n)<n(N_j(x)+1).
```

Use $u$ as the reference and take

```math
T(x)=\sup\{m/n: m\ge 0,\ n\ge1,\ u^m\le x^n,\ m,n\text{ integers}\}.
```

The set contains zero. At any level with $N_j(u)>0$ monotonicity bounds its elements by $(N_j(x)+1)/N_j(u)$. Such a level exists. For the reverse bound set $m=N_j(x)$ and $n=N_j(u)+1$. If $m>0$ the strict upper estimate for $u^m$ puts its count below the lower estimate for $x^n$. If $m=0$ use $e\le x^n$. Hence, at every level,

$$
N_j(x)\le T(x)(N_j(u)+1),\qquad T(x)N_j(u)\le N_j(x)+1. \tag{2}
$$

In a dense order arbitrarily many successive nontrivial intervals fit before $u$. Pick a visible pair in each and refine the finitely many sensitivities to their maximum. Thus $N_j(u)$ tends to infinity. From (2),

$$
T(x)=\lim_{j\to\infty} \frac{N_j(x)}{N_j(u)}.
$$

Divide (1) by the reference count and pass to the limit. This proves additivity, with $T(e)=0$ and $T(u)=1$. Every $x>e$ has positive duration by visibility and (2). For $`x<y`$ tail surjectivity gives $y=p_x v$ with $v>e$, proving strict increase. Any other such clock compares $u^m$ and $x^n$ by comparing $m$ and $nT(x)$. The same rational cut determines the same real value.

Injectivity now gives commutation of replays. Tail surjectivity makes the image closed under nonnegative differences. It is the positive cone, including zero, of an additive subgroup of the reals. With no least positive element its infimum of positives must be zero, since two distinct sufficiently small values near a positive infimum would have a smaller positive difference. Multiples then approximate every nonnegative real.

## 4. Adjacent cuts and two failure modes

If $`a<b`$ are adjacent, pull back along $p_a$ to obtain the first successor $v$ of $e$. Each $v^k$ has immediate successor $v^{k+1}$. A level seeing $v$ gives $N_j(v^n)\ge n$. No cut can be above all those powers by finite packing. They exhaust the order. An increasing bijection onto a tail shifts their indices, so $T(v^n)=n/k$ when $u=v^k$. [All389.steps and All389.clock](All.lean) formalize this case and combine it with [the dense result](Derive.lean).

**Too many changes.** Take the nonnegative cone of lexicographically ordered $\mathbb Z^2$, ordered first by the first coordinate. Use addition for replay and the parity of the second coordinate as a two-state display. Every interval has a visible pair at the start. Yet infinitely many successive changes fit below $(1,0)$. A real additive clock would need every multiple of $T(0,1)>0$ to lie below $T(1,0)$. This is impossible.

**Too few inspections.** For a rotating signal take $d(x,y)=|\sin(\pi(y-x))|$ in the underlying unknown real duration, and threshold $\sin(\pi 2^{-j})$, $j\ge 1$. The shortest hit has duration $2^{-j}$, so $N_j(x)=\lfloor 2^j x\rfloor$. The unit interval has matching endpoints and arbitrarily many internal changes. With 256 hits in the unit and 334 at the target, (2) places the target between $334/257$ and $335/256$. The hidden value in [the test](timecheck.txt) is $17/13$. If one inspects only finitely many marked cuts, inserting 100 whole turns before the final mark changes its relative time to $1317/13$ without changing a single marked pair. The intervening changes are the information one loses.

## 5. A certificate with a finite survey

Suppose detection uses a pseudometric $d$ at threshold $\epsilon$. Assume each survey includes its endpoints and permits monotone rounding of any cut to a surveyed cut with displacement at most $\eta$ in $d$. This bound must come from an independent restriction on missed changes. Assume every measured pair distance has error at most $\zeta$. Denote by $L_z,U_z$ the best surveyed counts through $z$ at measured thresholds $\epsilon+\zeta$ and $\epsilon-2\eta-\zeta>0$, respectively.

Then $L_z\le N(z)\le U_z$. Every lower hit is genuine. Rounding both ends of a true hit loses at most $2\eta$, preserves order and leaves a positive distance. The rounded list is admissible for the upper count. If $L_u>0$, (2) gives

$$
\frac{L_x}{U_u+1}\le T(x)\le \frac{U_x+1}{L_u}.
$$

On a finite table select the earliest available finishing pair and continue from its end. Replacing the first pair of any optimal solution by this pair cannot obstruct any later pair, proving optimality. [The calculation](timecheck.py) checks this against dynamic programming on 480 binary tables and checks 240 finite surveys using circle distance in turns. Those surveys have a supplied mesh bound. Without it the hidden-turn example applies.

The next question is whether these same records also force a [fixed generator of comparison motion](Motion.md).
