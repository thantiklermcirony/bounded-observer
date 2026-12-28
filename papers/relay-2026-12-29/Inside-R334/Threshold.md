# Adding a site and handing on a bit have the same threshold

**R334 · Conditional theorem for review** · [Guide](README.md) · [Finite witness](Witness.md) · [Arithmetic](threshold.py) · [Results](threshold.txt)

Start with two questions. Can one insert a new site between three old ones while preserving all three old shares? Can a later reader recover a randomly chosen one of two earlier bits more often than any classical one-bit carrier permits?

For the following family the answers agree. The link can be stated quantitatively. The excess available angle at the instant of insertion is exactly $4\pi$ times the excess limiting success probability over the one-bit ceiling.

## Scope

Take the homogeneous reciprocal family in [R333](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/relay-2026-12-28c/Inside-R333/Rigid.md). For positive radii $a,b$ prescribe the pair length squared $a^2+b^2+2Iab$, with one transferable $0\le I\le1$. The probability $P(a,b,c)$ of the first site is its angle divided by $\pi$. The other two probabilities follow by permutation. Angles here are in the representation of three shares. The common length scale cancels. These are model assumptions.

Use a multiplicative scale control with fixed calibrated factor $q>1$. At each step the named radius stays fixed while both others multiply by $q$. Only ratios matter. Independently sample two fair input bits, then ask for one of the two at random after encoding. A single classical bit may be sent in one direction, with input-independent shared randomness and no additional information path. A **binary table** lists the probability of reporting one for every input and question. The test keeps the answer yes or no, discarding the distinction between the other two labels.

## The equivalence

Within this family each of the following holds if and only if the others do.

1. Every triple admits a positive fourth radius whose three subreports preserve the old shares.
2. $I>1/2$.
3. Some finite run of the protocol below gives mean success greater than $3/4$.
4. Some finite run gives a binary table that one classical bit cannot reproduce even with shared randomness.

No one finite run length guarantees a one-bit violation for every $I>1/2$ arbitrarily close to the threshold. In contrast, if the model is known and exact probabilities are available, already $u<1/3$ identifies that side for any $t>1$, by the cosine formula below. The same single-bit protocol need only match a table at its publicly specified scale. No claim here concerns a reader with free access to the input, a quantum bit or the [full three-label distributions](Loss.md).

## Geometry

Write $\alpha=\arccos(-I)/\pi$. As an inserted radius $d$ tends to zero, its angle in each subtriangle tends to $\pi\alpha$, independently of the two neighbouring radii. The angle decreases strictly with $d$ to zero. For example, by the cosine law the cosine of the angle at $a$ is

$$
F(a,b,c)=\frac{a^2+I(a(b+c)-bc)}{\sqrt{(a^2+b^2+2Iab)(a^2+c^2+2Iac)}} .
$$

The derivative of the angle at $a$ with respect to $\log b$ has sign given by $(1-I)ab+Ic(a+b)>0$ after cancelling positive factors. By scale invariance its own derivative is negative. Thus the three central angles can total $2\pi$ at a unique positive radius just when $3\alpha>2$. A full turn lets the three subtriangles fit around their common point. Their outside edges are the prescribed triangle by side lengths, so the old angles are preserved. Conversely conserving the old angles forces the full turn by summing all three reports. See [the detailed insertion proof](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/relay-2026-12-28c/Inside-R333/Intersection.md).

## One fixed-length experiment

Let $g$ be any positive multiple of three and $t=q^g$. Encode zero by $-g$ and one by $+g$, giving $x,y$. Run the commands with counts

$$
n_C=(3g-x-y)/3,\qquad n_A=n_C+x,\qquad n_B=n_C+y.
$$

These are nonnegative integers summing to $3g$. If asked for the first bit, append $g$ commands each of A and C. If asked for the second, append $g$ each of B and C. Report one precisely when the observed label is the one asked about. All trials have length $5g$. No measurement is needed before the final step. The smallest case has 15 commands.

