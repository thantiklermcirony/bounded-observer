# Which distances can an observer know?

**Daniel John Murray · Bounded Observer · R366 · 29 December 2026 · Local working paper**

Two observers can exchange messages forever without being able to count how many steps separate them. In the example below there really is a signal. One extra knob, set before the experiment starts, makes the difference visible. The second half of the paper gives a general recovery theorem with bounded controls.

[Integer certificate](decision.py) · [Output](decision.txt) · [Matrix checks](hidden.py) · [Output](hidden.txt) · [Recovery checks](static.py) · [Output](static.txt) · [Preceding paper](../Draft-R365/Distance.pdf)

## 1. Two indistinguishable routes

Assume finite complex quantum mechanics with $\hbar=1$. Fix five labelled qubits. Sites 0 and 4 are accessible and sites 1 to 3 start in $|000\rangle$. Each edge records a nonzero two-site Pauli interaction. Consider

```math
\begin{aligned}
H_4&=X_0 Z_1 + Z_1 + X_1 + Z_1Y_2 + X_2X_3 + Z_3 + X_3Y_4,\\
H_3&=X_0 Z_1 + Z_1 + X_1 X_3 + Z_1Y_2 + X_2X_3 + Z_1 Z_3 + X_3Y_4 .
\end{aligned}
```

Both graphs are connected. The first has distance four from 0 to 4. The second has a three-edge route through sites 1 and 3. Let $W$ be a controlled NOT with control 1 and target 3. It fixes the initial hidden state and $H_3=WH_4W^\dagger$. It acts as the identity on both endpoints and any external memory.

Consequently **all endpoint transcripts agree**. Conditional on any history, the two unnormalized total states are related by conjugation with $W$. Waiting preserves this relation, as does every outcome map on the endpoints and accessible ancillas. Taking the trace proves equality of each branch probability. This induction includes adaptive waits, feedback, postselection with nonzero probability and repeated endpoint resets. Reinitializing the hidden system in its given state is also compatible. A probe of an internal site need not be.

This is a functioning channel. Set site 0 to $X_0=+1$ or $-1$ and initialize all others along positive $Z$. Read $X_4$. The difference between the two expectations has zero derivatives through order seven and eighth derivative 1024 in both networks. A short exact calculation is to start with $O_0=X_4$, iterate $O_{j+1}=i[H_4,O_j]$ and trace against $X_0\otimes(|0\rangle\langle0|)^{\otimes4}$. All entries here are small Gaussian integers. The [matrix calculation](hidden.py) checks both Hamiltonians.

The hidden transformation mixes two internal factors. For observers confined to the ends, the number of hidden links is a property of the chosen realization. No increase in endpoint sample size can settle it. This example concerns hidden paths of length three and four. It does not imply that every distance is ambiguous.

## 2. A single added setting

Allow one new local term $+2X_1$ for the entire evolution, with the **same physical definition of site 1** in both models. This breaks the previous equivalence since $WX_1W^\dagger=X_1 X_3$. Prepare the positive $X$ writer and four positive $Z$ states as before. After $t=63/8$, measure $Z_4$.

| Specified model | Calculated probability of $+1$ |
|---|---|
| Four links | Between 0.9290013806 and 0.9290013807 |
| Three links | Between 0.1566363180 and 0.1566363181 |

The setting and duration were chosen by a numerical search on the two known Hamiltonians. They are design choices, with no claim of optimality or of measured evidence. The [integer calculation](decision.py) recomputes the probabilities independently. For $K=H_j+2X_1$ the operator norm is at most nine. Summing through degree 256 in the exponential with a common integer denominator gives the state up to norm error

$$
e\le (9\cdot 63/8)^{257}/257! < 10^{-30}.
$$

The integral Taylor remainder uses unitarity on the real axis. The projector probability error is at most $e(2+e)$. The code uses the unnormalized two-entry input and divides the squared amplitudes by two.

**A concrete comparison.** For these two candidates only, use 13 fresh trials. Select four links for seven or more plus results, three links otherwise. Grant an adverse absolute error of 0.05 on each conditional probability, including preparation, timing, dynamics, readout and memory effects combined. Under either candidate the conditional chance of a wrong vote is below 0.207. By coupling each vote to an independent uniform variable, the probability of a wrong majority is bounded by

$$
\sum_{j=7}^{13}\binom{13}j(0.207)^j(0.793)^{13-j}<0.0085294.
$$

