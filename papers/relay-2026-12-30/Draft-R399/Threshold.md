# A midpoint and a return can identify the cube

**Daniel John Murray · Bounded Observer R399 · 30 December 2026**

[Common timing and pair law](Common.md) · [Positive cube proof](Cube.md) · [Matrix tests](threshold.py) · [Log](threshold.txt)

Even if every site sends a signal perfectly to one site at the prescribed distance, the network may have extra sites and negative edge signs that no change of phase removes. A test halfway through the journey rules out this ambiguity. If one site can hide several internal states, an additional return measurement makes the test work again.

## 1. What to measure

Assume the connected **uniform $m$** case of [Common](Common.md), with $m\ge1$. Use its common angle $\theta=gt$ and centered generator $A=(H-C)/g$. The commuting offset $C$ can differ between sectors but cancels from the label measurements below. No separate assumption of saturation of a global width bound is needed. Let $r_x$ be the dimension at site $x$. Write $K=2^m E$ for the scaled extremal projection in the common pair law, $K_{yx}=B_y^\dagger B_x$ and $\Pi_x=B_x B_x^\dagger$. The $B_x$ are isometries into the same extremal space, where
$$
 \sum_x \Pi_x=2^m I .
$$

Start maximally mixed within site $x$. Measure the site after angle $\pi/4$, then measure it again after an additional $\pi/4$. The first outcome is retained, even if the final outcome is a different site. Use the normalized probabilities
$$
 a_{yx}=2^m\Pr(y\text{ first}\mid x),\qquad
 b_{yx}=2^{2m}\Pr(y\text{ first and }x\text{ second}\mid x).
$$
The second number uses a joint probability. It is essential that resolving a site preserves its internal coherence, as for a Lüders instrument. Under the pair law, each midpoint block is $2^{-m/2}K_{yx}$ times a phase. Hence, with $D_{yx}=K_{yx}^\dagger K_{yx}=B_x^\dagger\Pi_yB_x$,

```math
 a_{yx}=\frac{\mathrm{Tr}\,D_{yx}}{r_x},\qquad
 b_{yx}=\frac{\mathrm{Tr}\,D_{yx}^2}{r_x}.
```

Indeed the two forward steps with the intermediate projection give a return amplitude proportional to $K_{xy}K_{yx}=D_{yx}$. No reversal of the generator is required. Since $0\le D_{yx}\le I$,

```math
 b_{yx}-a_{yx}^2=\frac{\|D_{yx}-a_{yx}I\|_{\mathrm{HS}}^2}{r_x}\ge0 .
```

A zero first response is equivalent to a zero block. Every graph edge has a positive response by the first derivative of the pair law.

## 2. The sharp test

**Theorem.** Suppose every ordered pair with positive $a_{yx}$ satisfies
$$
 \boxed{a_{yx}>1/2,\qquad b_{yx}=a_{yx}^2.} \tag{1}
$$
Then there are $2^m$ sites with common internal dimension. After changes of basis within individual sites, the normalized generator is the ordinary positive $m$-cube adjacency matrix tensored with identity on the internal states. Such a cube passes (1). For one-dimensional sites the second condition holds automatically. The strict threshold cannot be lowered in general.

**Proof.** A positive response in (1) gives $D_{yx}=a_{yx}I$. We first prove the stronger sufficient criterion
$$
 K_{yx}\ne0\quad\Longrightarrow\quad D_{yx}>\tfrac12 I
 \qquad\text{in both directions}. \tag{2}
$$
For every responding pair, applying (2) in both directions makes the two site dimensions equal by injectivity. Connectivity propagates this equality.

Nonzero response is transitive. Otherwise there would be $x,y,z$ with $\Pi_x\Pi_z=0$ and both $x,y$ and $z,y$ responding. A unit vector in the range of $\Pi_y$ would have squared projections onto two orthogonal spaces summing to more than one. Since all edges respond, all pairs now respond. Taking the expectation of the frame sum in a unit vector from any one site shows that the number $N$ of sites satisfies $N<2^{m+1}$.

If $\Pi_x\ne I$, choose a unit vector $v$ orthogonal to its range. For every $y$,

```math
 \langle v,\Pi_y v\rangle
 \le \|(I-\Pi_x)B_y\|^2
 =\|I-D_{xy}\|<1/2 .
```

Summing gives $`2^m<N/2`$, a contradiction. Hence each $\Pi_x=I$, every $B_x$ is unitary onto the extremal space and $N=2^m$. Use $B_x$ as the change of basis at site $x$. It turns every $K_{yx}$ into identity. The common pair law differentiated at zero now gives positive unit edges tensored with identity. The graph is the cube by [the positive case](Cube.md). Conversely the independent coordinate flips of the ordinary cube give unit normalized responses and zero variance on every pair. This proves the theorem.

