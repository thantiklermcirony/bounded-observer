# What a reversible walk says about its own ruler

**R574 · Exact inverse under a geometric hypothesis**  
[Calculation with rational arithmetic](shape.py) · [Recorded output](shape.txt)

In two rooms sharing one port, recording only **where** a walker jumps can predict how much **time** it should spend in each room. The prediction needs a common geometric law for both rooms. Restoring the waiting records then tests that law. A three-dimensional example below reproduces the proposed four-dimensional odds exactly and fails this extra test.

The input here is the full table of transition probabilities with translated steps distinguished. A few return bits alone do not supply this table. The statements concern exact population data. All examples are synthetic.

## 1. The single-room test

Take a finite periodic graph with marked steps $e=(i,j,h_e)$, from site $i$ in copy zero to site $j$ in copy $h_e\in\mathbb Z^d$. The reverse step is $\bar e=(j,i,-h_e)$. Require a connected lift, finitely many edge orbits, and all site types visible. Assume $d\ge2$. Keep **both** directions of every translated loop. Only $(i,i,0)$ is a true hold. A finite cover suffices if the allowed directed labels give distinct lifted neighbors there.

Let $P_e>0$ be the transition probability in one common tick, with the remaining probability at each site assigned to holding. Alternatively take the $P_e$ to be continuous-time jump rates in a common time unit, omitting the hold constraint. Check detailed balance on **each marked pair**,

$$
 c_e=\pi_i P_e=\pi_j P_{\bar e},\qquad \sum_i\pi_i=1.
$$

The positive law $\pi$ is unique by connectivity. The proposed model is a flat Euclidean periodic point set with strict Delaunay triangulation, Voronoi cell volumes $V_i$, facet areas $F_e$ in dimension $d-1$, edge lengths $\ell_e$ and one gain $\kappa>0$,

$$
 w_e=F_e/\ell_e,\qquad P_e=\kappa w_e/V_i.
$$

