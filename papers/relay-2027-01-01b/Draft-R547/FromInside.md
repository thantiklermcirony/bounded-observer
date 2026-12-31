# What can two lists of journeys tell an observer?

**Daniel John Murray · Bounded Observer R547 · 1 January 2027 · Research draft**

[Guide](README.md) · [Lean source](Archive.lean) · [Targets](Questions.in) · [Axiom report](Archive-log.txt) · [Reserved measurement](Forecast.md)

Imagine two people exchanging lists of routes. They have no common ruler. They agree on how to join routes, turn each one around, compare two journeys and assign a real score to the resulting collection of loops. Can they tell whether all their scores belong to a single finite matrix model?

**Yes, in this exact setting.** One rule compares two lists of the same length. The other reverses one loop or a pair by the toss of a single coin in the presence of any number of other loops. Together these rules characterize the real part of a product of complex matrix traces. They also fix the size of the matrices. Even with complete data, both readers could reverse the sign of every imaginary part together and never see a difference.

The advance over [the earlier comparison](Base.lean) is that the observers supply neither a complex number for each loop nor a recipe for multiplying complex numbers attached to different loops. Even the weights used in the comparison are ordinary counts. They still need a rich set of joint comparisons and a reproducible rule for reversing a pair.

## 1. What is given

Path labels belong to a monoid $M$. Joining labels is associative, $1$ is idle and echo satisfies $`(ab)^*=b^*a^*`$ and $`(a^*)^*=a`$. Echo need not undo a path. A **bag** is a finite unordered list of labels allowing repetitions. The real number $S(X)$ is its score. Pooling bags is written $X+Y$ and $\bar Y$ applies echo to every entry. Within a word the order still matters. The empty bag and one idle loop are different records.

A journey with $k$ travellers specifies a permutation $\sigma$ of the ends and a label $a(t)$ for each starting slot. To compare journey $i$ with journey $j$, use

```math
 \pi=\sigma_j\sigma_i^{-1},\qquad
 b_t=a_i(\sigma_i^{-1}t)^*a_j(\sigma_i^{-1}t).
```

For each cycle of $\pi$, start at the largest slot number in that cycle. Multiply the labels $b_t$ while following $\pi$ once around. Collect one resulting word per cycle in $B_{ij}$. This fixed convention matters before the trace property is known. Interchanging the journeys reverses the resulting bag, including the order within each word.

We have assumed the ability to identify the same label across different comparisons, to form these exchanges at every finite size and to speak of a single real scoring table. The integers ordering the slots do bookkeeping. They encode neither distance nor elapsed time.

## 2. The rules

**Short reversal.** $S(\varnothing)=1$. For any background bag $X$ and any packet $Y$ with at most two entries,

$$
 \tfrac12\big(S(X+Y)+S(X+\bar Y)\big)=S(X)S(Y).
 \tag{1}
$$

Turn the whole packet around or leave it alone with equal probability. The two entries of a pair use **one coin**. Two independent coins give a different test. The background has no size limit.

**Comparison by counts.** Take two equally long lists of journeys of the same order $k$. Include repetitions. The sum of the scores over all ordered pairs in the same list, including self-pairs, must be at least the sum over ordered pairs in opposite lists, both directions included. Equivalently, for every finite family and integer multiplicity differences $c_i$,

$$
 \sum_i c_i=0\quad\Longrightarrow\quad
 \sum_{i,j}c_i c_j S(B_{ij})\ge 0 .
 \tag{2}
$$

The comparison involves a whole table. Scores may be negative. They need not be probabilities.

## 3. What follows

**Theorem** (Inside547.count_and_reverse). Equations (1) and (2) hold if and only if there are a natural number $d$ and complex $d\times d$ matrices $T(g)$ such that

```math
 T(1)=I,\qquad T(gh)=T(g)T(h),\qquad
 T(g^*)=T(g)^\dagger,\qquad
 S(X)=\mathrm{Re}\,\prod_{g\in X}\mathrm{Tr}\,T(g).
 \tag{3}
```

Products count repetitions. The size is $`d=S(\{1\})`$. Zero is allowed and then all nonempty scores vanish. For two representations of that size, agreement on all bags with at most two entries fixes the whole representation up to a single unitary change of basis and possible simultaneous entrywise conjugation. Each entry in that statement may be an arbitrarily long word. It does not mean that two measurements determine everything.

A useful identity explains the ambiguity. Write $`\mathrm{Tr}\,T(g)=a_g+i b_g`$. Then

```math
 a_g=S(\{g\}),\qquad
 a_g a_h-S(\{g,h\})=b_g b_h .
 \tag{4}
```

The missing imaginary parts leave a real table of pair differences. A single nonzero diagonal fixes every $b_h$ relative to one choice of sign. When every diagonal vanishes there is no missing imaginary part. The founding uniqueness theorem then identifies the matrices. See read_size, read_product, trace_choice and matrix_choice. The [forecast](Forecast.md) turns this into a prediction with a withheld score.

## 4. Proof route

**Extend the reversal test.** Subtract twice the right side of (1) from the sum in parentheses and call the result $R_X(Y)$. Three uses of (1) give

$$
 R_X(Y+Z)+R_X(Y+\bar Z)=2S(Z)R_X(Y)
$$

