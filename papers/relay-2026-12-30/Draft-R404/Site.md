# A local test can find quantum memory before it resolves the shape of its world

**Daniel John Murray · Bounded Observer R404 · 30 December 2026 · A conditional bridge between two experiments**

[Hidden memory test](Hidden.md) · [Wave geometry](Transport.md) · [Conserved charge](Charge.md) · [Checks](site_wave.py) · [Output](site_wave.txt) · [Scalar proof](Site.lean)

A qubit stays at one site. A wave can leave the site and return. The observer can prepare a pair, retain one half and compare it with the qubit. The observer has no direct measurement on the rest of the wave. **How much of the outside world does that reveal?**

In the model below, the same short experiment certifies an entangled memory on every member of a large class of finite networks. Yet two members can agree to arbitrarily high order in all short local experiments while their slowest frequencies separate without bound. The distinction is between detecting a quantum connection and identifying the world that carries it.

## 1. Precisely which physical inputs?

Use the single-excitation, self-adjoint wave generator and root $o$ of [Transport](Transport.md), or more generally

```math
 D=\begin{pmatrix}0&C^\dagger\\ C&0\end{pmatrix},\quad
 M=C^\dagger C,\quad
 \langle o|M|o\rangle=1,\quad 0\le M\le2I
```

in finite dimension with $o$ a vertex state in the first summand. Time is in units of the inverse root coupling, with $\hbar=1$. A dark root with zero coupling is excluded. The root spectral measure of $M$ has mean one and variance $\rho=\langle o|M^2|o\rangle-1\le1$. When $M=I-P$ for a symmetric loopless walk, $`\rho=(P^2)_{oo}`$. Write the root and the rest as

```math
 D=\begin{pmatrix}0&v^\dagger\\v&H\end{pmatrix},\quad \|v\|=1.
```

The remaining space includes all edges. The vertex-to-edge incidence, the spectral bound, the qubit and the particular interaction below are physical model inputs. We do not assume edge lengths, a spatial metric or a continuum limit.

The memory has a single root state and a copy of a three-dimensional vector label at each other position. The visible qubit $A$ stays accessible at the root. With Pauli matrices define
$$
 \Omega\xi=\frac1{\sqrt3}\sum_{j=1}^3\sigma_j\xi\otimes |j\rangle .
$$
Take $U=I$ as the expected local motion. For root qubit amplitude $\xi$ and exterior amplitudes $y_u\in A\otimes\mathbb C^3$, define a **single time-independent Hamiltonian**

```math
 \mathcal H(\xi,y)=
 \left(\sum_u \bar v_u\Omega^\dagger y_u,\
 \left(v_u\Omega\xi+\sum_w H_{uw} y_w\right)_u\right).
```

Self-adjointness follows by pairing the two couplings. Only the edges incident on the root can interact with the qubit in the incidence example. Propagation away from it is identity on the qubit and vector label. The coupling is invariant under simultaneous spin and vector rotations by [the intertwining identity](Charge.md). Thus the example admits a conserved total charge even though the visible qubit can exchange it with its surroundings. The coefficients are a choice. In particular they have not been derived from bounded observation.

## 2. Two pulse lengths and three probabilities

Prepare the root memory state. Launch the qubit with an isolated reference in a maximally entangled state. Use [the three comparisons](Hidden.md), with identical time $t$ for each turn. Put

```math
 e^{-itD}=\begin{pmatrix} A&k\\ h&T\end{pmatrix},\quad
 T_0=e^{-itH},\quad
 F=\langle o|e^{-2itD}|o\rangle,\quad b=1-A^2 .
```

$A$ and $F$ are real because they are the means of $\cos(t\sqrt M)$ and $\cos(2t\sqrt M)$ in root spectral notation. The joint visible and hidden dynamics splits into the root plus the $\Omega$ copies, where it is exactly $D$ acting on position, and their orthogonal exterior complement, where it is $H$. The Pauli matrices have zero trace, so every exterior amplitude from this launch puts the pair in the disagreeing sector. The three correct probabilities are

```math
 a=A^2,\qquad f=F^2,\qquad c=A^4+\left\|\frac{T+2T_0}{3}h\right\|^2. \tag{1}
```

Indeed the hidden state at the replacement has root weight $A^2$ and exterior block $|h\rangle\langle h|\otimes I_3/3$ with no cross term. The normalized visible trace of the pulse has root block $A$, zero off-diagonal blocks, and exterior block $(T+2T_0)/3$ on each vector component. This follows from the normalized visible trace of $\Omega\Omega^\dagger$ being $I_3/3$. This argument accounts for the other spin sectors that a replacement can populate.

The measurable witness of [Hidden](Hidden.md) is $G=a+c-1-\sqrt f$. It is nonpositive for positive-partial-transpose memory, including all classical histories under the stated controls. When $F\ge0$, write

