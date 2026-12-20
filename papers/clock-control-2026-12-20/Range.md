# How deep must a local encoding reach?

[Quiet detectors](Quiet.md) · [Local operators](LocalTensor.md) · [Equilibrium](Passive.md) · [Checks](Range.py) · [Output](Range.txt)

Suppose only certain states of a device are physically allowed. A control can be invisible on those states and active elsewhere. Is that enough to reconcile the proposed first pulse with a perfectly quiet trace?

**[P] A size bound at the first tick.** Consider a periodic cube of side $L>4$ in the cell conventions of [LocalTensor](LocalTensor.md). Give each cell a finite quantum system. Let the physical probes have cell radius $r$ and let one Heisenberg tick enlarge support by at most $\ell$ cells in each direction. The state is stationary. Assume all of the following.

* Every compact gradient control has zero connected variance. It suffices to test a vector component at one cell, separately at all cells.
* The sum of the three diagonal probes at each cell has zero connected variance.
* The first-tick responses agree with the calibrated unshifted model. In fact only the spatially averaged 11-to-11 kernel along axis 2 is needed. Its Fourier value is $(2-2\cos\kappa)^2/8$.

In **either** of the two cases below, the circuit radius $h$ must satisfy

$$
 L\le 4r+4h+2\ell+2 .
$$

1. **Encoding.** The physical state is supported on the image of an isometry $W$ from a full product of logical cell spaces. Compression $X\mapsto W^\dagger XW$ increases radii by at most $h$. The tick and probes preserve the image. Every elementary gradient is scalar **on the image**. The logical state may already have correlations across the entire box.
2. **Preparation.** The physical state has a purification obtained by a circuit of radius $h$ on a product over cells, with local auxiliary systems allowed. Only the stated zero variances are needed. No operator identity on an entire sector is required.

A circuit with $d$ layers of gates of cell diameter at most $b$ has radius at most $bd$. This applies to an encoding circuit with fresh local auxiliary systems as well. Neither circuit needs to repeat its gates from cell to cell. The tick need not act on the auxiliary systems used for purification.

For $L=128$, $r=2$, $\ell=1$, each applicable radius must be at least **29**. At one cell per layer this requires at least 29 layers. This is a necessary condition. No construction at that depth follows. Large pre-existing correlations can evade the preparation bound while still facing the separate encoding bound.

## 1. Two compact profiles

Put $u=r+h$, $v=u+\ell$, $R=u+v$. Suppose for a contradiction that $L>2(R+1)$. Use $x$ for the input centre and $y$ for the output centre. We express the first-tick commutator response as a finite sum of products

$$
 \chi_{ji}(y,x)=\sum_\alpha g_{\alpha,j}(y) f_{\alpha,i}(x)
$$

where $i,j$ label the six ports. For each term both profiles annihilate gradient controls and the **output** profile has zero diagonal sum at each cell. The two arguments producing this representation are different.

**Encoding.** Compress the input and the evolved output separately to operators $X_i(x),Y_j(y)$ of radii $u,v$. Invariance of the image under the unitary tick and Hermitian probes makes the compressed commutator exact. Subtract the normalized matrix trace from each input and expand it in products $P_\alpha$ of Hermitian single-cell basis matrices containing the identity and traceless elements. Discard the identity string. The real coefficients are $f_{\alpha,i}(x)$. Put $g_{\alpha,j}(y)=i\langle[Y_j(y),P_\alpha]\rangle$ in the logical state.

Scalar gradient operators give zero coefficients on every nonempty input string. For the output, zero variance of a gradient or trace is preserved by stationarity. A Hermitian observable of zero variance has zero expected commutator with every logical operator, by Cauchy–Schwarz. This gives the two required output identities.

**Preparation.** Pull the input and evolved output back through the purification circuit, tensoring physical operators with the auxiliary identity first. Centre and apply them to the initial product vector. Use the product basis beginning at that vector to expand the resulting vectors, with coefficients $a_{\alpha,i}(x)$ and $b_{\alpha,j}(y)$ on nonempty excitation strings. The response is

```math
 -2\,\mathrm{Im}\sum_\alpha \overline{b_{\alpha,j}(y)}\,a_{\alpha,i}(x).
```

