# What if the observer has to build the apparatus out of pairs?

**Daniel John Murray · R394 · Main mathematical draft · 29 December 2026**

[Guide](README.md) · [The local machine](Machine.md) · [Counts](assembly.py) · [Results](assembly.txt) · [R393 theorem](../Draft-R393/Inside.md)

A reader in the previous experiment could redirect a large number of clock hands in a single interaction. That ability is an enormous physical assumption. Here each action in a fixed generator involves at most **two sites**, the source sites are individual qubits, the clock is part of the reader, and no gate is externally switched. We pay for the full space of the timing device and its stored program, even the states it should never use.

The answer for this class of readers is the same limiting price as before, under the time and hardware qualifications below. A very small record of a rare global event can require an extremely complicated reader. Reducing the order of an interaction does not bound the effort of building it.

## 1. Exactly what is being tested

Use thermal units. A source has $n$ qubits with the maximally mixed input. The reference generator is $A_0=-G\sum_i Y_i$, $G>0$, with the Pauli sign $Y_i$ diagonal in the word basis. Equivalently a negative sign costs $2G$ above its ground energy. Other generators $A$ on this space are allowed. The price of the source is

```math
 C(A)=D(I/2^n\Vert e^{-A}/\mathrm{Tr}\, e^{-A}).
```

We use nats. We seek the least price compatible with the tests, without assuming nature minimizes anything.

A reader has initial pure product state $|0\rangle$ (local labels can differ), dimension $D$, internal energy $B\ge0$ with $B|0\rangle=0$, and a fixed joint generator
$$
 H_A=A\otimes I+I\otimes B+K.
$$
Here $K$ includes all propagation and computation terms. Require $`\|K\|\le\eta`$ for fixed $\eta>0$ on the **whole** space. Require every term in $B,K$ to act on at most two sites, counting all clock elements and control states. The interaction graph need not live in a Euclidean space. We use no geometric distance, switching, extra copies, new blank bits or heat supply during a trial.

A design family has fixed finite bounds on individual site dimension, number of incident terms per site and norm per term, independent of $n$. Different families may have different bounds. The construction uses qubit sources, qubit flags and memory, a finite pulse alphabet and a routing element with polynomially many states in a chosen block size. It **does not** establish the result with a single preassigned maximum coordination or with every site a qubit. The total description length of its wiring and precision of its rates are separate from thermal preparation.

Let $T_n/n\to\infty$ with $\log T_n=o(n)$. Choose a budget $b>0$ and any positive preparation allowance $\xi$. Allow all the above families with

```math
 D\le D_n,\quad \log D_n/n\to b,\qquad
 \limsup \log\mathrm{Tr}\,e^{-B}/n\le \xi.
```

The integer caps are common to all designs. The second quantity is exactly the ready state's excess free energy per source site in the isolated reader. The joint initial cost differs from $`C(A)+\log\mathrm{Tr}\,e^{-B}`$ by at most $2\eta$ by the mean interaction and eigenvalue bounds.

**Comparison.** For each fixed reader family compare output distributions under the same reader at the two installations. Even a single measurement whose contrast is required throughout $[T_n/3,T_n]$ is sufficient for the lower bound. In the other direction we exhibit alternatives that survive arbitrary final measurements on the joint system at every time up to $T_n$. There is no charge for reading the final label. A random choice of one local flag, independent of the system, suffices in the lower bound.

## 2. The price and the quantifiers

Put $I(q)=[(1+q)\log(1+q)+(1-q)\log(1-q)]/2$ and

```math
 R_G(b)=\max_{0\le q\le1,\ I(q)\le b}\{Gq-I(q)\}.
```

If a sequence of alternatives passes every allowed family, in the sense that the difference in output probabilities tends to zero even just at the most favourable common inspection time for each binary test, then
$$
 \boxed{\liminf_n C(A_n)/n\ \ge R_G(b).} \tag{1}
$$
For any $\delta>0$, one such fixed family enforces a lower bound within $\delta$ of the right side. Its local bounds and wiring depend on $\delta,G,b,\xi$, not on the rival. There is no growing collective control hidden inside a single source site.

With the same cap there is a passing alternative attaining the limit. The zero budget case with a specified subexponential cap follows from nonnegativity and the same upper construction. One may also allow all families whose limiting upper memory rate is **strictly** below $b>0$, as shown in section 5.

