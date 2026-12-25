# How fast can an answer come home?

[Study](../README.md) · [Four arms](device.py) · [Calibration failure](device.txt) · [Speed calculation](check.py) · [Table](check.txt) · [Lean](Arrival.lean) · [Reports](Arrival-log.txt)

**Result under the [single-carrier assumptions](../Time/README.md).** A laboratory must distinguish two static settings at least $d$ hops away. A common bound $J>0$ applies to the operator norm across each layer cut. Take $\hbar=1$ and a bounded ratio $`\|D\|/J`$ for the remote change. At any fixed fraction below time $d/J$ the maximum difference in unconditional local outcome probabilities tends to zero as $d$ increases. A finite time-independent family attains probability tending to one for the right answer by $d/J+o(d/J)$, with zero probability for the wrong sign at every time. A blank is possible.

The specification includes the distance, coupling budget and laboratory. The lower bound covers arbitrary permitted controls. The example proves attainability on some networks. The [triangle](../Access/README.md) rules out a guarantee on every network.

## 1. Why the round trip needs this much time

Let $X$ count the layer from the laboratory. Write the hopping from each layer to the next as one raising operator $S$. Its norm is at most $J$ because both its input and output blocks are mutually orthogonal. Terms within layers commute with $X$. For $z>0$ the generator of $e^{zX}U(t)e^{-zX}$ replaces $S+S^\dagger$ in the Hamiltonian by $e^z S+e^{-z} S^\dagger$. The Hermitian part of the resulting evolution generator has norm at most $2J\sinh z$. Differentiate the squared norm of an evolving vector and integrate. The tilted propagator has norm at most $\exp(2Jt\sinh z)$. This works with time-dependent controls and pulses preserving the layers. Reversing the tilt gives the inward bound.

Propagation across $m$ layers in either direction over time $t$ therefore costs a factor at most $\exp(-zm+2Jt\sinh z)$. Use this in the two legs of the [compressed propagator estimate](../Time/README.md). For a return outcome impossible under the other setting,

```math
\sqrt{p_1}\le \|D\|T\exp(-2zd+2JT\sinh z).
```

For a general laboratory outcome, the outward leg crosses $d$ layers. In the cut evolution the return to layer one crosses $d-1$ layers. Restoring the cut costs at most $J(T-s)$ times that leg's exponential estimate. The commutator calculation in the time proof gives

```math
|p_1-p_0|\le \|D\|JT^2\exp[-z(2d-1)+2JT\sinh z].
```

If $JT\le(1-\epsilon)d$ with fixed $0<\epsilon<1$, choose a fixed small $z>0$ with $`(1-\epsilon)\sinh z<z`$. Exponential decay beats the polynomial. This is a statement about useful probability in one experiment. A small nonzero tail is consistent with it.

## 2. The observer and the reference

Measure time below in units $1/J$. Use four physical lanes at each layer $1,\ldots,d$. The laboratory at zero has four modes called launch, plus, minus and spare. Couplings between interior layers are the identity. From zero into layer one the hopping block is $`W\,\mathrm{diag}(g,1,1,1)`$ with $`0<g\le1`$ and

```math
W=\tfrac12\begin{pmatrix}
1&1&1&1\\
1&1&-1&-1\\
1&-1&-1&1\\
1&-1&1&-1
\end{pmatrix}.
```

Only the end layer has a potential. It is $\mathrm{diag}(1,s,-1,-s)$ in physical lanes, for unknown sign $s=\pm1$. The first and third lanes supply calibrated references. The second and fourth couple with opposite polarities to the same sign. One can use a conserved two-state source at the far end and replace $s$ by its diagonal sign operator. The reference and the two signed couplings are real physical inputs.

Append separate chains of $L-k$ storage modes to each answer mode inside the laboratory, with $k=2d+1$ and $L\ge k$. Each storage hop has strength one. Include adjoints everywhere. Start with one excitation at launch. All moves conserve that number. A common positive bare energy per excitation adds only a common phase. This can be realized on the one-excitation sector of a spin hopping Hamiltonian. The laboratory pays for the two storage chains. They can occupy additional internal modes. Its growth is counted below.

**Exact reduction.** Write the four columns of $W$ as $`u_0,u_+,u_-,u_*`$. Transport $u_0$ out. At the tip the potential exchanges $u_0$ with $u_s$, since it maps one to the other and squares to identity. Transport $u_s$ home. At the entrance $W^\dagger u_s$ is the correct answer mode. In this ordered orthonormal basis the reachable Hamiltonian is the path on $0,\ldots,L$ with first bond $g$ and all others one. Indeed the outward and inward vectors at the same layer are orthogonal, and every column acts only on its predecessor and successor with these coefficients. The sign appears only at distance $d$, with $`\|D\|=2`$. Each cut norm is one.