Use real and imaginary parts separately to obtain the stated real products. A centred observable with zero variance creates the zero vector. This applies to the required controls at time zero and, by stationarity, at the first tick. The identities therefore hold coefficient by coefficient.

**Local coordinates.** For either construction the nonempty support $S$ of a string with nonzero input coefficient lies in the radius $u$ cube about $x$. Nonzero output requires the radius $v$ cube about $y$ to meet $S$. In the encoding case this follows from commutation on disjoint supports. In the preparation case the output cube must even contain $S$.

Choose any input centre $x_0$ using that string and unwrap about it. All input centres are within $2u\le R$ of $x_0$, and output centres are within $R$. The gradient identities hold for the lifted finite profiles on the infinite grid because they use at most one further cell and $L>2(R+1)$. Further, every contributing displacement $y-x$ lies within $R$ in these same coordinates. Indeed choose a site $z$ of $S$ in the output cube. Its lift is within $u$ of $x_0$. The lifts within $u$ and $v$ of $z$ for $x$ and $y$ are within $R$ of $x_0$, hence unique. Their difference has radius at most $u+v$.

## 2. Why one more power of frequency matters

For any such finite profile let $F_i(k)$ denote the Fourier coefficient of its diagonal slot $ii$. Use the actual staggered positions for the mixed slots. Write $p_i=2\sin(k_i/2)$ and $m(t)=2-2\cos t$. Annihilation of gradients on a coordinate plane $k=t e_i+s e_j$ gives

$$
 m(t) F_i(k)=m(s) F_j(k),\qquad i\ne j .
$$

Indeed the two gradient equations are $2p_i F_i+p_j F_{ij}=0$ and $2p_j F_j+p_i F_{ij}=0$, with $F_{ij}$ counting one mixed port. Eliminate that port.

For fixed small $t\ne0$, $F_i$ and its first derivative in $s$ vanish at $s=0$. By continuity they also vanish there at $t=0$. Hence $F_i(s e_j)=c_{ij}s^2+O(s^3)$. Comparing the $t^2 s^2$ coefficient of the identity gives $c_{ij}=c_{ji}$. Also $F_j(s e_j)=0$ by the longitudinal gradient equation.

When the diagonal sum vanishes, the three axial restrictions now require

$$
 c_{12}+c_{13}=c_{12}+c_{23}=c_{13}+c_{23}=0 .
$$

Thus every $c_{ij}$ is zero. Along axis 2 the input 11 profile is at least second order and the output 11 profile at least third order. Their product is at least fifth order.

Average the response over input centres at fixed separation and transform in that separation. The result on axis 2 is a sum of these products, with opposite Fourier signs and divisor $L^3$. By the displacement bound it is a Laurent polynomial of radius at most $R$. Its values at the $L$ sampled frequencies agree with $m(\kappa)^2/8$, of radius two. Since $L>2\max(R,2)$ the polynomials are identical. Multiplication by a power of the Fourier variable reduces this to the root count for ordinary polynomials. The target has fourth-order coefficient $1/8$, contradicting the fifth-order zero. This proves the bound.

## 3. What remains possible

The argument does not require passive energy populations or a second tick. It uses the quiet trace in addition to the gradient tests. The six-qubit example of [LocalTensor](LocalTensor.md) pays for its first-tick match with trace variance seven. The product walk of [Quiet](Quiet.md) pays with visible gradients. A constrained theory retaining all three measurements must escape both bounded-radius descriptions as the boxes grow, or change one of the locality or measurement hypotheses. The bound alone cannot select a physical theory.

[Range.py](Range.py) checks the axial coefficients, the three trace equations, the size threshold, an interpolation failure at an undersized period and the unwrapping argument on finite intervals. The circuit implications and the general proof are written arguments.

**More general constraints.** [QuietSpace](QuietSpace.md) treats commuting and interfering tests for the quiet controls. [Tolerance](Tolerance.md) allows uncertainty for bounded preparations. [Curl](Curl.md) distinguishes copying an effective observable from applying the same time weights to a local raw sensor. [Tides](Tides.md) gives the tidal interpretation.