If the internal ranks are known, one can sometimes replace the exact variance comparison by a strict inequality. For $r_x>1$ the smallest eigenvalue of $D_{yx}$ is at least
$$
 a_{yx}-\sqrt{(r_x-1)(b_{yx}-a_{yx}^2)} .
$$
Indeed the other $r_x-1$ deviations from the mean have sum equal to the shortfall of the smallest eigenvalue. Apply Cauchy–Schwarz. A lower bound above $1/2$ on every responding ordered pair suffices by (2). An experimenter who cannot certify a zero response may instead require the strict lower bound on **all** ordered pairs, including distant ones. This suffices and the cube passes with room to spare. The inference still assumes the exact common pair law. An unresolved small signal cannot simply be declared zero.

## 3. Eight scalar sites at the threshold

Use normalized units $g=1$ with scalar energy shift zero. For $m=2$ let

```math
 R=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix},
 \qquad C=\begin{pmatrix}R&R\\R&R\end{pmatrix},\qquad
 A=\begin{pmatrix}0&C\\ C^{\mathsf T}&0\end{pmatrix}.
```

The graph is the complete bipartite graph on two sets of four. The cycle using the first two vertices in each set has edge product $-1/4$. Site phases cancel in a cycle product, so no change of site phases makes every edge positive.

Write $`S=\left(\begin{smallmatrix}0&I_2\\I_2&0\end{smallmatrix}\right)`$. Then $CC^{\mathsf T}=C^{\mathsf T}C=2(I+S)$. The spectrum of $A$ consists of $2,0,-2$ with multiplicities $2,4,2$, and
$$
 e^{-i\pi A/2}=I-A^2/2=-\mathrm{diag}(S,S).
$$
Every origin therefore transfers perfectly to a unique site at distance two. Each diagonal entry of $A$ vanishes and each diagonal entry of $A^2$ is two. This gives the three spectral weights $1/4,1/2,1/4$ at every site and return amplitude $\cos^2\theta$. At the midpoint the normalized responses are one for self and partner, $1/2$ for each of the four neighbours and zero on the remaining two sites. The latter two are at distance two, yet the two-step amplitudes cancel. Thus replacing $>$ by $\ge$ in (1) would admit this graph.

For every $m>2$ take the Cartesian product with an ordinary $(m-2)$-cube. The generator is the sum on separate factors. Evolution and normalized midpoint responses factor, distances add, and the return amplitude is $\cos^m\theta$. The negative cycle and the threshold ambiguity persist.

## 4. Ten sites that pass the first comparison alone

Take five pairs of sites labelled $j$ on the left and $j$ on the right for $j=1,\ldots,5$. For each $k$ omit the pair $k$ and form a cube on the remaining four pairs. Specifically join every left vertex to every right vertex of a different index. On four pairs this is a three-cube, as is seen by pairing the even three-bit words with their odd complements. Give all edges unit weight. Take the direct sum of the five generators, grouping states of the same physical site together. Each site now has four internal states, indexed by the omitted pair.

The visible graph joins all unlike-index pairs on opposite sides. Within each copy the distances agree with those in the visible graph. They are one between neighbours, two between distinct sites on the same side and three between partners. Thus $m=3$ works at every origin and each internal state transfers to the partner with certainty. The common return amplitude is $\cos^3\theta$.

For self or partner, $D_{yx}=I$. Every other pair is present together in three of the four sectors available to the launch. There $D_{yx}$ is the projection onto these three directions, so
$$
 a_{yx}=3/4,\qquad b_{yx}=3/4,\qquad b_{yx}-a_{yx}^2=3/16.
$$
All first comparisons exceed the strict threshold. The return comparison exposes the hidden sectors. This example uses a direct sum of mechanisms sharing their visible site names. A claim that the visible graph has been recovered from first readings alone would fail here.

## 5. Checks and limits

[The calculation](threshold.py) compares all site pairs at five angles, computes both probabilities from the propagated matrices and checks the projected-moment identities. It includes a positive cube, a cube in different internal bases, the signed example, its Cartesian product with a two-cube and the omitted-pair example. The [output](threshold.txt) is synthetic. The exact arguments above are written mathematics.

The comparison takes the physical site projections, uniform $m$, common timing, preparation and absence of intervening controls as inputs. A change of coordinates mixing sites can change what counts as a site. Recovery up to site-wise unitary bases does not establish that nature chooses this graph or that physical space has $m$ spatial dimensions.
