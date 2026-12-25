[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R137/Directions/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# What forces different directions to agree?

**Daniel John Murray · Bounded Observer R137 · Local mechanics of one stable body**

[Offline check](../../../../papers/signal-2026-12-25/Inside-R137/Directions/check.py) · [Exact results](../../../../papers/signal-2026-12-25/Inside-R137/Directions/check.txt)

A hypothetical machine changes a body's motion in three directions. Each direction separately has the usual relativistic energy law. Every pair fits that law together. Every sequence of the six available moves, of **any length**, keeps the energy above rest. Can the machine still fail to have one positive spatial geometry?

**Yes.** In the example below, adding a quarter-sized step in the natural boost parameter exposes the failure in three moves. There is also a converse. Given the specified response to motion off the launch axis and sufficiently fine control, the minimum at rest forces a common quadratic law. Each comparison needs at most four moves or the number of independent directions, whichever is larger.

The examples are exact calculations on proposed instruments. No human or physical apparatus was tested.

## 1. The input that joins the directions

Use one energy $E$ above rest and independent signed transfer coordinates $q_1,\ldots,q_d$. There is no angle or length assigned to this coordinate list. A launch along axis $i$ changes only $q_i$ and $E$. Its momentum reading on a general input is $p_i=H_i q$, where $H_i$ is a row of initially unrestricted coefficients with $H_{ii}=m_i>0$. Separate calibrations fix the units of each coordinate. In particular along axis $i$ alone, $p_i=m_i q_i$.

Take the single-direction conic from R136, $p_i^2=2m_i E+\kappa_i E^2$ on that axis. Write $\alpha_i=\kappa_i/m_i$. Allow the signs and magnitudes of these coefficients to differ. Let $K_i>0$ be the energy of launching from rest and $x_i$ the signed momentum gain in the energy row. Put

$$
c_i=1+\alpha_i K_i>0,\qquad m_i x_i^2=2K_i+\alpha_i K_i^2.
$$

The new physical assumption is that the **same** launch on a moving input obeys

```math
\begin{aligned}
E'&=E+K_i(1+\alpha_i E)+x_i p_i,\\
q_i'&=q_i+x_i(1+\alpha_i E)+\alpha_i K_i p_i/m_i,\qquad
q_j'=q_j\quad(j\ne i).
\end{aligned}
```

This is the R136 two-charge response in $(E,p_i)$ extended by leaving the other transfers unchanged. Changing the sign of $x_i$ gives the inverse by substitution. Check the off-axis response on independent inputs, including supports and recoil. A device with transverse impulses, internal changes, or unmeasured history may fail this assumption. Mere agreement along every single axis gives no license to impose it.

## 2. A finite test using only the final energies

Write $A$ for launch $i$, $B_\sigma$ for launch $j$ with gain $\sigma x_j$, where $\sigma=\pm1$. Products act right to left. Subtract the costs of the two orders from rest.

$$
D_\sigma=E(A B_\sigma 0)-E(B_\sigma A0)
=(\alpha_i-\alpha_j)K_i K_j+\sigma x_i x_j(H_{ij}-H_{ji}).
$$

Indeed, after $B_\sigma$ the only nonzero transfer is $q_j=\sigma x_j$. Substituting this and then exchanging the order gives the formula.

**Both order differences vanish exactly when the two scales agree and the two cross responses are symmetric.** One sign alone allows cancellation. Independently bounded differences $|D_\pm|\le e_\pm$ imply bounds $(e_++e_-)/(2K_i K_j)$ on the scale mismatch and $(e_++e_-)/(2|x_i x_j|)$ on the asymmetry, for exact gain settings. Exchange agreement concerns only this final energy. The final momenta may differ.

The four costs also give the individual cross responses. For instance, subtract the two $A B_\sigma$ readings and divide by $2x_i x_j$ to obtain $H_{ij}$. Thus the whole candidate matrix can be tested directly for positive semidefiniteness. If the two orders agree, a positive factor exists exactly when all eigenvalues of the symmetric matrix are nonnegative. Its rank is the number of spatial coordinates visible in the quadratic law. A null direction would require further investigation.

This check uses active sequential operations. The earlier R135 ledger instead used pair costs for a body viewed from different frames. The two experiments can disagree if a moving observer's readout is not realized by the inverse operation.

## 3. Can a lower bound alone force the order test?

**Theorem.** Suppose both signs of sufficiently small launches are available with those same coefficients. Assume the model on each tested sequence. Nonnegative final energy from rest on all sequences of length at most $\max(4,d)$ at those settings is equivalent to

$$
\boxed{\alpha_i=\alpha\ \text{for all }i,\qquad H=H^\top,\qquad H\succeq0.}
$$

These conditions suffice for nonnegative energy on every finite sequence of admissible settings. The small-setting premise is substantive. It suffices to have common settings tending to zero for the pair tests and simultaneous small multiples in rational proportions for the final test. A fixed finite menu need not suffice.

### Four moves separate two possible failures

Parameterize a small signed launch by $t$. This is a convenient calibration coordinate, with no clock assumption.

$$
b_i(t)=1-\alpha_i m_i t^2/4,\qquad
x_i=t/b_i(t),\quad K_i=m_i t^2/(2b_i(t)).
$$

Use $A=A_i(t)$, $B=B_j(\sigma t)$. Start at rest and run $C=ABA^{-1}B^{-1}$ and separately $C^{-1}$. The endpoint energy is even in $t$ by simultaneous reversal of all transfers. At second order

$$
E(C0)=\sigma(H_{ij}-H_{ji})t^2+O(t^4).
$$

The inverse has the opposite coefficient. Both energies must be nonnegative arbitrarily close to zero, so $H_{ij}=H_{ji}=h$. At fourth order the two signs together give

$$
E(C0)=\frac{\alpha_j-\alpha_i}{4}
\big[m_i m_j+2h^2+2\sigma h(m_i+m_j)\big]t^4+O(t^6).
$$

For clarity, the expansion can be obtained without a group composition assumption. Write $z=A^{-1}B^{-1}0$, so $BAz=0$ and the desired energy is $E(ABz)-E(BAz)$. The latter difference on an arbitrary input $(E,q)$ is

```math
\begin{aligned}
D_\sigma
&+\sigma x_i x_j(\alpha_j H_{ij}-\alpha_i H_{ji})E\\
&-\big[(c_j-1)x_i+\sigma x_j(c_i-1)H_{ji}/m_i\big]p_i\\
&+\big[(c_i-1)\sigma x_j+x_i(c_j-1)H_{ij}/m_j\big]p_j .
\end{aligned}
```

Use $q_z=-t(e_i+\sigma e_j)+O(t^3)$ for the coordinate basis $e_i$ and $E_z=[(m_i+m_j)/2+\sigma H_{ij}]t^2+O(t^4)$. The displayed coefficients follow. Exchanging $A,B$ gives the inverse and negates the leading fourth-order term. The bracket averaged over $\sigma$ is $m_i m_j+2h^2>0$. Thus even two directions with zero overlap must share $\alpha$.

For an exact finite check of the expansion, $b_i(t)^2 b_j(t)^2 E(C0)/t^2$ is a polynomial of degree at most three in $t^2$. Each of the four affine factors has numerator degree at most two and one denominator $b$. The energy is even and vanishes at zero. Four distinct positive settings therefore determine all coefficients. The [script](../../../../papers/signal-2026-12-25/Inside-R137/Directions/check.py) uses an independent fifth setting for 1,296 cases. Interpolation in a calibrated model and access to arbitrarily small steps are separate assumptions. Measurement error can swamp a fourth-order effect.

### A test that requires all directions

Apply axis $i$ once at parameter $t r_i$ for each $i$, in any fixed order. With symmetry established the output energy is

$$
E_{\rm out}=\tfrac12 t^2 r^\top H r+O(t^4).
$$

The diagonal terms come from $K_i$ and each earlier $q_j=t r_j+O(t^3)$ contributes $t^2 r_i H_{ij}r_j$ once. If $H$ has a negative direction, a nearby rational vector also gives a strictly negative value. The corresponding short sequence violates the lower bound for small enough $t$. One may select the vector *after* estimating the matrix and then test it on fresh preparations.

### Why the conditions suffice

For common $\alpha$ and symmetric $H$ every launch preserves

$$
2E+\alpha E^2-q^\top Hq.
$$

Indeed, for $Z=1+\alpha E$, energy increment $f$ and transfer increment $g$ the update gives $2Zf+\alpha f^2=2p_i g+m_i g^2$. At rest the invariant is zero. For $\alpha\le0$ and $H\succeq0$, a negative $E$ is then impossible. For $\alpha>0$, $Z^2=1+\alpha q^\top Hq$, $p_i^2\le m_i q^\top Hq$, and $c_i^2-\alpha m_i x_i^2=1$. Consequently $Z'=c_i Z+\alpha x_i p_i$ stays positive from $Z=1$. Hence $E\ge0$ on the connected choice of energy sign.

A single independently established positive $\alpha$ now propagates to all axes. The common energy scale is $M=1/\alpha$ and the shell reads $(M+E)^2=M^2+M q^\top Hq$. The lower bound by itself still permits the Galilean and elliptic branches. No number of time or space dimensions has been postulated for an ambient universe.

### The length bound is sharp for every $d\ge2$

Here only nonnegativity of endpoint energies is available. The two-order equality test in Section 2 uses more information.

* **Four moves can be necessary even with arbitrarily fine control.** Set $H=I$ and take nonnegative but unequal $\alpha_i$. Every word of length at most three passes. Consecutive operations on a single axis preserve its own shell from rest. A fresh axis leaves all previous transfer coordinates unchanged and sends $E$ to $c_j E+K_j\ge E$. For a fresh axis used twice, the final energy equals its two-step cost from rest plus $(c_i'c_i+\alpha_i x_i'x_i)E$. This coefficient is positive since $c_i^2=1+\alpha_i x_i^2$. The only remaining pattern is $i,j,i$. Inserting the middle move into two launches on $i$ raises the final cost by $c_i'[(c_j-1)K_i+K_j]\ge0$, where $c_i'$ belongs to the last move. A mixed loop of length four fails for small enough steps. With $\alpha_1=0,\alpha_2=1,t=1/2$ the two orientations give exactly $1/60$ and $-1/60$.
* **Every direction may be needed.** For any $d\ge3$ use common $\alpha=1$, unit diagonal and off-diagonal entries $-\rho$ with $\rho=2/(2d-3)$. A principal block of size $k$ has eigenvalues $1+\rho$ on the zero-sum vectors and $1-(k-1)\rho$ on the all-ones vector. Every proper block is positive definite, so every word omitting any direction passes at every allowed setting. The full block is negative along the all-ones vector. A word using each axis once with the same sufficiently small positive setting fails.

## 4. Why long sequences cannot replace small steps

Take three axes and

```math
H=\begin{pmatrix}
1&-3/5&-3/5\\
-3/5&1&-3/5\\
-3/5&-3/5&1
\end{pmatrix},\qquad \alpha_i=1.
```

Every pair has positive determinant $16/25$ and every order comparison above passes. But the vector $(1,1,1)$ gives $-3/5$. In any single direction use gain $a>1$, $c=(a+a^{-1})/2$, $s=(a-a^{-1})/2$, $K=c-1$, $x=\pm s$. Three launches, one positive step per axis, cost exactly

$$
E_{123}=K(4K^2-12K-15)/25 .
$$

| Available gain | Final energy above rest |
| ---: | ---: |
| 256 | $10735339270185/33554432$ |
| 16 | $226665/8192$ |
| 4 | $-135/128$ |
| 2 | $-71/400$ |

Four co-directed steps at gain 4 equal one at gain 256 since same-axis gains multiply. The negative entry is a contradiction between the proposed extension and the minimum at rest. No negative kinetic energy was observed.

### Proof for every word at gain 256

A somewhat stronger construction also covers unequal scales and asymmetric responses. Choose $1\le m_i\le2$, $\alpha_i=1/m_i$, $H_{ij}=G_{ij}m_j$ with $G_{ii}=1$ and $|G_{ij}|\le3/5$ off the diagonal. Write $w_i=m_i q_i$. For a signed move $\sigma$ along $i$, let $r=\sigma\sum_j G_{ij}w_j$. The update becomes

$$
E'=c(E+m_i)+s r-m_i,\qquad
\sigma w_i'-E'=m_i-\sigma\sum_{j\ne i}G_{ij}w_j-(E+m_i-r)/256.
$$

Cancel adjacent inverses. After every nonempty reduced sequence ending in signed move $(i,\sigma)$ the following inequalities hold.

$$
E\ge127,\qquad |\sigma w_i-E|\le E/20,\qquad |w_j|\le E/20\quad(j\ne i).
$$

For the first move $E=(c-1)m_i$ and $\sigma w_i/E=257/255$. Suppose the claim holds before a new move. A repeated axis must use the same sign. A different axis has $r\ge-[1/20+(3/5)(22/20)]E$. In both cases $r\ge-3E/4$, $|r|\le2E$, and the off-axis sum has magnitude at most $33E/50$. Thus $E'\ge32E$. In the second update the absolute error is bounded by $`2+33E/50+(3E+2)/256<E'/20`$. The unchanged coordinates are at most $`21E/20<E'/20`$. This proves the induction. A sequence that reduces to the empty word has zero cost.

The first example therefore survives **all** lengths at gain 256. So does $m=(1,2,1)$ with $G_{12}=1/2$, $G_{21}=-1/2$ and other off-diagonal entries zero, even though it fails both scale and symmetry tests. The check enumerates 4,686 reduced words per example through length five. The proof above covers the remaining lengths.

## 5. What this would take in the laboratory

Calibrate independent transfers, verify the effect of each move on off-axis inputs, and measure the two orders with both signs. Test the least positive or most negative fitted direction on held-out runs. Decreasing the step size is informative only while uncertainties shrink fast enough to resolve the claimed term. If an apparatus cannot implement the same signed operation on a moving input, these conclusions do not follow for that apparatus.

Related work includes [Childs and Wiebe on commutator product formulas](https://arxiv.org/abs/1211.4945) and [Wigner rotations in products of noncollinear boosts](https://arxiv.org/abs/quant-ph/0408181). The algebra here tests when different affine responses share a quadratic law. Priority and experimental feasibility remain open.

Run **python check.py** using Python 3. The examples use exact fractions. The proof of the general statements is on this page.