Independence of the observed votes is unnecessary if the conditional ceiling holds for every history. It would require independent calibration in hardware. The rule forces a choice and cannot detect all third models. These are ideal predictions for a proposed model comparison. The test does not distinguish the Bounded Observer programme from quantum mechanics.

## 3. Recovery without pulses

Now suppose there are $N$ known qubits and a fixed unknown generator

```math
H=cI+\sum_u h_u\cdot\sigma_u + \sum_{u<v}\sigma_u^{T}J_{uv}\sigma_v,
```

where $\sigma=(X,Y,Z)$ and $J$ is real. Reverse the orientation of a bond by transposing its matrix. An edge means $J_{uv}\ne0$. All interactions are pairwise. In each trial prepare a product state, choose fields at selected intermediate sites and let the system evolve without further intervention. A selected site $j$ gets $\epsilon_j g f_j\cdot\sigma_j$, where $g>0$ is a fixed finite strength, $\epsilon_j=\pm1$ and $f_j$ is one of six unit vectors described below. Prepare that qubit along $+f_j$ regardless of sign.

The endpoints are a reader and a writer. Take the half-difference between reader Pauli expectations for opposite writer states, holding all other states fixed. For a marked set $S$ average this contrast against $\prod_{j\in S}\epsilon_j$ over all independent signs. Call the resulting real function $C_S(t)$. Other sites can start along positive $Z$. The average can also be estimated by randomizing the writer sign and fields and multiplying a single reader result by all the signs. The signs are used only in scoring.

**Theorem.** For $k=1,\ldots,N-1$ inspect sets of $k-1$ marked sites. The smallest $k$ for which some such contrast has a nonzero derivative of order $2k-1$ at zero equals the graph distance $d$. If all tests vanish the endpoints are disconnected. A finite choice of axes suffices. No pulse during evolution is used.

**Lower bound.** Every nested commutator contributing to a response must reach the writer from the reader, requiring at least $d$ bond insertions. A term surviving the signed average must contain every marked field an odd number of times. Thus at least $d+|S|$ insertions are required. In particular all proposed tests with $`k<d`$ vanish at their specified orders. Disconnected endpoints give zero for all times.

**Isolating a path.** Mark all internal vertices of one shortest path, enumerated from reader to writer. At order $2d-1$ there must be exactly $d$ bond insertions and one of every marked field. Every bond must extend support along a shortest path. Otherwise a path reaching the writer in the remaining steps is impossible. Every marked site must occur. The distance of each marked site from the reader fixes its position, so no other order or shortest path can contribute. Local drift terms have no slots left.

At any intermediate site a field inserted before arrival commutes. A field inserted after departure also contributes zero. It would be the last local commutator on that site, and the prepared state commutes with the field. Only one ordering remains, with each field between the arriving bond and departing bond. This is why the preparation is independent of the field sign.

Strip off the factors of two from Pauli commutators and $g$ from each field. If the incoming Pauli vector is $a$ and an outgoing bond uses $b$ at this site, the local contraction, up to an overall orientation sign, is

$$
f\cdot[b\times(f\times a)]=b^T(I-ff^T)a.
$$

Consequently the vector sent forward is $J^T(I-ff^T)a$. At the reader choose a Cartesian Pauli and a perpendicular Cartesian initial state to select any desired row of the first bond, up to sign. At the writer use opposite states on a Cartesian axis to extract a component of the final vector.

**Six choices suffice.** Put $\phi=(1+\sqrt5)/2$. Normalize the six directions $(0,1,\pm\phi),(1,\pm\phi,0),(\pm\phi,0,1)$. Averaging over these gives second moment $I/3$, fourth powers $1/5$, mixed squared coordinates $1/15$ and zero for fourth moments containing an odd power. These identities follow by summing the six vectors and using $\phi^2=\phi+1$. Hence

```math
\mathbb E_f\!\left[(b^T(I-ff^T)a)^2\right] =
\frac{\|a\|^2\|b\|^2+7(a\cdot b)^2}{15}.
```

Here the average is of the square. Taking $b$ as a left singular vector for the largest singular value of the next bond proves that some permitted direction sends a nonzero vector forward. Induction and the endpoint choices prove the theorem. These are axes of local qubit control. No Euclidean position for any site was used.

