# Three local echoes distinguish 49 from 50

**R349 · Conditional theorem for one finite wave model**  
[Study guide](README.md) · [R348 returns](../Inside-R348/Returns.md) · [Calculation](web.py) · [Results](web.txt)

Imagine three switches on wires inside a sealed apparatus. You can flip signs, wait and compare equal-duration histories. Every experiment using any two switches agrees between two possible wirings, however long you wait. Three switches in sequence separate them. The difference predicts how the entire spectrum responds to changing all three wires, before any wire is changed.

This is a predictive question short of reconstructing a whole device. What can an observer infer about a proposed change using only local contacts with the unchanged device?

## 1. The web and the quantity to predict

Take a connected undirected graph with $n\ge2$ sites, positive site rates $a_i$ and positive bond weights $w_e$. The matrix $B$ has one row per bond with entries $+1,-1$ at its ends in an arbitrary orientation. For one scalar wave species set

```math
Q=\mathrm{diag}(\sqrt w)B\mathrm{diag}(\sqrt a),
\qquad
H=\begin{pmatrix}0&Q^\top\\Q&0\end{pmatrix},
\qquad U=e^{i\phi}e^{-ihH}.
```

The first block is the sites, the second the bonds. This restricts the incidence construction of R331 to one scalar field. A face field coupled to the same bonds can alter the kernel used below. No embedding, distance or direction in an ambient space is needed. The graph form, rates, linear dynamics and ability to act on individual labels are assumptions.

Let $D$ be the product of positive eigenvalues of $Q^\top Q$, the product of squared nonzero frequencies with each positive frequency counted once per mode. Multiply the rates on sites $A$ by $x_i>0$ and the weights on bonds $S$ by $y_e>0$. Call the new product $D'$. All other parameters stay fixed. Assume a known band bound $`0<h\lVert H\rVert<\pi/2`$ on the original device. The phase $\phi$ may be unknown.

**Claim.** Exact equal-duration returns with an idle option and a sign flip on each changed label suffice to predict $D'/D$. We need to know which labels are sites and which are bonds and which edits to make. The observer need never identify the rest of the graph. If several incident bonds change with a clock, their labels and that rule must be supplied.

## 2. Two parts of a single zero-frequency projector

Let $Z$ project onto $\ker H$. Write $r_i=Z_{ii}$ on sites and $\Pi=I-Z_{\rm bonds}$ on bonds. The site kernel is spanned by $`(1/\sqrt{a_i})_i`$, and $\Pi$ projects onto the column space of $\mathrm{diag}(\sqrt w)B$. Thus

$$
r_i=\frac{1/a_i}{\sum_j1/a_j},\qquad a_i/a_j=r_j/r_i.
$$

With $\tau(w)$ the sum over spanning trees of the product of their weights,

$$
D=\left(\prod_i a_i\right)\left(\sum_i 1/a_i\right)\tau(w).
$$

Indeed $Q^\top Q$ has rank $n-1$ and the sum of its principal minors of size $n-1$ equals $D$ by the characteristic polynomial. Deleting site $j$ pulls out $\prod_{i\ne j}a_i$. Cauchy–Binet on the remaining incidence columns gives $\tau(w)$ since a tree minor has determinant $\pm1$ by deleting leaves and every disconnected selection is singular.

Delete any one column from $\mathrm{diag}(\sqrt w)B$ to obtain $M$. The columns span the same space because they originally summed to zero. Then $\tau=\det(M^\top M)$ and $\Pi=M(M^\top M)^{-1}M^\top$. Changing the selected weights adds $M_S^\top\mathrm{diag}(y_e-1)M_S$ to the Gram matrix, where $M_S$ selects rows. The determinant lemma now gives

