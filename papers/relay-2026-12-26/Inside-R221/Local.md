# The price of a local display

**R221 · A bounded-degree alternative to a collective projector**

[Guide](README.md) · [One contact](Leakage.md) · [Collective version](Flag.md) · [Limits](Failure.md)

The efficient quantum test in [Tags](Tags.md) lets many particles contribute to one joint measurement. Here we restrict each term to a fixed number of neighbours and produce one actual output bit. The resource tradeoff changes. We obtain a lower and upper estimate for the coupling strength within two powers of a logarithm. We also obtain a different, more expensive sufficient particle count.

## 1 · What the network must do

Fix $n\ge2$ and two classes of single-contact systems as in [Flag](Flag.md). For this construction take bounded finite chains of fixed maximum length. The site basis and the contact location are available physically. There can be arbitrary detunings. The apparatus may use identical independent lanes, each exposed to the same unknown law. It is a stronger resource assumption than a single arbitrary hidden sample. All lanes start together. We require the answer on a single output register with fixed error $\epsilon<1/4$ at every possible single inspection time in $[T,2T]$. The Hamiltonian is time independent and preserves particle number. We use fixed time units, and let $T\downarrow0$.

Assume an interaction graph of uniformly bounded degree and terms of bounded support size. Use a fixed-dimensional subsystem at each vertex. Suppose the sum of operator norms of terms incident on any vertex, under either hypothesis, is at most $G$. The laws differ by local changes whose corresponding sum is at most $h$ independent of $T$, with the *same* initial state. Controller parameters may depend on $T$ but are identical under both laws. This prevents concealing the correct answer in a large law-dependent drive.

**Result.** For a nontrivial pair with $h$ fixed, any such display requires

$$
 GT=\Omega(\log(1/T)).
$$

For the contact test, an autonomous construction on a bounded-degree graph suffices with

$$
 GT=O(\log^3(1/T)),\qquad
 M=O_\epsilon(T^{-2n^2})
$$

lanes of $n$ signal fermions each, $O(M\log^3(1/T))$ vertices in all. Constants can depend on the fixed systems or the uniform bounds in [Flag](Flag.md). The rate estimates give $\log G_{\min}/\log(1/T)\to1$ **for strength optimized with unrestricted system size**. They leave a logarithmic gap and give no converse for the particle cost. Graph locality is used without assuming that a binary tree embeds with short edges at fixed density in three spatial dimensions.

## 2 · Why parallelism cannot make an arbitrarily fast local answer

Write $D_b=\sum_Z D_{b,Z}$ for the generators on a common collection of supports $Z$ of size at most $s$, filling missing terms with zeros. For a single-site output effect $P$, let $\tau_t(P)=e^{itD_0}Pe^{-itD_0}$. Set

```math
 C_Z(t)=\sup_{\|B\|\le1,\ B\ {\rm on}\ Z}\|[\tau_t(P),B]\|.
```

The commutator obeys

```math
 C_Z(t)\le C_Z(0)+2\sum_{Y:Y\cap Z\ne\emptyset}\|D_{0,Y}\|\int_0^t C_Y(u)\,du.
```

Indeed differentiate $[\tau_t(P),B]$. The terms disjoint from $Z$ generate a homogeneous commutator evolution preserving norm. Each remaining term contributes $i[[D_{0,Y},\tau_t(P)],B]$ with norm at most $`2\|D_{0,Y}\|C_Y(t)`$. This also works for even fermionic terms on disjoint supports.

For $h>0$ use the weights $`w_Z=\|D_{1,Z}-D_{0,Z}\|/h+\|D_{0,Z}\|/G`$ assuming $G>0$. The sum at any vertex is at most two. Multiply the inequality by $w_Z$ and sum over $Z$. The initial sum is at most four. For each $Y$, the intersecting weights sum to at most $2s$. Gronwall gives $\sum w_Z C_Z(t)\le4e^{4sGt}$. The Duhamel comparison between the two evolved output effects now bounds the difference of their expectations by

```math
 h\int_0^T\sum_Z w_Z C_Z(t)\,dt\le 4hT e^{4sGT}.
```

Discrimination with error at most $\epsilon$ under each hypothesis needs a difference at least $1-2\epsilon$. Taking logarithms proves the lower bound. The constant is conservative. The conclusion is independent of initial entanglement, total number of sites and volume.

## 3 · A fermion witness in each lane

Fill the $n$ accessible one-particle modes once each with identical spinless fermions. The hidden orbitals are initially empty. Let $\psi$ be that launch and $D$ the free number-conserving many-particle generator in a lane. Let $P$ project onto **no surviving laboratory particle**. The probability is