The reference and the reader use one- and two-site interactions. The price in this theorem is minimized over **all rival sources**, including high-order rivals. Restricting the rival as well is a different test, addressed in [Source](Source.md).

## 3. How a local machine pays for its record

Choose $`0<q<1`$ with $`I(q)<b`$ and $Gq>I(q)$. These choices can approach the optimum because $`I'(q)=\mathrm{atanh}\,q`$ and $G>0$. Fix a large integer $s$, put $l=\lfloor qs/2\rfloor$ and $\lambda=2Gl$. A block of $s$ clocks has $k$ negative signs. For every word with $|k-s/2|\le s^{2/3}$, move to a word with $k-l$ negative signs. The interval is inside $[l,s]$ eventually. The omitted input probability is at most $1/(4s^{1/3})$ by the variance of the count.

In each layer number the words from zero. Divide their ranks by $\binom{s}{k-l}$. Use the remainder as the output rank and keep the quotient in $c$ bits, where

```math
 c=\min\left\{a\ge0:\ \binom{s}{k}\le 2^a\binom{s}{k-l}\text{ for every selected } k\right\}
```

over integers. The output weight recovers $k$. Division with remainder then recovers the input. Distinct successful words never collide. A flag distinguishes success from an unchanged input outside the window. The uniform entropy estimate $`\log\binom{s}{j}=s\,h(j/s)+O(\log(s+1))`$ with binary entropy $h$ gives $c\log 2/s\to I(q)$. The convergence over selected $k$ follows by continuity since their fractions approach $1/2$ uniformly.

For label bits $z_i$ and success bit $f$, use the diagonal reader energy
$$
 B_{\rm record}=\lambda f+J\sum_{i=1}^c (1-f)z_i,\qquad
 Z_{\rm record}=(1+e^{-J})^c+2^c e^{-\lambda}.
$$
Each term is one- or two-site. A blank has energy zero. On success the whole energy drop goes into the flag and the labels become degenerate. The alternative with free labels even when blank would cost at least $c\log 2$ to initialize. Here choose $J=\log s$. The first summand of $Z$ has log $O(1)$ and the second decays exponentially since $Gq>I(q)$. Thus $\log Z_{\rm record}/s\to0$. This uses growing strength and fan-out **across accuracies**. [Storage](Storage.md) explains why a fixed cap on incident energy matters.

[Machine](Machine.md) proves that the operation can run on $m$ blocks sharing a program, with no externally timed gates. The full reader on this module has dimension $`D_*`$ and partition function $`Z_*`$ satisfying

```math
 \log D_*\le m(c+1)\log 2+L,\quad
 \log Z_*\le m\log Z_{\rm record}+L,
```

$$
 L=m[\log d_{\rm port}+(12C-1)\log7]+P\log6+w\log2 .
$$
Here $C=\lceil\sqrt s\rceil$, $d_{\rm port}$ is polynomial in $s$, $P$ is the number of commands, and $w$ is the number of reusable scratch bits. The program may be exponentially long in $s$. At fixed $s$ choose $m$ large enough that $(P\log6+w\log2)/m\le1$. The remaining overhead divided by $sm$ vanishes with $s$. No restriction to the valid timing states is used in counting dimensions.

Tile the input with $M=\lfloor n/(sm)\rfloor$ independent modules, leaving fewer than $sm$ sites untouched. Put $p=m(4P+3)$. Each module uses at most $Q$ coupling terms of norm $\kappa=Cp/T_n$ each, with $Q$ finite at fixed design. Thus $`\|K\|\le MQ\kappa\le\eta`$ eventually. Small sizes can use the idle one-state reader. For each sufficiently large fixed design, both budgets hold for all sufficiently large $n$. In a reference module, the probability of still being in the operating part of its program at any allowed late inspection is at most
$$
 \epsilon_s=9/C^2+4(e/6)^{12Cp}/(1-1/6).
$$
All later positions have exactly the desired records. Hence the mean probability of an activated flag in the reference is at least $1-1/(4s^{1/3})-\epsilon_s$. This is a first reading. No sequence of interventions or exact clock synchronization is assumed.

## 4. Why the rival must pay

