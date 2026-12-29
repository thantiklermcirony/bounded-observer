# How strong would a distant optical response have to be?

**R363 · A separate test of a proposed gravity mechanism · Conditional bound**

[Programme question](README.md) · [Scalar inequalities](LightBound.lean) · [Compiler log](LightBound-log.txt) · [Examples](signals.py) · [Output](signals.txt)

## A finite-size obstruction

Consider the following model for an observer who tries to read a mass from changes in a three-dimensional web. It is a question about the scaling of a particular estimator. The same calculation works on any structure for which the listed inputs are supplied. The origin of a three-dimensional geometry and of the response law remain separate problems.

Take $B$ sites. Average over a common ensemble of webs and modes in a band, with any nonnegative normalized weights. Let $a$ be the complex Fourier amplitude of a centered source count and $b$ that of the room or volume assigned to the sites. For instance, take $a=\sum_i(d_i-\bar d)w_i$ and $b=\sum_i r_i w_i$, where $d_i$ is the number of incident links, $\bar d$ the chosen background, $r_i\ge0$ a volume and $|w_i|=1$ a measured phase. Use the same mode and web on both sides. The linear response model is

```math
L=\frac{2\beta}{B}\mathbb E|a|^2,\quad
V=\frac{2\beta}{B}\mathbb E|b|^2,\quad
R=-\frac{2\beta}{B}\mathrm{Re}\,\mathbb E(\bar a b),\quad
8M=K R .
```

Here $\beta>0$, $L$ is the count response, $V$ the volume fluctuation at this band, $R$ the induced volume response and $K$ the band mean **squared** physical wave number. This is the product of the means convention. $M$ denotes what this optical estimator would report. This formula is a premise, not a derivation of Einstein's equation. For a mean of modewise products use the maximum squared wave number in the upper bound, or absorb the individual weights into the second moment.

Cauchy–Schwarz gives $R^2\le LV$ at every size, with no decorrelation, isotropy or independence assumption. Thus

$$
64 M^2\le K^2 L V.
$$

If the mean square total volume is at most $c^2 B^2$ and $\beta$ stays bounded, then $V\le C B$ by the triangle inequality, with $`C=2\sup\beta\,c^2`$. Suppose also $K^3 B^2\le P$ for a size-independent $P$. This is the ordinary longest-wave scaling in a three-dimensional family of bounded density, and must be checked on the actual webs. Cubing the last inequality gives

$$
(8M)^6 B\le P^2 (LC)^3 .
$$

**If the count response remains bounded, the inferred mass vanishes at least as fast as $B^{-1/6}$ under these premises.** A nonzero limiting magnitude requires $L$ to grow at least on the scale of $B^{1/3}$ when $P,C$ are fixed and positive. If $V$ itself stays bounded, a bounded count response gives the stronger $O(B^{-2/3})$ mass bound. A test against one fixed size cannot establish any of these asymptotic premises.

[Lean](LightBound.lean) checks the scalar implications starting from the covariance inequality and budgets. The definitions, Cauchy–Schwarz step and limit arguments are on paper.

## A stronger check without assuming a dimension

Write $a=d-\bar d n$ for the centered amplitude, now using $d,n$ for the degree and unweighted number amplitudes, respectively. If $r_i=(2d_i-4)/C_0$ with $C_0>0$, then exactly

```math
R=-\frac{2}{C_0}\left[L+(\bar d-2)\frac{2\beta}{B}\mathrm{Re}\,\mathbb E(\bar a n)\right].
```

A small $R$ with nonzero $L$ requires a compensating cross term. In particular $|\bar d-2|\sqrt{L N}$ bounds that compensation, where $N=(2\beta/B)\mathbb E|n|^2$. This gives an immediate diagnostic of what is cancelling, without using any coordinate grid. To avoid deriving the same identity twice from the same processed columns, report $V$ directly as a new second moment and the signed coherence $R/\sqrt{LV}$ whenever the denominator is nonzero. If $L$ stays positive and bounded, $R$ can go to zero through shrinking volume fluctuations or decreasing coherence, or both. The mass bound by itself does **not** imply that the volume response goes to zero.

For example, $L=V=R=1$ satisfies the bound while $M=K/8$ falls and $R$ stays fixed. The examples in [signals.py](signals.py) are synthetic moment tests. They do not establish existence of a corresponding geometric web. Applying a source designed to solve a Poisson equation is also a different response law. It can defeat the bounded-response premise and therefore serve as a positive control.

This limits one route from a local link count to a distant signal. It leaves the possibility of other dynamics, a size-dependent susceptibility or a different joint source and optical observable open.