Count the answer mode and its storage as ready. In the path coordinates this is $X\ge k$, now using $X$ for progress along the unfolded path. The wrong answer mode and its storage are identically empty. Two local occupation tests with a blank alternative read the sign. No phase pulse, external clock signal or externally scheduled comparison occurs during the journey. **Arrival supplies a ready signal.** It gives no independent elapsed-time measurement. Inspection is still an operation, and a later reversal can erase readiness. For a superposed source this process correlates the output with a sign basis.

## 3. A weak entrance concentrates the arrival

Take

$$
w=\lceil d^{3/4}\rceil,\quad k=2d+1,\quad L=k+3w,\quad
g=\min(1,(8/d)^{1/4}),\qquad
a=(k+w)/2,\quad b=(k+2w)/2 .
$$

The following bound is uniform for **any single undisturbed inspection** at $a\le t\le b$. It does not refer to a first crossing. Write $p_j(t)$ for path occupations, $H$ for the path Hamiltonian, $V=i[H,X]$ and $A=i[H,V]$. For $P_j$ the site projector, direct multiplication gives

```math
\begin{aligned}
A&=2(g^2P_0+(1-g^2)P_1-P_L),\\
i[H,XV+VX]&=8I-2H^2-4(2-g^2)P_0-4(L+1)P_L .
\end{aligned}
```

For example, the second line equals $2V^2+XA+AX$. The squared velocity and $H^2$ have opposite second-neighbour entries. Their sum is diagonal, twice the sum of squared incident bond strengths. The velocity norm is at most two by the row sums. Its initial expectation is zero and $\langle H^2\rangle=g^2$ is conserved.

Put $`p=\int_0^t p_0(u)\,du`$ and $`q=\int_0^t p_L(u)\,du`$. The first line gives $g^2p\le1+q$. Integrate the second twice, using zero initial value and slope of $\langle X^2\rangle$. The negative terms carry weight $t-u\le t$. Thus

$$
\langle X^2\rangle\ge4t^2-g^2t^2-4(2-g^2)t(1+q)/g^2-4(L+1)tq .
$$

The entrance is weak enough to reduce the energy spread and strong enough for the time spent near launch to be small compared with the journey.

## 4. Controlling both tails

Use the tilted propagation estimate on the unfolded path with $J=1$ and $z=b^{-1/3}$. It bounds the whole probability at or beyond $x$ by $\exp(-2zx+4t\sinh z)$, since the initial state is at zero. In particular

$$
q\le Q=\frac{\exp(-2zL+4b\sinh z)}{4\sinh z}.
$$

Integrating the upper probability bound, capped at one, from $2t$ to infinity bounds the positive excess of $X$ over $2t$. Since $X+2t\le L+2b$,

```math
\mathbb E (X^2-4t^2)_+
\le F=(L+2b)\left[2b(\sinh(z)/z-1)+1/(2z)\right].
```

Let $E=g^2b^2+4(2-g^2)b(1+Q)/g^2+4(L+1)bQ$. Each position below $k$ contributes at least $4t^2-k^2$ to the positive deficit. Subtracting the mean from $4t^2$ and adding the excess therefore gives

```math
\Pr(X<k)\le\frac{E+F}{4a^2-k^2}.
```

Here $L-2b=w$, so $Q$ decays faster than any inverse power, $E=O(d^{3/2})$, $F=O(d^{4/3})$ and the denominator has order $d^{7/4}$. The blank probability tends uniformly to zero at least as fast as $O(d^{-1/4})$. The extra laboratory storage is $6w$ modes. The interval length $w/2$ grows, while $b/d$ tends to one. This proves the claimed speed. The [four Lean statements](Arrival.lean) cover the scalar moment and tail implications. The operator identities, tilt and asymptotic proof are written mathematics.

## 5. Checks, limitations and prior work

At distance 1,024 the [41 sampled times](check.txt) give a minimum ready probability of 0.964605. The conservative lower bound across the **entire** interval is about 0.644. At the midpoint the computed probability is 0.975579 versus 0.575242 with an unweakened entrance. Repeated observations can change the dynamics. [Full matrices](device.txt) test the reduction over 2,484 settings. Shifting just the fourth end potential by 0.1 at distance 16 gives a wrong answer probability of about 0.000790 at time 22.5. Exact cancellation requires calibration. More generally a time-independent perturbation of norm $\delta$ changes a previously dark probability to at most $\min(1,\delta^2t^2)$ by the propagator difference integral. Fixed imperfections need not stay harmless on long trips.

[Longhi](https://arxiv.org/abs/quant-ph/0611164) studies decay at a weakly attached end. [Osborne and Linden](https://arxiv.org/abs/quant-ph/0312141) use extended packets. [Banchi et al.](https://arxiv.org/abs/1105.6058) tune end bonds for transfer to a single site. [Faupin, Lemm and Sigal](https://arxiv.org/abs/2110.04313) derive maximal-speed bounds for bosonic transport. Here the target is local discrimination with a return, a single occupied launch mode and an extended receiver. No priority claim is made.

The time bound prices a hop with a specified coupling norm. It does not determine a metre, an absolute speed in nature, the geometry producing the links or the quantum law. Treating graph distance as observed physical distance without calibration would assume part of what the programme seeks to derive.