This law specifies the measurement clock as well as the destinations. The harmonic construction follows the approach of [Kotani and Sunada](https://doi.org/10.1090/S0002-9947-00-02632-5). The facet conductances and their martingale property occur in [Bou-Rabee and Gwynne, §1 and Lemma 2.2](https://arxiv.org/pdf/2405.11673). We give the finite inverse explicitly to fix the normalization relative to R573, *Metric*.

**Algorithm.** Choose one orientation per edge orbit. Write $D$ for the incidence matrix with head minus tail rows, $h$ for the shift rows and $C=\mathrm{diag}(c_e)$. Pin the first fractional site row at zero and solve

```math
 U=DY+h,\qquad D^\top C U=0,\qquad H=U^\top C U,\qquad G_*=H^{-1}.
```

The pinned Laplacian is positive definite by connectivity. Translated loops have zero incidence and retain their entire shift. If $Ut=0$, summing over cycles shows that $t$ annihilates every winding. The connected lift gives all period windings, so $H$ is positive definite. Put $U_{\bar e}=-U_e$ and compute

```math
 \boxed{\displaystyle
 \mu_i=\frac1{2d}\sum_{e\ {\rm out\ of}\ i}c_e\,U_eG_*U_e^\top .}
```

This sum uses **all outgoing directions**. Its total is $`\mathrm{tr}(HG_*)/d=1`$ for every such network.

**Theorem.** The data admit the proposed model exactly when both checks pass.

1. **Clock.** Every $\pi_i=\mu_i$.
2. **Geometry.** Factor $`G_*=M_*^\top M_*`$. The sites $`M_*(Y_i^\top+z)`$ for integer $z$ are distinct modulo periods for distinct $i$. Their Delaunay triangulation is strict, its complete directed edge support matches the labels, and the recomputed $`F_e^*/\ell_e^*`$ are proportional to $c_e$ with one positive factor.

The placement is unique up to Euclidean motion and dilation, with changes of integer basis and site representatives accompanied by the corresponding label changes. A known gain gives the physical Gram matrix $`G=\kappa G_*`$. Replacing all lengths by $s$ times themselves and the gain by $s^2\kappa$ preserves the data.

**Proof.** Use a period matrix $M$ with columns, $G=M^\top M$ and $V=|\det M|=\sum_iV_i$. In a realization, detailed balance forces $\pi_i=V_i/V$ and $c_e=\kappa w_e/V$. Write $p_e=M U_e^\top$ for a physical step, initially using the true placement. Integrating the outward unit normal $n$ around a Voronoi cell gives $\sum_{\rm out}w_ep_e=0$, since the facet normal is $p_e/\ell_e$. Hence the unique pinned solve recovers the true fractional placement.

Integrate $(x-x_i)n^\top$ on each cell boundary. The divergence theorem gives $V_i I$. Pair the two sides of each shared facet in a common lift and sum over one period. Counting each facet once yields

$$
 \sum_e w_ep_ep_e^\top=V I,\qquad
 M H M^\top=\kappa I,\qquad G=\kappa H^{-1}.
$$

Each cell is the union of pyramids from its site to the facets, with heights $\ell_e/2$. Thus $V_i=\sum_{\rm out}w_e\ell_e^2/(2d)$, giving $\mu_i=V_i/V$. Necessity follows.

Conversely put $`V_*=|\det M_*|`$. If the geometric weights equal $a c_e$, the paired identity gives $`aM_* H M_*^\top=V_* I`$, hence $`a=V_*`$. The pyramid formula now gives $`V_i^*/V_*=\mu_i`$. The clock test implies $`w_e^*/V_i^*=c_e/\pi_i=P_e`$. The discrete holds are determined by the remaining row probabilities. This realizes the model at unit gain. Uniqueness follows from the two matrix solves. The geometry test is finite. The images of a site under the positive and negative period generators already bound its candidate cell. If that cell lies within radius $r$, images at distances exceeding $2r$ cannot cut or touch it. Check the remaining images including ties.

## 2. What the clock test measures

Let $X$ record the lifted position in the candidate ruler $`M_*`$. Each step $`a_e=M_* U_e^\top`$ has conditional mean zero after averaging over its row, by harmonicity. Define the conditional second moment per tick or unit time

$$
 Q_i=\sum_{\rm out} P_e a_ea_e^\top .
$$

For **every** reversible network of §1 in its reconstructed ruler,

```math
 \sum_i\pi_i Q_i=2I,\qquad
 \mathrm{tr}\,Q_i=2d\,\frac{\mu_i}{\pi_i}.
```

These follow by pairing the two orientations in the first sum and taking squared lengths in the second. Average isotropy is automatic. The clock test asks whether the trace of the predictable quadratic variation grows at the same rate at **every site**. This forces rate $2d$ and selects a unique normalized speed measure for a fixed flow whenever that measure permits the required rates. In discrete time it must leave nonnegative holds. The tensors $Q_i$ can still be anisotropic.

When the clock passes, $`\|X_t-X_0\|^2-2dt`$ is a martingale. In discrete time this follows by expanding one step. In continuous time apply the jump generator to squared distance, with bounded rates and step lengths on the finite quotient. For the first exit $\tau$ from the open ball about $X_0$ of radius $R>0$, let $L$ be the largest step length in this ruler. Then

$$
 \frac{R^2}{2d}\le \mathbb E\tau\le\frac{(R+L)^2}{2d}.
$$

Indeed stopping at $\tau\wedge n$ bounds the stopped squared distance by $(R+L)^2$, giving finite mean exit time by monotone convergence. Bounded convergence for the stopped distance then gives the lower bound too. These are predictions for a Markov walk on the lift. Reversible one-step frequencies of an instrument with hidden memory alone do not justify them.

**Which masses are observable?** With arbitrary speed masses $m_i>0$ in $P_e=\kappa w_e/m_i$, a common-clock kernel gives $m_j/m_i=P_e/P_{\bar e}=\pi_j/\pi_i$. These are speed masses. Equating them to inertial masses or quantum sector sizes needs a separate law. The geometry check still applies because $c_e$ is proportional to $w_e$. The clock check then tests whether the speed masses are proportional to cell volumes.

Suppress genuine waits and record only jump destinations. Writing $r_i=\sum_{\rm out}P_e$ and $\bar r=\sum_i\pi_i r_i$ gives

$$
 J_e=P_e/r_i,\qquad \pi_i^J=\pi_i r_i/\bar r,\qquad c_e^J=c_e/\bar r .
$$

The rescaling leaves $Y$, $\mu$ and the ruler's shape unchanged. All positive speed masses lead to the same destinations for fixed $w$, allowing a small enough common gain for a discrete clock. Thus the jump chain alone loses the original speed mass ratios. The volume hypothesis predicts relative mean waiting times $\mu_i/\pi_i^J$ up to a common factor. This can be tested with independent waiting data.

## 3. Two rooms and a common gain

Take two marked rooms $b=x,y$ of the same dimension. Identify only their port sites $o$. Preserve each room's edge labels, including the branch of a translated port loop. This is an experiment on two glued networks. Each room has its own periodic Euclidean realization. No smooth Euclidean embedding of the identified port is assumed. At every exclusive site use its own volume as speed mass. At the port use the **sum** of the two port volumes. Use one common gain $\kappa$ in both rooms.

Compute the global stationary flow $c$ and restrict it to each room **without normalizing each room separately**. Apply the harmonic solve separately to obtain $`H_b,G_{*b},\mu_{bi}`$. Each $\mu_b$ sums to one. Write $V_\Sigma=V_x+V_y$ and $\lambda_b=V_b/V_\Sigma$.

**Joint inverse.** In addition to passing both geometry checks, there must be positive shares $\lambda_x+\lambda_y=1$ satisfying

```math
 \pi_i=\lambda_b\mu_{bi}\quad(i\ne o\text{ in }b),\qquad
 \pi_o=\sum_b\lambda_b\mu_{bo},\qquad
 \boxed{\displaystyle\frac{\det H_b}{\lambda_b^{\,d-2}}
       \text{ is the same in both rooms}.}
```

These conditions suffice. In particular for $d>2$ the common-gain hypothesis predicts the share ratio **using only the jump chain**,

$$
 \frac{\lambda_y}{\lambda_x}
 =\left(\frac{\det H_y}{\det H_x}\right)^{1/(d-2)}.
$$

The normalization lost by erasing waits multiplies both $H_b$ by the same scalar. For $d=2$ the determinant test instead requires equality and leaves the shares free. The exclusive site masses determine the shares when present.

**Proof.** Global detailed balance gives $c_{be}=\kappa w_{be}/V_\Sigma$. The paired identity in room $b$ gives

$$
 H_b=\kappa\lambda_b G_b^{-1},\qquad
 \det H_b=\frac{\kappa^d\lambda_b^{d-2}}{V_\Sigma^2}.
$$

The cell fractions are still $\mu_{bi}$, proving necessity. Conversely choose $`G_b=\kappa\lambda_b G_{*b}`$ with any common $\kappa>0$. The determinant check makes $\sqrt{\det G_b}/\lambda_b$ the same in both rooms. It therefore equals the sum $V_\Sigma$ of the constructed volumes. Similarity preserves the facet proportionality in each room. The paired identity fixes its coefficient to $w_{be}=V_\Sigma c_{be}/\kappa$. The mass checks give the required denominators including the additive port. This reconstructs every rate and proves sufficiency.

With different gains $\kappa_b$, the determinant equation measures the discrepancy,

$$
 \left(\frac{\kappa_y}{\kappa_x}\right)^d
 =\frac{\det H_y}{\det H_x}
  \left(\frac{\lambda_x}{\lambda_y}\right)^{d-2}.
$$

This reading assumes the volume denominators, including the port convention. Without them disagreement can also indicate other failures.

**Port odds.** Let $p$ be the stationary probability of side $y$ conditional on being away from the port. The predicted odds are

$$
 \frac p{1-p}=\frac{\lambda_y(1-\mu_{yo})}{\lambda_x(1-\mu_{xo})}.
$$

Let $q$ be the probability that the target on $y$ is hit first conditional on hitting either target before the next port return, starting at the port. Use the finite quotient, so a port hold or translated port loop is a failed excursion. In homothetic copies with corresponding reachable targets, length ratio $s$ and gain ratio $g=\kappa_y/\kappa_x$, the interior jump chains agree. Therefore the conditional success probabilities following corresponding launches agree. Their launch rates have ratio $g s^{d-2}$ by facet scaling. Hence

$$
 \frac p{1-p}=s^d,\qquad \frac q{1-q}=g s^{d-2}.
$$

For $g=1$ and $s\ne1$, the squared-odds identity $p/(1-p)=(q/(1-q))^2$ selects $d=4$ **within these assumptions**. At $s=1$ all dimensions give the same equal odds for equal gain.

## 4. Exact attempts to fool the tests

Run **python shape.py** with the Python standard library and assertions enabled. The code uses rational arithmetic throughout. The [transcript](shape.txt) includes the following cases.

* **Second moments can miss wrong facets.** In a one-site body-centred cubic lattice take period Gram $I-\mathbf1\mathbf1^\top/4$. The steps are the seven nonzero binary triples and their negatives. Per directed step of Hamming weight one, two or three in absolute coordinates, the valid probabilities are $(6,2,6)/64$ with hold $4/64$. Change them to $(7,1,7)/64$ with hold $2/64$. The alternating sum of $tt^\top$ over binary triples $t$ vanishes since every entry omits at least one coordinate. Thus the two tables have identical $H$, identical full second moments and the same constant clock. The facet ratio changes from $3$ to $7$, which the recovered geometry rejects. The fourth moment of the sum of the fractional step coordinates changes by $9/8$.
* **Correct facets can miss a wrong clock.** Use a $2\times2\times1$ period of that lattice. In fractional coordinates move the site $(1/2,1/2,0)$ to $(2/3,1/2,0)$. With gain $1/16$ the volume law gives masses $(1793,1661,1793,1665)/6912$. The trace is six at all four sites and the second moment tensor is anisotropic at all four. Replacing the stationary masses by $1/4$ while preserving each $c_e$ leaves the jump chain and geometry unchanged. The trace now ranges from $1661/288$ to $1793/288$.
* **Three dimensions can imitate four.** Glue two copies of the shifted example at site zero. At $s=2,g=1$ the mass odds are eight, the target odds two and the common-gain determinant prediction eight. At $s=4,g=2$ the mass odds are $64$ and target odds $8$. The squared-odds test passes exactly. In dimension three the common-gain determinant prediction from jumps is $512$, incompatible with the recorded mass odds $64$. Detecting the mismatch uses **both** the jump prediction and a mass observation.

**How the geometry is checked.** For these fixtures the proposed neighbor half-spaces bound a cell, since in coordinates $Gz$ they bound the components successively in both directions. The program intersects every triple of bisectors, retains feasible vertices and requires exactly three active planes there. For the largest squared corner radius $r^2$ it enumerates all potentially omitted steps $u$ using $`u_j^2\le4r^2(G^{-1})_{jj}`$ for any step within $2r$. Every other relevant bisector is tested for strict slack. In cyclic order around a facet with fractional corners $z_k$ measured from the site, its conductance divided by period volume is

```math
 \frac{F}{\ell V}=
 \frac{\left|\sum_k\det(u,z_k,z_{k+1})\right|}{2\,u^\top G u}.
```

This follows by dotting the polygon area vector with the physical step. A separate tetrahedron sum gives each cell's fraction. The inverse receives the transition table and step labels. Withheld source coordinates and cell volumes are compared afterwards.

## 5. Which dimension was supplied?

A faithful full-rank marking supplies the number of independent periods. With labels erased, under the full simplicial torus promise of R573, *Topology*, fill every triangle of the visible simple graph. Its first homology rank is $d$ minus the rank of the subgroup generated by windings of closed walks of at most three edges. Indeed filling the true triangular faces first gives the torus group. Killing the remaining short walks removes translated loops, identifies parallel edges and fills every remaining graph triangle. This gives the stated quotient of the abelian period group. If no three or fewer steps can wind, the rank gives $d$. Setting tree shifts to zero and taking the chord cycle classes in an integral basis of this quotient restores the labels. With $d$ independently supplied, equality of the rank to $d$ certifies the absence of short winding under the promise.

Without a size or visibility guarantee, even a two-state common-clock table can agree across dimensions. Take the lattice with Gram $I-\mathbf1\mathbf1^\top/(d+1)$ in either $d=3$ or $4$. Its unit cubes split into strict Delaunay simplices along each ordering of coordinate steps. To see strictness, append $x_{d+1}=0$ and write the squared norm as $`\sum_{i<j}(x_i-x_j)^2/(d+1)`$ in the chosen order. Replacing each square by its argument gives an affine lower support on integers since $n(n-1)\ge0$. Equality holds precisely along the ordered simplex chain. Quotient by the index-two sublattice with first coordinate even. Translation exchanges the two states. The total rate across states is positive and equal in both directions. In each dimension choose the gain for the same sufficiently small crossing probability, putting the remaining probability into the observed diagonal, including invisible translated loops. The unmarked tables agree. The extra room and clock tests above rely on resolving precisely this kind of ambiguity.