$$
\frac{D'}D=
\left(\prod_{i\in A}x_i\right)
\left[1+\sum_{i\in A}r_i(x_i^{-1}-1)\right]
\det\left[I+\mathrm{diag}(y_e-1)\Pi_{SS}\right].
$$

The determinant is exactly $\tau'/\tau$. For a pinned Gaussian integral over scalar site values with stiffness $B^\top\mathrm{diag}(w)B$ at fixed size, the volume ratio is its inverse square root. A prescription using the full $D^{-1/2}$ also counts kinetic changes. That choice has physical content.

The tree and transfer-current identities are established mathematics. See [Burton and Pemantle](https://arxiv.org/abs/math/0404048) and [Kassel and Wu](https://arxiv.org/abs/1312.2946). The question here is how to obtain the required combinations from the specified observations.

## 3. Reading the projector without an outside clock phase

Use the unnormalized overlap $\mathrm{Tr}(W^\dagger V)$ of two equal-length histories, each with slots $U R$ where $R$ is idle or a local sign flip $R_i=I-2P_i$ with $P_i=|i\rangle\langle i|$. Normalized traces require the dimension as calibration. By linear expansion in each history, a slot with $P_i=(I-R_i)/2$ can be evaluated from physical sign flips and idle histories. This does not require a physical projector gate.

Write $C(t)=e^{-ithH}$. Entries within either block are real, symmetric and even in $t$ since only even powers contribute. The band bound gives $c_i=C_{ii}(1)>0$, recovered as the positive square root of the self-overlap of the two-slot projected history $U P_i U P_i$.

Choose labels $i_0=i,i_1,\ldots,i_k=i$ in one block, with positive integer lags $t_j$ and sum $T$. Compare two histories of $T+1$ slots. One projects on $i$ at every slot. The other projects along the chosen sequence at times $0,t_1,t_1+t_2,\ldots,T$ and idles otherwise. Their overlap is

$$
c_i^T\prod_{j=1}^k C_{i_j,i_{j-1}}(t_j).
$$

Multiplying out the rank-one projectors leaves the same outer factor $U P_i$ in each history and one scalar per lag. The phase $e^{iT\phi}$ is common and cancels. A single lag gives $C_{ii}(t)$ for any positive integer $t$.

To extract exactly the zero mode, form the Gram matrix $`[C_{ii}(v-u)]_{u,v=0}^r`$ of $C(1)^v|i\rangle$ until its first singularity. The first dependence gives a monic polynomial $p_i$ annihilating this orbit. Its roots are exactly the distinct eigenvalues of $C(1)$ with support at $i$. Projection of the dependence onto each eigenspace forces those roots, and their product of linear factors already suffices. If $p_i(1)\ne0$ put $f_i=0$. Otherwise divide $p_i(z)$ by $z-1$ and normalize the quotient to equal one at $1$. Only frequency zero has phase one in the assumed band, so

$$
f_i(C(1))|i\rangle=Z|i\rangle.
$$

Diagonal entries follow directly. For a cycle of distinct bonds, expand each factor $Z_{i_j,i_{j-1}}$ using the polynomial of its departure label. A zero lag between distinct labels contributes zero. Every remaining term is a product of the measured kind above after dividing out $c_i^T$. Complementing the projector negates off-diagonal factors and replaces each diagonal by one minus itself. The permutation expansion of the determinant requires exactly such cycle products. This proves the claim.

This is a finite exact construction. Resolving nearly coincident phases, dividing by small $c_i^T$ and expanding many histories can be expensive or unstable. The band assumption matters. On two sites joined by one bond with $w=\pi^2$ and $h=1$, both rate lists $(1,3)$ and $(2,2)$ give nonzero frequencies $\pm2\pi$. Their ticks agree up to the common phase, although their site zero modes differ.

## 4. Two-contact ambiguity at every depth

Take the complete four-site graph with unit weights and rates and $h=\pi/6$. Only three bond labels $e,f,g$ are available. They mark either a star $(01,02,03)$ or a triangle $(01,02,12)$. Any chosen pair consists of two incident bonds in both cases. A vertex permutation maps the ordered pair to the other, with bond orientation signs absorbed by conjugation. All histories restricted to that pair therefore agree at every depth. Even with all labels, histories of depth at most two agree. Cancelling the last tick and cycling the trace combines the two controls at each equal time into one diagonal operator, a linear combination of idle and individual projectors. Each term then uses at most two labels.

Here $\Pi=BB^\top/4$, with diagonal $1/2$ and off-diagonal magnitude $1/4$ for incident pairs. The sign invariant $b=\Pi_{ef}\Pi_{fg}\Pi_{ge}$ is $+1/64$ for the star and $-1/64$ for the triangle. The bond block of $C(t)$ is $I+(\cos(2ht)-1)\Pi$. Compare an idle history against the three consecutive flips. Expanding gives

$$
\mathrm{Tr}[(U^3)^\dagger(U R_g)(U R_f)(U R_e)]
=10-6+4[2(1/8)^2+(3/8)^2]+3b.
$$

The triple term is $-8(-1/2)^2(-3/2)b$. Doubling the marked weights gives $\det(I+\Pi_{SS})=(3/2)^3-3(3/2)/16+2b$.

| Wiring | Three-slot trace | Predicted $D'/D$ | Weighted tree sum from 16 |
|---|---:|---:|---:|
| Star | 303/64 | 25/8 | 50 |
| Triangle | 297/64 | 49/16 | 49 |

Divide the traces by ten for normalized readings. These are two layouts of the marked contacts on the same web. The third comparison supplies a sign that every pair misses. Direct tree enumeration checks the prediction independently of the spectral calculation.

## 5. Can an altered clock imitate distance?

Two laws for an intervention give different answers even on a unit octahedral graph. Doubling one site rate alone gives $D'/D=11/6$. If each incident bond also takes the arithmetic mean of its endpoint rate multipliers, four weights become $3/2$. The restricted bond projector has eigenvalues $1,1/4,1/4,1/6$ by direct substitution into the formula for $M$. Its additional factor is $1053/512$, giving $3861/1024$ overall. A before-and-after spectral measurement could distinguish those two rules. The original tick cannot choose the intervention law.

For a unit cycle of $n\ge4$ sites, orient bonds consistently. Then $\Pi=I-\boldsymbol1\boldsymbol1^\top/n$. Multiply two nonadjacent rates by $q>0$, again averaging endpoint multipliers on bonds. Set $b=(1+q)/2$, $x=(1/q-1)/n$ and $y=2(1/b-1)/n$. One edit gives $D_1/D_0=q(1+x)b^2(1+y)$ by the rank-one determinant formula. Two edits affect four distinct bonds and give $D_{12}/D_0=q^2(1+2x)b^4(1+2y)$. Thus

$$
\frac{D_{12}D_0}{D_1D_2}
=\frac{1+2x}{(1+x)^2}\frac{1+2y}{(1+y)^2}.
$$

For $q\ne1$ the ratio is strictly between zero and one, **independent of separation** among nonadjacent sites. On eight sites doubling gives $1792/1815$ at all three separations. The logarithmic response detects a joint effect but carries no information about range here. A derivation of a distance-dependent force would need additional structure.

## Reproduce

Run **python -B web.py** with Python 3.11 and NumPy. The calculation compares raw sign-flip tables, reconstructs the predicted response using projected overlaps, checks weighted trees by enumeration and compares against direct spectra on additional finite webs. The ring sweep fixes one site by symmetry and tests 459 placements and changes. Fractions and tree counts use exact arithmetic. The spectral and trace checks are numerical. These are synthetic tests and a paper proof. No physical data or Lean verification of this web theorem are claimed.