```math
 p(t)=\|P e^{-itD}\psi\|^2
 =\|\wedge^n L(t)\|^2=\det Q(t).
```

The launch exterior power has dimension one. This identity is the squared volume formula for the images of the $n$ occupied orbitals under the hidden transfer matrix. Fewer than $n$ hidden cyclic directions imply zero at all times. Otherwise [equation (1)](Leakage.md) gives

$$
 p(t)\sim c t^{2n^2},\qquad c=\prod_{j=1}^n c_j>0 .
$$

We used $\sum_{j=1}^n(4j-2)=2n^2$. This is a much rarer witness than detecting the weakest direction with a collective tag measurement. Put $r=n^2$. Analyticity of the finite evolution and the probability estimate imply

```math
 \|P e^{-itD}\psi\|\le C t^r,\qquad
 \|P D e^{-itD}\psi\|\le C t^{r-1}.
```

Indeed the projected Taylor coefficients below degree $r$ must vanish or the norm would have lower order. The uniform remainder follows from the bounded norm of $D$ at fixed $n$.

In an ideal comparison flip a fresh local bit if $P$ holds at $`t_*=T/2`$. Use $M$ lanes, rounded up to a power of two. The probability of all zeros under the full hypothesis is $`(1-p(t_*))^M`$. Choose $M$ of order $T^{-2r}$ to make it at most $\epsilon/4$. Under the deficient hypothesis every bit is zero. A reversible binary tree can combine the bits by writing the OR of two children into a fresh target via controlled XOR, leaving both children available. We next implement both the leaf snapshots and the tree without switches.

## 4 · A short gate window from a line of two-level sites

Use a separate one-marker line for each gate. For an integer $D_c$ its sites are $0,\ldots,D_c$. Edge $j\to j+1$ has hopping rate

$$
 J_j=\frac{\pi}{4T}\sqrt{(j+1)(D_c-j)}.
$$

The marker starts at zero. This is the restriction of $D_c$ independent two-level flips at rate $\pi/(4T)$ to the permutation-symmetric space, as follows by counting strings of given weight. Thus the position $X(t)$ has binomial law with parameter $p_c(t)=\sin^2(\pi t/(4T))$.

For centre time $s\in[T/2,7T/8]$ set $b=\lceil D_c p_c(s)\rceil$ and write $R$ for positions $\ge b$. To implement a self-inverse operation $V$ on nearby data, multiply the forward and reverse hopping on the one cut edge by $V$. In the absence of other dynamics on those data, conjugation by $U=I-R+RV$ removes the gate exactly. Identities on spectators are implicit.

The probability $w_s(t)$ of being on the wrong side of the cut relative to time $s$ satisfies, uniformly for $0\le t\le2T$,

$$
 w_s(t)\le\exp[-c_0 D_c (t-s)^2/T^2].
$$

Indeed the secant slope of $\sin^2(\pi x/4)$ between $x=t/T$ and $s/T$ is bounded below by a positive constant by strict monotonicity and the positive derivative on the central interval. The cut uses the exact real threshold, rounded up for a discrete position. Apply the binomial tail inequality $\Pr(\bar X-p\ge h)\le e^{-2D_c h^2}$ and its reflection. This follows by exponentiating the sum and bounding the second derivative of the centred single-bit log moment generator by $1/4$, the largest tilted Bernoulli variance. A corresponding gate-endpoint norm outside $`|t-s|<w`$ is at most $\exp(-c_1 D_c w^2/T^2)$ when $D_c w/T$ is sufficiently large, since the endpoints differ from threshold by at most one lattice step.

## 5 · A snapshot of a rare event with controlled disturbance

At each leaf $V=(I-P)\otimes I+P\otimes X$ with $X$ the bit flip. In the frame conjugated by $U$, the clock is bare and the data Hamiltonian equals $D$ on the left and $VDV$ on the right, extending $D$ by identity on the bit. Compare it with a fictitious clock-independent change from $D$ to $VDV$ exactly at $`s=t_*`$. In this frame the comparison state is a product of the free clock and data $\zeta(t)$,

```math
 \zeta(t)=
 \begin{cases}
 e^{-itD}\psi_0 & t\le s,\\
 V e^{-i(t-s)D} V e^{-isD}\psi_0 & t\ge s,
 \end{cases}
```

where $\psi_0$ includes the zero bit. For $0\le t\le2T$,

```math
 \|(VDV-D)\zeta(t)\|\le C T^{r-1}.
```

For the bare data state expand $VDV-D=VD(V-I)+(V-I)D$ and use section 3. After $s$ the comparison state differs from the bare one by $O(T^r)$ since each occurrence of $V-I$ on a bare evolved state is bounded by twice its empty amplitude. Boundedness of $D$ proves the estimate in that range too.