For the first question the relative radii after the continuation are as follows. Denote the corresponding probabilities of answering one by $u,v,w,z$.

| Input | Relative radii | First answer probability | Second answer probability |
|---|---|---|---|
| 00 | $(t,t^2,1)$ | $u$ | $u$ |
| 01 | $(t,1,1)$ | $v$ | $w$ |
| 10 | $(1/t,t^2,1)$ | $w$ | $v$ |
| 11 | $(1/t,1,1)$ | $z$ | $z$ |

Interchanging A and B gives the second column of answer probabilities. The score for uniform bits and question is

$$
S_I(t)=\frac{2-u-v+w+z}{4}.
$$

At large scale the four probabilities tend to $(1-\alpha,0,\alpha,\alpha)$. Substitute into the cosine formula above. In particular for the middle site of the geometric progression, with $L=t+1/t$,

$$
\cos(\pi u)=\frac{1+I(L-1)}{L+2I}
= I+\frac{(1+I)(1-2I)}{L+2I}.
$$

Consequently

$$
S_I(\infty)=\frac{1+3\alpha}{4},\qquad
4\pi\left(S_I(\infty)-\frac34\right)=3\arccos(-I)-2\pi.
$$

For $I>1/2$ some finite allowed scale therefore scores above three quarters. A fixed classical bit can select only two binary answer strings once shared randomness is fixed. At most two of four inputs are matched on both bits. Each other input misses at least one of the two questions. Hence at most six of eight answers are correct. Sending just the first bit attains the bound. Averaging seeds cannot raise it. This proves the forward implication through the memory test.

## Converse for the entire binary table

Suppose $I\le1/2$. Every positive-radius angle share is strictly below $\alpha\le2/3$. Also $u\ge1/3$ because the displayed cosine is at most $1/2$ for $L\ge2$ and $I\le1/2$. Indeed the inequality reduces to $(L-2)(1-2I)\ge0$. And $z\ge1/3$ since its radius is the smallest and shrinking it from equality increases its angle.

Put $d=|w-v|$. For every row $(p,r)$ of the binary table,

$$
|p-r|\le d,\qquad d\le p+r\le 2-d .
$$

For the two diagonal rows this uses $u,z\in[1/3,2/3]$ and $d\le2/3$. For the other rows it follows from $v,w\in[0,1]$.

Share a random branch independent of the input. With probability $1-d$ the two possible messages mean the answer strings 00 and 11. With probability $d$ they mean 01 and 10. For the given input row choose the second message with conditional probabilities

$$
\frac{p+r-d}{2(1-d)}\quad\text{and}\quad\frac{d+p-r}{2d}
$$

in those respective branches, omitting a branch of zero mass. The inequalities put both probabilities in the unit interval. Averaging gives first answer probability $p$ and second answer probability $r$. Thus **a single classical bit reproduces every entry at every finite scale on this side of the threshold**. This completes the proof, including equality.

At $I=1/2$ the central insertion reaches a full turn only at the excluded zero radius. At every finite $t$, $u=1/3$, $v>0$, $w,z<2/3$, so the score is strictly below the ceiling. The construction has slack there and continues to work for some $I$ just above $1/2$ at any particular finite $t$. Taking the limit before asking the finite question would hide this fact.

## What would make this physical?

The same $I$ has to describe the original single reports, subdivisions and changed scales. Sharing that calibration across tasks is an empirical demand. So are the one-way information boundary and the independent late choice. In a world with those properties, seeing a neutral insertion predicts a failure of a one-bit summary on some enlarged experiment. In a world with arbitrary response tables, this implication fails. A device given both input bits can implement the table classically. The result identifies a resource required by a geometry. It does not require a quantum advantage or explain why nature would choose that geometry.

[Lean algebra](Threshold.lean) · [Finite thresholds and controls](Witness.md) · [Memory for arbitrary continuations](Switch.md)