for packets $Z$ of size at most two. Induct on the packet size. Once smaller residuals vanish, echoing either of the final two entries must negate the residual. Echo both successively and it is unchanged. Echo both at once and it is negated. Thus it is zero. In particular $S(\bar X)=S(X)$ follows by taking empty background.

**Recover a multiplicative function.** Set $D(X,Y)=S(X)S(Y)-S(X+Y)$. The full reversal identity, applied with three choices of the packet, gives

$$
 D(X+Y,Z)=S(X)D(Y,Z)+S(Y)D(X,Z).
$$

Expanding at three entries with either grouping now yields
$D(X,Z)D(Y,Z)=D(X,Y)D(Z,Z)$.
If every diagonal is zero, take $Y=X$ to conclude $D=0$ and put $F=S$. Otherwise choose $Z$ with nonzero diagonal and a complex square root $r^2=-D(Z,Z)$. Direct multiplication shows that

$$
 F(X)=S(X)+D(X,Z)/r,\quad
 F(X+Y)=F(X)F(Y),\quad
 2S(X)=F(X)+F(\bar X).
$$

At this stage $F(\bar X)$ might differ from the complex conjugate of $F(X)$. A real square root is possible. Reversal by itself gives a version of the classical cosine equation. For the general functional equation see [Henrik Stetkær, Theorem 8](https://pure.au.dk/ws/files/137585587/Kannappan_s_functional_equation_on_semigroups_with_involution.pdf#page=10).

**Convert counts to real tests.** A rational contrast of total zero becomes an integer contrast by clearing denominators. Approximate a real contrast by rational contrasts, correcting one entry to preserve zero sum. Each fixed finite quadratic sum is continuous. With $E_{ij}=F(B_{ij})$ and $Q(c)=\sum_{ij}\bar c_i c_j E_{ij}$, exchanging the two journeys gives $2S(B_{ij})=E_{ij}+E_{ji}$. Equation (2) therefore yields $`\mathrm{Re}\,Q(c)\ge0`$ on all real contrasts. Nothing says yet that $E$ is Hermitian.

**Recover complex positivity.** For any complex contrast of total zero consider the pair $(z,w)=(Q(c),Q(\bar c))$. Taking the real and imaginary parts of $c$ separately gives $\mathrm{Re}(z+w)\ge0$. Conjugating the coefficients swaps the pair. Taking disjoint consecutive blocks of travellers and tensoring the contrasts multiplies two pairs componentwise. Each block retains its own highest-slot convention. Thus $(zw,zw)$ and all positive integer powers of any such pair are available.

If $`\mathrm{Re}\,v^m\ge0`$ for every positive integer $m$ (real part taken after exponentiation), then $v$ is real nonnegative. For $v\ne0$ normalize it to unit modulus. Under repeated squaring the real part $x$ becomes $2x^2-1$. If $x$ always stays nonnegative, the deficit $1-x$ at least doubles until it exceeds one, unless initially zero. This proves the assertion.

Apply it to the diagonal pair to get $zw\ge0$ real. For any power let $u=z^m,t=w^m$. Then $\mathrm{Re}(u+t)\ge0$ and $ut\ge0$ real. If $`\mathrm{Re}\,u<0`$, the identity $`|u|^2\mathrm{Re}\,t=(ut)\mathrm{Re}\,u`$ gives a contradiction. Applying the powers argument once more yields $z\ge0$ real. This is the complex balanced law for $`W(g)=F(\{g\})`$.

**Close the equivalence.** [R546](Base.lean) supplies internal reference paths to recover the unrestricted law, handling degenerate cases separately. The [founding theorem](https://github.com/thantiklermcirony/bounded-observer/blob/dca103c2fa0fd52710921d661db2b9037bbdf6fd/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257) gives the matrices. Now $F(\bar X)=\overline{F(X)}$, proving (3). Conversely matrix traces satisfy (1) by conjugation and (2) by restricting the founding law to real contrasts.

The role of composition has precedents in [Boës and Navascués](https://arxiv.org/abs/1609.09723) and [Dowker and Wilkes](https://arxiv.org/abs/2011.06120). Here the starting data include a specific based-cycle construction and no Hermiticity assumption on the intermediate complex table. No priority claim is made.

## 5. Where the argument could fail in a laboratory

A hidden switch between runs can pass every comparison by counts and every single-loop reversal, for all backgrounds. The [four-level example](Blind.md) even agrees with a fixed device on every bag through three entries. Four copies of the same loop then yield normalized scores $1/4$ and $1/16$. Both devices can be implemented within quantum theory. They disagree on whether the observer can use one fixed product of traces for the pooled records.

The [finite-order argument](Sharper.md) limits the number of travellers needed for the intermediate complex-weight test at known integral total. With (1), the same upper bound transfers to (2) because $`F(\{1\})=S(\{1\})`$ and the conversion uses no additional travellers. The sharp lower examples for given complex weights need not transfer to raw real scores. There is still no bound here on word length, backgrounds, repetitions or precision.

No spatial geometry or clock entered the proof. The common structure of the records did. A genuinely internal account must still explain how observers build stable labels, implement exchanges, establish what belongs to one launch and calibrate the scores with finite resources. Many different dynamics obey (3). There is no selection of the physical world, a probability law for individual events, gravity, matter or experience in this result.

*AI-assisted research draft. The representation and ambiguity statements are formalized. The finite bounds, sampling proposals and hidden-switch analyses are written results for separate review. No experimental observations are reported.*