Duhamel's identity applied to the product comparison state now bounds each leaf vector discrepancy over $[0,2T]$ by

```math
 C T^{r-1}\int_0^{2T}\sqrt{w_s(t)}\,dt\le C' T^r/\sqrt{D_c}.
```

For independent leaves before the tree is applied, trace distance of the two product pure states is at most the square root of the sum of squared individual vector discrepancies, by multiplying their squared overlaps. It is $O(\sqrt M T^r/\sqrt{D_c})=O_\epsilon(D_c^{-1/2})$. This square-root aggregation and the vanishing through order $r-1$ are essential. A generic error per gate independent of signal size could overwhelm the rare event.

## 6 · Combining the lanes with no scheduled intervention

Let $d=\log_2 M$ and space the $d$ internal gate centres evenly after $T/2$, at $s_j=T/2+j T/[3(d+1)]$. Give each centre including the leaves a window of radius $w=T/[10(d+1)]$. These are disjoint by level. Use $D_c=\lceil C_2(d+1)^3\rceil$ on every line.

To justify simultaneous clocks, define a reference evolution for the proof. Outside each window replace the controlled edge by a bare one. Inside retain the physical edge. In this reference evolution compare successively, in time order, to the free clocks with instantaneous gates at their centres on the data. The following details bound the effect of all replacements.

* Up to the end of the leaf window, first compare leaves to the always-on isolated leaf systems. On the isolated **actual** evolution one cannot directly use the bare clock tail bound, as the evolving data react back. Instead use section 5 on the conjugated comparison **path** at every instant. The residual norm of that path under either leaf Hamiltonian differs by at most $2\max J_j$ times the free marker norm on the cut endpoints outside the window. Undoing $U$ leaves those endpoint probabilities unchanged. Integrating over the full duration gives extra vector error $O(D_c e^{-c_1 D_c w^2/T^2})$ per leaf for the windowed version. At window end undoing $U$ agrees with applying $V$ on all positions up to exponentially small error. Thus both isolated versions agree with ideal data and free clocks there, in product trace distance as in section 5.
* For precision in the simultaneous argument, compare the **actual** evolution on the leaf window and preceding times to the tensor product of the exact always-on leaf systems and free internal lines. Only internal edges differ. Their free endpoint tails bound the integrated discrepancy by $O(M D_c e^{-c_1 D_c w^2/T^2})$. At leaf window end replace the isolated leaf outputs by the ideal products just obtained. This avoids multiplying a small individual leaf error by the total speed of all other gates.
* In each later window, start from the ideal data at its beginning and free clock states. The leaf signal dynamics now act on particles away from the bits in the comparison system and commute with the current data gates. Gates in that level have disjoint data supports. Their always-on solution within the window is obtained by dressing the free clocks and data by their respective $U$ at each instant. The initial discrepancy from applying $U$ on the left tail is at most twice the square root of its wrong-side probability per gate. At window end the dressing agrees with the completed level up to the analogous tail. Every inactive line is free during this comparison. Its small endpoint norm bounds the discrepancy caused by leaving its actual gate on, by Duhamel. This includes the old leaf edges even though their bits are now used as inputs. Between windows all comparison clocks are free. No bound on the norm of all data Hamiltonians multiplied together is required.

Trace distance errors add over the window divisions by unitary invariance and the triangle inequality. For every $u\in[T,2T]$ the resulting error relative to a correct sequence of ideal operations is bounded by

$$
 O_\epsilon(D_c^{-1/2})+
 O(M(d+1)D_c e^{-c_3 D_c/(d+1)^2}).
$$

Take $C_2$ sufficiently large. This tends to zero as $T\downarrow0$. The windowed and instantaneous systems are comparisons only. The physical network uses all edges at all times.

Under the deficient law the empty condition never has amplitude. The bare evolution with all bits zero and free clocks then solves the exact equations since every controlled edge acts as identity on those data. Thus there are exactly zero false positives. The output bit 0 is also the initial value. A distinct ready flag can be added on the last edge by writing either answer into a separate blank. The same error bound holds.

All line edges are ordinary two-site exchanges on a one-marker sector, with a single fixed-size data operation at one edge per line. Every data bit is written by one edge and enters only one parent. Each lane couples just its $n$ laboratory sites to its leaf gate. Thus degrees, term arities and site dimensions are bounded for fixed $n$. The largest incident strength is $O(D_c/T)$, and the number of sites is $O(M D_c)$. Static offsets can make the spectrum nonnegative. Construction, carrier energy, identical lanes, synchronization of launch and clock fabrication are additional resources. There is no implication that finite-density matter in three dimensions realizes this graph at the same cost.
