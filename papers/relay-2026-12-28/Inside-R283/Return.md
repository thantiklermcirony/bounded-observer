# A finite reference that comes back unchanged

[Guide](README.md) · [Three limits](OneWalk.md) · [Executable construction](cycle.py) · [Results](cycle.txt)

## The question changes when phase is unobserved

Let $N$ be a positive integer. The pure product $g(z)^{\otimes N}$ uses $2N$ pair bits. Its common phase average is

$$
 \rho_N=\sum_{k=0}^{2N} w_k |D_k\rangle\langle D_k|,\qquad
 w_k=4^{-N}{2N\choose k}.
$$

Here $D_k$ is the normalized equal superposition of all strings with $k$ ones among $2N$ positions. Every measurement commuting with the total pair charge has identical statistics on this average and on the product for any fixed phase. This includes interferometers comparing emissions with one another. It differs from averaging a fresh phase independently for each output. The latter can destroy coherence **within** a total-charge sector.

**Sharp block result.** A device with charges $0,\ldots,N$ can emit exactly $\rho_N$ sequentially, taking one unit of charge from each fresh input. Its initial state is diagonal. After the block its entire reduced memory returns exactly, including a neutral tag. Width $N$ is necessary because the all-occupied outcome has nonzero probability and sends $N$ more units than were supplied. The pure product requires twice this width. The resources here include programmed conserving interactions and a specified block boundary.

## Construction

Use the following reversible assignment of an incoming level $i$ and an outgoing level $j$ to total count $k$.

$$
 i=\lfloor k/2\rfloor,\qquad j=N-\lceil k/2\rceil,\qquad i+N=k+j .
$$

Reversing $k$ to $2N-k$ swaps $i,j$ and preserves $w_k$. Define $\pi_i=\sum_{k:\lfloor k/2\rfloor=i}w_k$. Start in the diagonal state with law $\pi$. On each incoming basis state use the isometry

```math
 |i\rangle\ \longmapsto\
 \sum_{k:\lfloor k/2\rfloor=i}\sqrt{w_k/\pi_i}\;|D_k\rangle|N-\lceil k/2\rceil\rangle .
```

Different incoming levels have different total charges. For a fixed level the at most two terms have distinct outgoing levels. Tracing the memory gives $\rho_N$ exactly. Tracing the outputs gives back the diagonal law $\pi$ exactly. No phase standard is hidden in the initial memory.

**Sequential implementation.** Coherently prepare the neutral tag $u=k-i$ with the indicated amplitudes. After $r$ releases containing $s$ ones, the ladder holds $a=i+r-s$ and the number still to emit is $h=a+u-r$. For the next pair of bits, each particular string with $\ell$ ones gets amplitude

$$
 \sqrt{\frac{{2(N-r-1)\choose h-\ell}}{{2(N-r)\choose h}}}
$$

and leaves $a+1-\ell$. Impossible terms have zero amplitude. The two strings with a single one are distinct. Counting completions gives normalization and equal amplitudes at the end. Different tags are orthogonal and different incoming charges stay in distinct total sectors. The prefix inequalities

$$
 \max(0,k-2(N-r))\le s\le\min(k,2r)
$$

ensure that all levels lie in $[0,N]$. At the end $u=N-j$, so a controlled permutation clears the tag reversibly. A finite neutral step counter can advance cyclically and return to its initial value. This accounts for the working memory without pricing an external schedule or restricting the interactions to quadratic generators. Sequential preparation of symmetric states has a broader literature. [Example of Dicke-state preparation](https://arxiv.org/abs/1111.4966)

## Where the missing record went

On repeated use, every block has the right reduced state, including all relative-phase tests inside that block. Outputs in different blocks can carry correlations with the same device. A sequence of unconditional marginals does not specify the law conditional on what a previous reader recorded.

Measure the total in each block and subtract $N$. The reading is $\Delta=I-J$, with $I,J$ the incoming and outgoing levels. The memory transition conditionally chooses $k=2I$ or $2I+1$ with their relative binomial weights, giving

$$
 E[J\mid I]=a(N-I),\qquad a=\frac{2N-1}{2N+1}.
$$

The measured level chain is stationary. Equality of successive second moments gives $E[(I-J)J]=-\mathrm{Var}(\Delta)/2$. Conditional expectation of the next increment then yields

$$
 \mathrm{Corr}(\Delta_r,\Delta_{r+h})
 =-\frac{2N}{2N+1}(-a)^{h-1},\qquad h\ge1.
$$

For $N=4$ the first correlation is $-8/9$. This is an exact prediction for **this implementation**. Other stationary implementations can have different correlations. For $N=1$ take a uniform incoming bit and give each outgoing bit equal conditional weight. Use $k=1+I-J$ and the same Dicke rays. The one-block law is unchanged and the adjacent correlation is $-1/2$ instead of $-2/3$.

The universal obstruction is simpler. Across any number of consecutive blocks the summed increment is initial minus final stored charge. Its range along the path can never exceed the physical width. Independent blocks would give unbounded fluctuations and positive probability of violating that range. [The optimal count test](OneWalk.md) makes the distinction quantitative. A device with a larger unmeasured energy supply is outside this comparison.

This is a stationary simulation of a phase-averaged output. It does not broadcast a time reference, give the user access to a pure phase on demand, or establish a Gaussian refinement for the interacting simulator. Related work treats the costs and correlations of repeated coherence use. [Åberg](https://arxiv.org/abs/1304.1060) · [Vaccaro, Croke and Barnett](https://arxiv.org/abs/1804.05154) · [Lostaglio and Müller](https://arxiv.org/abs/1812.08214)
