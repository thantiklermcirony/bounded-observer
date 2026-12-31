# Finite interpolation on the original components

**R468 · [Threshold](Main.md) · [Numerical construction](jets.py) · [Related results](Context.md)**

Take $n\ge2$ states, $d$ angle controls, $m\ge1$ distinct torus points and maximal prescribed total derivative order $q\ge0$. Allow arbitrary fixed unitary gates and diagonal operations with entries $e^{i w\cdot k}$, $w\in\mathbb Z^d$, including their inverses. A word is a finite product of those operations. The shift cost in coordinate $j$ is the sum over diagonal layers of the largest absolute $j$-th shift there, as in [R467](../Draft-R467/First.md).

**Claim.** Every locally admissible list of $SU(n)$ jets is realized exactly by a word with determinant one everywhere. If the desired list comes from a smooth $SU(n)$ map deformable to identity, a word can in addition approximate the whole map in $C^s$ to arbitrary accuracy, for any fixed finite $s$. Correcting sufficiently small jet errors costs at most
$$
 2DH\ \text{per coordinate},\qquad
 D=(n^2-1)m\binom{q+d}{d},\quad H=q+(m-1)\lceil(q+1)/2\rceil .
$$
This is an upper bound for the local correction. It is not a bound on the cost of the whole approximation or a conditioning guarantee on its parameters.

### 1. Tangent directions

Write $X=E_{ab}-E_{ba}$ and $Y=i(E_{ab}+E_{ba})$ on any two coordinates $`a<b`$. Conjugating $X$ by a shift acting only on $a$ gives
$$
 \cos(w\cdot k)X+\sin(w\cdot k)Y.
$$
Use $w,-w$ and interchange $X,Y$ to span the separate sine and cosine modes in both directions. Constant unitary conjugations rotate these directions into the traceless diagonal directions $i(E_{aa}-E_{bb})$. Thus the real linear span contains all $\mathfrak{su}(n)$ trigonometric polynomials. Each individual conjugated direction $A(k)$ exponentiates exactly to an allowed word for every real parameter, by conjugating a constant gate.

### 2. Interpolate tangent data

For the node $p_i$ use
$$
 L_i(k)=\prod_{l\ne i}
 \left(\sum_{j=1}^d(1-\cos(k_j-p_{lj}))\right)^{\lceil(q+1)/2\rceil}.
$$
It is nonzero at $p_i$ and vanishes through order $q$ at all other nodes. The quantities $\sin(k_j-p_{ij})$ are smooth local coordinates at $p_i$. In those coordinates expand the desired tangent jet divided by $L_i$ through order $q$. Multiply the polynomial by $L_i$ and sum over nodes. The interpolant has coordinate frequencies at most $H$.

### 3. Integrate the tangent basis exactly

The space of joint jets forms a finite-dimensional Lie group under multiplication truncated through order $q$ separately at each node. It is connected. Each local jet factors as its $SU(n)$ value times the exponential of a unique zero-constant Lie-algebra jet obtained by local logarithm. Conversely any such data define a local smooth map. This identifies the space as a manifold with a product of $SU(n)$ factors and real coefficient spaces of the indicated total dimension $D$.

Extract $D$ individual directions $A_l$ whose joint jets form a tangent basis, using the spanning construction above. The map from $D$ real parameters to the jets of
$$
 \prod_{l=1}^{D}\exp(t_l A_l(k))
$$
has invertible derivative at zero. The inverse function theorem gives a smooth section on a neighborhood of the identity, with zero parameters there at identity. Each factor uses at most two shifts of magnitude $H$ per coordinate. The attainable subgroup contains an open identity neighborhood, so all its cosets are open. Connectedness gives the entire group. This proves exact finite interpolation with no auxiliary state.

### 4. Add control away from the nodes

A smooth deformation to identity can be divided into finitely many increments close enough to identity uniformly to admit smooth traceless skew-Hermitian logarithms. For a continuous homotopy between smooth endpoints one can instead approximate the intermediate slices by smooth maps into $SU(n)$ before taking these small increments. Convolve their entries with a smooth approximate identity and project nearby matrices to the group by polar decomposition followed by the determinant root near one. Keep the endpoints fixed.

Approximate each logarithm in $C^r$, $r=\max(s,q)$, by truncating its Fourier series. Smoothness gives convergence by repeated integration by parts. Symmetric truncation respects the Lie algebra. Write the polynomial as a finite sum of the individual tangent directions with real coefficients. Its exponential is approximated in $C^r$ by repeated products of the individual exponentials. For clarity, the sum of the supremum norms of derivatives up to $r$, weighted by inverse multi-index factorials, is submultiplicative by Leibniz's rule. In this norm the exponential series converges absolutely. With substep $1/M$, the product agrees through first order, with error $O(M^{-2})$. Over $M$ repetitions the telescoping error is $O(M^{-1})$ because the partial product norms stay bounded by the exponential of the summed norms. A symmetric half sequence followed by its reverse agrees through second order, giving total error $O(M^{-2})$ for a fixed polynomial.

Let $V$ denote such an approximation to $U$. The joint jet of $UV^{-1}$ tends to identity. Apply the local section and multiply its correcting word on the left of $V$. Its parameters tend to zero, so the correction tends to identity in $C^s$ and the final jets are exact. For a fixed traceless trigonometric polynomial generator such as $-i$ times the incidence generator, symmetric splitting and smoothness of the section give shift cost $O(\epsilon^{-1/2})$ for $C^s$ error $\epsilon$ at fixed jet data. This estimate excludes precision and the work of finding parameters.

### 5. Limits and a replay

The determinant of any word is a constant phase times an integer character. Unconstrained $U(n)$ jets do not satisfy that restriction in general. Nor does the local section imply global approximation of a map with nonzero degree. For two states [the obstruction](Pair.md) holds even for more general finite Fourier columns.

[The numerical example](jets.txt) selects 24 independent directions for two nodes and their three first derivatives on two states. It solves near identity using the fifth repeated square root of the target, then squares five times. The reported residual is a floating-point check. The exact statement follows from the local section argument.
