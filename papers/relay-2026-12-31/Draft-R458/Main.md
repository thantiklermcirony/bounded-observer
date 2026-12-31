# How many inputs must be able to reach beyond every fixed neighbourhood?

**Daniel John Murray · The Bounded Observer · R458 · 30 December 2026 · Written mathematics for review**

[Guide](README.md) · [Information bound](Orbit.md) · [Depth](Depth.md) · [Sharpness](Route.md) · [Prior work](Context.md)

A device transforms a row of maximally mixed inputs into biased readings. [R455](../Draft-R455/Stream.md) counted the missing entropy. [R457](../Draft-R457/Main.md) assumed a line of available neighbours. Here we remove the line. Every pair may meet, in any order. The answer depends on which later sites an input can reach.

## Experiment

There are $N$ input ports of fixed dimension $d\ge2$, each in state $I/d$, initially independent of one another and of a private register of dimension $m$. Its state may be mixed, with arbitrary entanglement between its own sites. The device applies a finite sequence of two-site unitary gates and one-site gates. The site factorization stays fixed throughout. Each measured port is one distinct physical site. Private dimensions may differ. Count all storage, including temporary systems. No uncharged reset, fresh random source, external record or discarded ancilla enters the sequence. The gates and schedule may be chosen in advance. No energy restriction is imposed. There is no distance, embedding, speed or regular lattice assumption.

At the end read $N$ fixed $d$-level output ports in fixed bases. Compare the joint classical law $Q$ with $p^{\otimes N}$ in total variation. Write

```math
 R=\log m/N,\qquad D_1=\log d-H(p),\qquad
 r=\#\{x:p_x=\max_y p_y\}.
```

Logs are natural. The lowest asymptotic rate for vanishing error without a depth restriction is $D_1$. Necessity follows even for error bounded away from one by the [word-rank argument](../Draft-R455/Stream.md). [Route](Route.md) gives a construction here.

Trace a single input $i$ through the scheduled contacts. At each two-site contact a path entering either site may exit on either. The set $S_i$ of reachable final sites is its forward cone. This counts **opportunities** to affect the final state, including private sites. A gate may use less of that opportunity. For a fixed $L$ let $f_L$ be the fraction of inputs with $|S_i|\le L$.

## The result

Suppose $R\to D_1$ and the whole-word error stays bounded away from one. For every fixed $L$,
$$
 \boxed{\limsup f_L\ \le\ \frac{\log d-H(p)+\log r}{\log d}.}
$$
If this fraction is exceeded by a fixed amount along a subsequence at the stated rate, the error tends to one along it. For unequal positive probabilities, $H(p)>\log r$. Hence some positive fraction must reach beyond every fixed site count. This precludes bounded depth on **every** choice of contact graph. For a uniform distribution on its support the estimate is vacuous.

When there is a unique most probable letter, the fraction is sharp for each $L\ge2$. In the binary 75–25 example at most 18.8722% of the inputs can have bounded reach, to the given precision. At least 81.1278% must have reach exceeding each fixed cutoff in the limit. The set of inputs need not be the same from one size to another. A construction routes the first fraction directly into private memory and uses the rest to make the readings.

A quantitative consequence is [a logarithmic depth requirement](Depth.md) for a fixed full-support nonuniform $p$ if the memory cost is within $O(\sqrt N)$ of $ND_1$ and the error stays bounded away from one. This statement counts layers of disjoint pair gates. It assigns no physical duration to an individual gate.

## Why the local estimates add

An input's full matrix algebra, transported by the circuit to the output, acts within $S_i$. Give every final site $y$ weight one on its own final wire. Follow the circuit backwards, carrying the full set of final descendants on each wire. For a fixed $y$, assign a set $S$ the weight

```math
 w_y(S)=1_{\{y\in S\}}\,2^{1-|S|}.
```

Going backwards through a gate replaces both sets by their union. If neither contains $y$, the weight stays zero. If both do, each old set is at most as large as the union, so the sum cannot increase. If only one does, the union contains $y$ but need not have gained a site. In that case the other set may be a subset of the first.

So a stepwise argument on the full circuit would fail. Instead, for this one final $y$, discard every reverse contact with zero or two wires already carrying $y$. The set of wires carrying $y$ at each reverse time is unchanged by induction. In this reduced history each retained contact joins a previously reached wire to a fresh wire which has never been involved. Its singleton label has yet to enter any active set. A set of size $s$ therefore splits into two sets of size $s+1$. The weight sum remains one. Restoring discarded contacts can only enlarge each descendant set and leaves membership of $y$ unchanged.

Consequently

```math
 \sum_{i:y\in S_i}2^{1-|S_i|}\le1,\qquad
 \#\{i:y\in S_i,\ |S_i|\le L\}\le 2^{L-1}.
```

Restricting to the input ports can only decrease this sum. [Enumeration](reach.py) checks the rule. If $t$ disjoint pair layers are used, a different and often better bound on overlap is $2^t$, by doubling in reverse. Each individual cone then also has size at most $2^t$.

## Proof of the fraction bound

Use the [local information inequality](Orbit.md) on $`J=\{i:|S_i|\le L\}`$. Its overlap bound $B=2^{L-1}$ stays fixed. Take first a full-support target and set $A(y)=-\log p^{\otimes N}(y)$. The ideal probability of $A/N\le H(p)+N^{-1/4}$ tends to one by the law of large numbers with a variance estimate. The device therefore has probability bounded below by a positive constant for this event. The filtered relative entropy per port in that inequality tends to zero, using any fixed $0<\lambda<1$. With the same fixed $L$ and any finite $\beta>1$ the result is
$$
 \limsup f_L\log d\le D_1 + H(p_\beta),\qquad
 p_{\beta,x}=p_x^\beta/\sum_j p_j^\beta .
$$
Take $\beta\to\infty$. The tilted distribution converges to uniform on the $r$ maximizers. This proves the assertion for positive probabilities.

For zeros replace the **reference** inside the proof by $q=(1-\epsilon)p+\epsilon/d$ coordinatewise, $0<\epsilon<1$. Keep the actual target $p$. Use the event $-\log q^{\otimes N}(y)/N\le H(p)+D(p\Vert q)+N^{-1/4}$ and $\lambda=1/[2(1+\log(q_{\max}/q_{\min}))]$. Its ideal probability still tends to one for fixed $\epsilon$. The limsup filtered relative entropy rate is at most $D(p\Vert q)$. The transfer constants in [Orbit](Orbit.md) stay bounded as $\epsilon\downarrow0$ for fixed $L,d,\beta$, since $\lambda\log(q_{\max}/q_{\min})\le1/2$ and $1-\lambda\ge1/2$. Now send $\epsilon$ to zero, then $\beta$ to infinity. No conditioning on a zero-probability word was used.

This argument only needs a nonvanishing probability of passing the indicated information test under the device. For full support, if the fraction bound is violated by a fixed margin, the probability of passing a suitably fixed narrow test decays exponentially. This follows by keeping a large finite $\beta$ and a small fixed tolerance in the finite inequality. The ideal failure probability also decays exponentially by bounded independent concentration.

## Interpretation

The capacity to keep a faithful joint law at minimum storage imposes a requirement on access, even with any pair of sites available. A line, a tree and a complete graph can all reproduce the very same measurement law if allowed enough time. [The routing counterexample](Route.md) explains why this result by itself selects neither a spatial dimension nor a metric. The framework still has to explain why interactions in nature obey the particular restrictions they do.