```math
 \epsilon=1+F-2A^2=2\mathrm{Var}_o(\cos(t\sqrt M)) .
```

Since $kh=F-A^2$, unitarity gives $`\|Th\|^2=b-(F-A^2)^2`$. Expanding the squared norm of the weighted average in (1) now yields

```math
 \boxed{G=b^2-\epsilon-\frac{(F-A^2)^2}{3}
              -\frac29\|(T-T_0)h\|^2.} \tag{2}
```

The last term is the effect of the sectors missed by the unperturbed launch. Replacing $T_0$ by identity in a moving exterior would describe a different generator.

## 3. A positive signal without fitting the geometry

**Theorem.** At $t=1/2$ every generator above gives $G>1/600$. At $t=2/3$, every example with $\rho\le1/2$ gives $G>1/30$. Both periodic webs of [Transport](Transport.md) give $G>3/40$ at the latter time, for every allowed size and aspect ratio.

For these times $F\ge1-2t^2>0$. Since $2A^2-1\le F\le1$, $|F-A^2|\le b$. The function of $\lambda$ given by $\cos(t\sqrt\lambda)$ is $t^2/2$-Lipschitz from its derivative, including at zero. Comparing with the value at the mean $\lambda=1$ gives $\epsilon\le t^4\rho/2$. For an exterior unit input the absolute amplitude at the root at time $s$ is at most $s$, by integrating the root equation and using $`\|v\|=1`$. Integrating the exterior equation relative to $T_0$ then gives $`\|T-T_0\|\le t^2/2`$. Hence
$$
 G\ge\frac23 b^2-\frac{t^4\rho}{2}-\frac{t^4b}{18}. \tag{3}
$$

The elementary cosine bounds give $1-t^2/2\le A\le1-t^2/2+(1+\rho)t^4/24$. At $t=1/2$ we have $7/8\le A\le169/192$ so $9/40\le b\le15/64$. Substitution into (3) proves the first claim. At $t=2/3$ and $\rho\le1/2$, $7/9\le A\le64/81$ so $3/8\le b\le1$. These bounds prove the second. For the six-tetrahedra rule,
$$
 \rho=2(4\cdot6^2+3\cdot4^2)/72^2=2/27
$$
and the same substitution gives the third. The lower bounds are deliberately conservative. [Lean](Site.lean) checks their scalar reductions.

At very short times (2) also gives
$$
 \lim_{t\downarrow0}G/t^4=2/3-\rho/2 .
$$
Indeed $b=t^2+O(t^4)$, $\epsilon=t^4\rho/2+O(t^6)$ and the final squared norm is $O(t^6)$. Thus the leading coefficient identifies a local second return moment within the model. Measuring a fourth-order term requires substantial precision.

## 4. What remains invisible

Take the equal and thin finite periodic webs of [Transport](Transport.md), with shortest period $`h_*`$ in the thin web. Both satisfy the same positive bound, although the thin-to-equal ratio of slowest positive frequencies tends to zero along $`L=h_*^2`$. Both frequencies tend to zero. The reciprocal ratio is unbounded while the absolute difference shrinks. The first difference in their scalar root return series is at degree $`2h_*`$. Since the returns start at one, the first difference in $a=A^2$ is at the same degree.

This short-time obstruction also applies to the replacement experiment. Expand the two pulses on the ket and bra. Each term is a pair of walks from the root on the vertex-edge incidence graph with a common end after tracing position. Insertions at fixed times act on the qubit, retained systems and reader only. They leave the position unchanged. Walking the ket path and then the reversed bra path makes a closed walk. If there are fewer than $`2h_*`$ incidence hops in total, this walk cannot wind on either quotient. Every lift then has the same edge orientations, weights and encounters with the distinguished root. In particular a path can encounter a different lift of the root only after at least $`2h_*`$ hops. Thus all coefficients at these lower degrees agree, including the spin factors. Using $`\|\mathcal H\|\le\sqrt2`$ by the sector decomposition gives the same exponential-series tail bound as in [Transport](Transport.md) for fixed total time. Early signals can be nonzero, but distinguishing them can require arbitrarily many launches.

For a long observation one may add the stationary local reference of that study. It carries the root qubit as a spectator and can interfere with the returning scalar amplitude. This is an additional physical capability. The two random waiting stages then resolve the geometries with finite resources for fixed size. The three rates alone do not give that uniform cost guarantee.

**Interpretation.** In this family an observer can establish that its local pair is entangled with memory outside it before the same observer has the precision to identify the global geometry. The apparatus has a physical coupling to that memory. Tensor structure, the Hamiltonian, calibrated comparisons, repeated launch conditions and the clock remain explicit inputs. This is a model linking two branches, with no claim that the physical universe implements this network.