Write $\bar f$ for the mean flag probability at the rival's read. For the source and reader joint state $\rho$ under joint unitary evolution the entropy stays $n\log2$. Positivity of relative entropy with respect to $\tau_A\otimes I/D$ gives

```math
 C(A)\ \ge\ \langle A\rangle_{\rm in}-\langle A\rangle_{\rm out}-\log D
 \ \ge\ \lambda mM\bar f-\log D-2\|K\| .
```

The second step uses total energy conservation, zero initial reader energy and $B\ge\lambda\sum f_j$. It works even for coherences and correlations under an entirely different source Hamiltonian. At any passing inspection time the reference lower bound applies up to $o_n(1)$. First take the lower limit in $n$ at fixed design. We obtain

```math
 \liminf C(A_n)/n\ge
 \frac{\lambda}{s}\left(1-\frac{1}{4s^{1/3}}-\epsilon_s\right)
 -\frac{\log D_*}{sm}.
```

Then send $s$ to infinity in this family of inequalities and optimize $q$. This gives (1). Each approximation uses fixed finite hardware bounds. A claim that **one** fixed hardware bound achieves the exact optimum would change these quantifiers.

## 5. The other direction and a memory threshold

Write $S=\sum_i Y_i$ and $`A_a=-GS+G(|S|-a)_+`$. As proved in [R393, section 2](../Draft-R393/Inside.md), any change confined to a common reducing subspace with source fraction $\rho$ changes final probabilities by at most
$$
 (1+4\eta T_n D_n)\rho.
$$
For $b<\log2$ choose $a$ rounded up in the parity of $n$ from $n I^{-1}((\log(1+4\eta T_n D_n)+\sqrt n)/n)$, for sufficiently large $n$. Then $\rho\le2e^{-nI(a/n)}$, and the total bound tends to zero. The limiting price is the maximum of $`Gx-G(|x|-\lim a/n)_+-I(x)`$ over $[-1,1]$, by grouping words by sign count. The mean correction per site vanishes since $\mathbb E|S|\le\sqrt n$. The maximum is $R_G(b)$. For strict individual rates below $b$ the fixed cut $a/n\to I^{-1}(b)$ suffices, since each family has exponential slack. For $b\ge\log2$ use the reference. This proves sharpness.

There is also a sharp threshold away from its endpoint for the **particular** rival with $a/n\to q_0\in(0,\tanh G)$. Below $I(q_0)$ no family sees it. Above $I(q_0)$ choose $`q_0<q<\tanh G`$ inside the budget. The rival obeys $A_a\ge-Ga$ and $\langle A_a\rangle_{\rm in}\le G\sqrt n$, so energy conservation alone gives
$$
 \bar f_{\rm rival}\le (Ga+G\sqrt n+2\eta)/(\lambda mM).
$$
As $s$ increases the large-$`n`$ upper limit approaches at most $q_0/q$, whereas the reference lower bound tends to one. Thus **one sufficiently accurate fixed design** separates them. Equality of memory exponents is left open for this detection question. The price theorem above already holds at the stated common cap.

## 6. What pays for time?

For fixed accuracy, a deadline $T_n=A n$ also works if $A\ge QCp/(sm\eta)$ is large enough for that design. [Speed](Speed.md) gives a converse of linear order against the specified rival when each term changes at most a fixed number of source signs. The constants can be extremely far apart.

If only bounded incident strengths are required, choose a small fixed positive $\kappa$ and take a fixed inspection interval $[Cp/(3\kappa),Cp/\kappa]$ per design. The loss per site in the certificate is at most $2Q\kappa/(sm)$ and can be made as small as desired. The upper proof survives with any fixed linear coupling bound because its logarithm is sublinear. Thus for any target accuracy a finite time independent of $n$ suffices in this variant, at potentially enormous total strength and construction cost. To allow all these fixed windows take a common growing subexponential deadline, with tests selectable earlier. This statement concerns the **bare** preparation budgets. For the constructed reader even the joint correction per site can be made arbitrarily small.

The finite model exposes a distinction between knowing a mathematical compression exists and paying for a physical procedure to carry it out. It supplies neither a law selecting this design nor a physical reason that the available sites, energy scales and graph should have these properties. Nothing here measures a system in nature.
