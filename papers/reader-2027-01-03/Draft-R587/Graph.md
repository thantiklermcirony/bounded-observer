# What two observers can measure in common

**Bounded Observer R587 · Written theorem in finite quantum mechanics**  
[Scale and sharpness](Four.md) · [Finite precision](Precision.md) · [Circuit experiment](Experiment.md) · [Matrix checks](records.py) · [Transcript](records.txt)

[The previous result](../Draft-R586/Distance.md) counts interaction steps between controllable sites. Which steps survive when two observers share the readable bits and have different ways to rotate them? There is a measurable graph. It controls how local a compatible description can be.

## 1. The contract

Both observers use a closed finite quantum system, fixed Hermitian generator $H$ with $\hbar=1$, and $n$ commuting sharp signs $Z_i$ with one joint eigenline for **every** bit string $s$. Assume ideal instantaneous Lüders readings, reproducible fully mixed preparation and timed positive waits. One can also sample all starting strings equally by conditioning on complete readings with full coverage. Rank one is a real dimension assumption. An invisible tensor factor with its own dynamics gives the same records.

Write $s^i$ for toggling bit $i$. Assume

$$
 H=V+\sum_i F_i,\quad V|s\rangle=V(s)|s\rangle,\quad
 F_i|s\rangle=a_i(s)|s^i\rangle,\quad
 a_i(s^i)=\overline{a_i(s)},\quad a_i(s)\ne0 .
$$

Only one bit changes per off-diagonal matrix element. All individual flips are possible. The functions can involve arbitrarily many variables. Within the dimension and instrument model, test this by the second coefficient of each transition probability from $s$ to $r\ne s$, which equals $|H_{rs}|^2$. The bit labels, joint completeness and clock are supplied. No positions, metric, spatial dimension or transverse control axes are supplied.

Join $i,j$ in $G$ exactly when either of the following is nonzero as an operator or function.

$$
 C=[F_j,F_i],\qquad
 B(s)=V(s^i)+V(s^j)-V(s)-V(s^{ij}) .
$$

The first compares flipping the pair in opposite orders. The second asks if the diagonal cost of changing one depends on the other. Changing the phase of each eigenline conjugates the first test and leaves the second unchanged.

## 2. A return experiment with four settings

Measure $Z_i$, wait $t$, read some bits and forget the results, wait $t$ again, then read $Z_i$. Average the product of the outer signs. Always read all spectators $`k\notin\{i,j\}`$ at the midpoint. Combine those means as

```math
 E_{ij}=M_{\varnothing}-M_{\{i\}}-M_{\{j\}}+M_{\{i,j\}},
```

where the subscript lists **additional** midpoint readings. A device automatically resolving all bits even when asked to resolve one cannot implement this test.

**Theorem.** An edge is present exactly when the fourth or sixth coefficient of $E_{ij}$ is nonzero. If $C\ne0$ the first term is $`+\|C\|_2^2 t^4`$. If $C=0$ the sixth coefficient is

```math
 -\frac{1}{9\,2^n}\sum_s |a_i(s)a_j(s^i)|^2 B(s)^2 .
```

Here $`\|Q\|_2^2=2^{-n}\mathrm{Tr}(Q^\dagger Q)`$. With neither signal the return difference is $O(t^8)$. Indirect routes can still be active.

### Proof

The unread measurement is $M_k(Q)=(Q+Z_k QZ_k)/2$. The four settings implement, by subtraction on the recorded data, the orthogonal projection

$$
 P=(I-M_i)(I-M_j)\prod_{k\ne i,j}M_k
$$

on matrices connecting exactly the string pairs $s,s^{ij}$. For $LQ=-i[H,Q]$ put $X(t)=P e^{tL}Z_i$. The signed initial density is $Z_i/2^n$. Moving the last wait onto the final sign and using $P^2=P=P^\dagger$ gives

$$
 E_{ij}(t)=\langle X(-t), X(t)\rangle .
$$

The inner product uses normalized trace. This real function is even. Negative time enters only in the calculation.

The first commutator is $[H,Z_i]=2F_iZ_i$. The projection kills orders zero and one. To finish with exactly two flipped bits after two commutators the second change must be $j$. At order three exactly one step must be diagonal, in position two or three. Therefore

$$
 P L^2 Z_i=-2 C Z_i,\qquad
 P L^3 Z_i=2i\big([F_j,[V,F_i]]+[V,C]\big)Z_i .
$$

If $C=0$, the two routes have the same amplitude $A(s)=a_i(s)a_j(s^i)=a_j(s)a_i(s^j)$. Applying the nested commutator to $|s\rangle$ gives $A(s)B(s)|s^{ij}\rangle$. The leading term of the return is a signed square, giving both coefficients. If all flips vanish every diagonal interaction is invisible to these readings.

## 3. What the graph forces

A compatible labelled qubit structure realizes each $Z_i$ on its own qubit. Once a product basis has been chosen, another is obtained by choosing a phase $g(s)$ on each eigenline. Conversely every such choice defines a compatible product structure by transporting the conventional factors. The eigenspaces are one-dimensional, so this exhausts the freedom up to conventions for bit names.

For each choice let $K_g$ join two bits if some nonzero Pauli word of $H$ in those factors contains both. Every $K_g$ contains $G$. If the edge $ij$ is absent, no diagonal term contains both and no term flipping $i$ can depend on $j$, or conversely. Thus $B=0$ and the two flips commute. The converse need not hold. [The four-step theorem](Four.md) gives a simultaneous bound and proves its optimal constant.

A record-only observer cannot identify which of the allowed rotations are built into a particular laboratory. A phase convention reducing the interaction range may require more information to implement than the graph measurements supply.

## 4. Context

[Zanardi, Lidar and Lloyd](https://arxiv.org/abs/quant-ph/0308043) study how accessible observables determine subsystems. [Cotler, Penington and Ranard](https://arxiv.org/abs/1702.06142) investigate locality from spectra. Vertex phases and loop information occur in [quantum walks](https://arxiv.org/abs/1208.4049). The programme's [R399](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-30/Draft-R399/Cube.md) examines a more specialised binary configuration space. Here the input is a complete set of binary records. We ask for the sharp relation between interrupted returns and Pauli supports of compatible descriptions. No literature priority or physical universality is claimed.