**Sharpness.** Maximizing over the permitted fixed settings, the earliest possible nonzero order of an ordinary contrast lies between $d$ and $2d-1$. A chain with bond $Z_j X_{j+1}$ oriented from reader to writer reaches order $d$ by anticommutation at every intermediate site. For a chain of pure $ZZ$ bonds without local drift, each interior site needs a transverse action to carry the influence. With no field on such a site its $Z$ is conserved and the two sides evolve conditionally without communication. Equivalently every contributing commutator word must use a field there. The bound $2d-1$ is attained. The marked derivative test identifies distance even when the raw time power is ambiguous.

In the five-qubit example use fields of strength one at sites 1 and 3 along $(X+Z)/\sqrt2$ and $Y$, respectively. Prepare those sites along their field axes, use the same writer, and read $X_4$ with sites 2 and 4 initially positive $Z$. The fifth derivative of the signed half-difference is zero in the four-link model and $-16$ in the three-link model. This illustrative setting uses an additional axis outside the six-direction menu.

## 4. A finite version and what it costs

Assume each nonzero bond has matrix operator norm at least $\gamma>0$ and every allowed total generator has operator norm at most $B>0$ after removing the scalar term. At the true distance $k$, the first bond has a row of length at least $\gamma/\sqrt3$. Each interior site retains at least $\gamma/\sqrt{15}$ times the incoming length by the mean square formula. A final Cartesian component has at least $1/\sqrt3$ of the vector length. Thus some signed contrast has absolute derivative at order $m=2k-1$ at least

```math
D_k=\frac{2^m g^{k-1}\gamma^k}{3\,15^{(k-1)/2}}.
```

Here the power of two counts commutators. The normalization of the writer half-difference cancels the factor of two from opposite states. At any real time the derivative of order $r$ is bounded by $(2B)^r$, by iterating the norm bound on a commutator and using real-time unitarity. Choose a positive time $t_k$ small enough that

$$
\frac{(2B t_k)^{m+1}}{(m+1)!}
\le \frac14 A_k,\qquad
A_k=D_k t_k^m/m!.
$$

This is always possible. For $d>k$ all tests at that stage have magnitude at most $A_k/4$. For $d=k$ some test has magnitude at least $3A_k/4$. Stop at the first stage where an estimated absolute contrast exceeds $A_k/2$. Estimating each mean within $A_k/8$ suffices.

For example, let $M=9\sum_{k=1}^{N-1}\binom{N-2}{k-1}6^{k-1}=9\cdot 7^{N-2}$, covering three choices of row and three writer axes. With independent ideal resets and uniform signs, each scored trial is in $`\{-1,+1\}`$. At each tested setting use at least

$$
128 A_k^{-2}\log(2M/\delta)
$$

trials. Indeed the centered log moment generating function has zero value and slope at zero, and its second derivative is a tilted variance at most one. The exponential tail bound for a sample mean then gives error at most $2\exp(-n A_k^2/128)$ per test. The union bound gives total failure probability at most $\delta$. This is a finite identification guarantee with potentially prohibitive cost. As a bond weakens to zero the bound deteriorates. No fixed finite precision can uniformly distinguish an arbitrarily weak new edge from its absence at bounded observation times.

## 5. Putting the setting inside the apparatus

Each site may hold a 13-state memory with one blank value and twelve signed directions. Replace externally set fields by the following fixed local term on the memory and its qubit, with the blank block zero.

```math
G_j=g\sum_{f,\epsilon}|f,\epsilon\rangle\langle f,\epsilon|_j
\otimes\epsilon f\cdot\sigma_j.
```

Every memory projector commutes with the generator $H+\sum_jG_j$. Thus the control during each wait is realized in an invariant sector of **one constant generator**, using local memory with $`\|G_j\|=g`$. Selection of the sector and product input still costs preparation. Repeated trials require initialization, scoring, a shared time specification and reliable readout. The construction does not derive the availability of those resources. A hidden transformation such as $W$ could also transform an uncalibrated knob. The physical identification of the intervention is indispensable.

The [R365 paper](../Draft-R365/Distance.pdf) allowed arbitrarily fast local pulses and many-body interactions. This result removes the pulses for pairwise interactions. Its remaining premise is that observers can identify, prepare and operate the component systems. That is a substantial part of what a physical theory of observers still needs to explain.

**Status.** Written arguments and synthetic calculations, pending independent review. No Lean formalization of the new operator claims, experimental confirmation or claim of priority. The next question is what a limited set of physically certified local operations can identify when the remaining components are hidden.
