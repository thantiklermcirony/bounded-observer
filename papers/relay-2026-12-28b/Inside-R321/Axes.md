# How many channels can hide a mistake in three directions?

**Daniel John Murray · The Bounded Observer · R321 · Mathematical argument for review**

[Guide](README.md) · [Response test](Rays.md) · [Calculation](axes.py) · [Results](axes.txt)

One fixed detector can suppress the weak-source discrepancy to order $2m$ along all three axes using **exactly $m$ channels**. If the sampling law has cubic symmetry and the detector is invariant, the exact count is $m+2\lfloor m/2\rfloor$. A full tensor cube of $m^3$ independent fields is unnecessary.

An oblique pattern asks a different question. For transverse flux defined by the continuum wave vector, a fourth-order error survives even if the sampling is much more accurate. For the direction $(1,2,0)$ and a suitable transverse probe its fourth-order coefficient is exactly $1/10000$ when the sampling loss is of sixth order or higher. The distinction lies in which spatial derivative defines a transverse flux.

## 1. Assumptions and the meaning of the order

Take the free Maxwell lattice of R319 with $d$ identical real field channels, canonical momenta on links, magnetic fields given by face curls, and separate positive quadratic forms for the six orientations. A scalar vertex lapse $N$ gives the local matrix at cell center $z$ of type $c$,

$$
 A_c(z)=\sum_x Q_{c,x}N_{z+x},\qquad Q_{c,x}\succeq0,\qquad\sum_x Q_{c,x}=I .
$$

The real symmetric effects have finite support fixed as the wavelength grows. For $E_i$ the offsets $x$ are half-integral along $i$ and integral on the other axes. For $B_i$ the parities are reversed. Require common first moments $D_j=\sum_x x_j Q_{c,x}$ for each $j$ independent of $c$, as in the axial vacuum test. These three symmetric matrices need not commute.

Use the same real unit vector $u$ in channel space in every experiment. Let $q=t n$ with $|n|=1$. For lapse $1+P\sqrt2\cos(q\cdot z)$ evaluated at vertices, take the coefficient of $P^2$ at zero on a periodic sample. Use nonzero modes distinct from their negatives. Limits use allowed directions and wavelengths, so the box can be as large as required. Write

```math
 G_c(q)=\sum_x e^{iq\cdot x}Q_{c,x},\qquad
 S_c=G_c(q)u,\qquad e_c(q)=1-\|S_c\|^2.
```

For a probe along axis $j$, only types $E_i,B_i$ with $i\ne j$ require the tangential loss $e_c(t e_j)$ to be $O(t^{2m})$. This is the **axial test**. The **all-direction sampling test** requires this order for all six $e_c(t n)$ and all $n$. Section 4 derives their relationship to flux. The integer $m\ge1$ specifies the order achieved, with no condition on the first nonzero higher coefficient.

Stack $Q_{c,x}^{1/2}$ as an isometry $U_c$, write $\Pi_c=U_c U_c^\top$, and let $T_j$ multiply by the $`j`$th offset on that stack. Then

```math
 e_c(q)=\|(I-\Pi_c)\exp(i q\cdot T)U_c u\|^2.
```

For the axial test the Taylor coefficients through degree $m-1$ of the vector inside the norm must vanish. Thus $T_j^r U_cu=U_cD_j^r u$ for $`0\le r<m`$ when $c$ is tangential to that test. Along each axis these $m$ vectors are independent. If there were a first dependence, the preceding Krylov span would be invariant under $D_j$, and multiplication by $T_j$ on every relevant stack would reproduce its action. A common eigenvector would then give the same eigenvalue on integer and half-integer supports. This is impossible.

The scalar measures $u^\top Q_{c,x}u$ projected onto that axis have identical moments through $2m-1$ across its tangential types. Split a power between two factors of degree below $m$, leaving at most one multiplication in the middle. The resulting moment is $u^\top D_j^r u$ at degree $r$. Two opposite grids must therefore use at least $2m+1$ distinct nodes altogether, since otherwise interpolation of point indicators would make these disjoint probability measures equal. With the radius measured by $\max_{c,x,j}|x_j|$ this implies $R\ge m/2$.

## 2. Exact channel count for three axial tests

The lower bound $d\ge m$ follows already. For cubic symmetry suppose coordinate permutations and independent sign reversals act orthogonally on channel space, fix $u$, and carry the effects to those of the transformed cell and offset. The vectors $D_j^r u$ of even degree are fixed under every reflection. For odd $r$ they change sign precisely under the reflection of axis $j$. Distinct sign characters are orthogonal. Counting the even powers of one axis and odd powers of each axis proves

$$
 d\ge \lceil m/2\rceil+3\lfloor m/2\rfloor .
$$

### A common construction principle

For every cell choose a positive finite probability law of hidden rows, an offset $x$ per row and a list of $d$ real features including the constant. If the feature Gram matrix is positive definite and the same for every cell, orthonormalize in a common frame with the constant first. Call the resulting column of features $\phi$. Define

```math
 Q_{c,x}=\mathbb E_c[{\bf1}_{\{\text{offset}=x\}}\phi\phi^\top].
```

They sum to identity. Equal matrices $\mathbb E_c[x_j\phi\phi^\top]$ give common $D_j$. The isometry may now evaluate a feature combination in the weighted row space. Multiplication by an offset acts on row values. For $u$ the constant feature, retaining the powers of any tested coordinate through degree $m-1$ in the feature span suffices for the desired order.

### Use one scalar draw for both tangential coordinates

Take $a=(l-m)/2$ for $0\le l\le2m$, with binomial weights $\binom{2m}l/4^m$ conditioned on the parity making $a$ integral for an electric cell or half-integral for a magnetic cell. Both conditional laws have identical moments through $2m-1$ by the order of the zero of $(1-z)^{2m}$ at one. Draw an independent fair sign $\xi$. For orientation $i$ put

$$
 x_j=s_j a\quad(j\ne i),\qquad x_i=s_i(a+\xi/2).
$$

This gives legal offsets and $R\le(m+1)/2$. Without symmetry set $s=(1,1,1)$ and use $1,a,\ldots,a^{m-1}$. For cubic symmetry use three independent fair signs $s_j$. For even $`r<m`$ keep $a^r$, and for odd $`r<m`$ keep all three $s_j a^r$.

Each conditional scalar law has at least $m$ distinct values. The feature Gram is positive definite by polynomial interpolation and sign orthogonality. Its entries use powers through $2m-2$. The first-moment matrices use at most $2m-1$ since the independent $\xi$ averages to zero. All required moments are therefore common, including those of the normal coordinate. The features transform by sign changes and permutations preserving the Gram, and the constant stays fixed. Both exact dimension lower bounds are attained.

This economy exploits the untested normal coordinate at each cell. Its independent rounding would be visible to oblique probes.

## 3. How much do all directions cost?

For the all-direction sampling test, expand $(n\cdot T)^r$ for $`r<m`$. The vector of omitted terms is a homogeneous polynomial in $n$ that vanishes on all directions, so each mixed monomial is retained. Allowed rational directions are already dense. Recursion shows that $T^\alpha U_cu$ for $`|\alpha|<m`$ equals $U_c$ applied to a common vector, obtained by an ordered product of the $D_j$ on $u$. Multiplication commutes on the stack. This argument only identifies the different products on the indicated vectors. It does not imply global commutation.

In particular the scalar laws agree on all moments of total degree through $2m-1$, by splitting the factors as in §1. The space of polynomials of degree below $m$ on their pooled support has dimension at most $d$. A relation on one support holds on all since its squared norm is common.

### Small radius

Draw the three coordinates independently from the appropriate parity laws of §2. Use all monomials of **total** degree below $m$. This needs

$$
 d=\binom{m+2}{3},\qquad R=m/2.
$$

The product laws agree on the required moments. Each one contains at least $m$ values per coordinate, so interpolation along each coordinate proves positivity of the common Gram. This construction has cubic symmetry.

For $m=2$ the count four is optimal even without symmetry. The six parity vectors of $2x$ span the full affine space modulo two. For example the three single ones and the vector $(1,1,0)$ are affinely independent there. Choosing actual points in these classes gives a determinant odd after doubling the coordinates. Thus no affine relation holds over the reals.

With cubic symmetry and $m\ge2$ a further lower bound is $4m-4$. For each subset $S$ of axes, consider monomials

```math
 \left(\prod_{i\in S}x_i\right)x_j^{2l},\qquad |S|+2l<m .
```

Different subsets give orthogonal sign characters. For $|S|\le2$ take a cell with all axes in $S$ half-integral, so the prefactor never vanishes. Each coordinate has at least $m$ distinct values by the independence argument applied now to every cell. The squares supply at least $\lceil m/2\rceil$ distinct values. For all three axes in $S$, choose a magnetic cell with normal $j$. The other two coordinates never vanish and $x_j$ has at least $\lfloor m/2\rfloor$ distinct nonzero squares. Thus each indicated list is independent. Summing the list sizes gives the bound.

At $m=3$ the sharp cubic count is ten. In addition to three linear and three mixed quadratic monomials with distinct sign characters, the constant and the three coordinate squares are independent. A relation with unequal square coefficients would by permutation force two squares equal everywhere, impossible by parity. A constant sum of squares would make $\sum_j(2x_j)^2$ constant, whereas the electric and magnetic grids give residues 1 and 2 modulo four.

### Linear dimension if radius is allowed to grow

A different construction uses just $4m-3$ channels. The price is a much larger radius. Set $K=8m-3$ and draw $l$ from the coefficients of $(1+z+\cdots+z^7)^K$, normalized and conditioned on one residue modulo eight. Use

$$
 2x=\left(l,\binom l2,\binom l4\right).
$$

The three parities are the three low binary digits of $l$. Indeed over the two-element field $(1+z)^{2^r}=1+z^{2^r}$, so the indicated coefficients of $(1+z)^l$ read those digits. Choose the residue for the target cell.

Every nontrivial eighth root of unity is a zero of order $K$ of the generating polynomial. Applying $`(z\,d/dz)^j`$ for $`j<K`$ and taking the discrete Fourier transform shows that each residue class has equal mass and identical moments through degree $8m-4$. Use features $1,l,\dots,l^{4m-4}$. Each class contains at least $4m-3$ nodes. Products of features times a coordinate have degree at most $8m-4$, and every required mixed monomial is retained. The radius is $O(m^4)$ for this particular placement. The [integer calculation](axes.txt) shows the cost even for small $m$.

Cubic symmetry can be restored by taking a direct sum over the 48 signed permutations of the entire law, transforming the cell labels and offsets in each copy. The detector is an equally weighted unit superposition of the 48 copies of the constant feature. Its loss is the average of their losses. Thus with unrestricted finite radius, the necessary dimension grows **linearly** in $m$ with or without cubic symmetry. The optimal constants for general mixed tests and the optimal joint radius and dimension tradeoff are open here.

## 4. The derivative in the actual flux experiment

Use either electric displacement or magnetic induction at imposed real mean $b_i u$, $b\in\mathbb R^3$. This is an affine classical flux test outside the zero-mean oscillator sector. At nonzero $q$ both divergence-free subspaces, in the physical center phases, have normal

$$
 p_i=2\sin(q_i/2),\qquad \widehat p=p/|p| .
$$

This follows from the forward difference phases on the staggered grid. Normalize the real Fourier source to mean square one. Measure the $P^2$ coefficient of twice the minimum energy per vertex. At first order the minimizing fluctuation cancels the transverse projection of the driving vector with components $b_i S_i$, writing $S_i=G_{c_i}(q)u$. Indeed the quadratic optimization is a squared norm of the fluctuation plus twice its inner product with that vector, with the opposite Fourier mode giving the conjugate expression. Thus the coefficient is minus the squared norm of the transverse projection. Its excess over the ideal scalar answer $-|b|^2+(b\cdot h)^2$ for a specified unit normal $h$ equals

```math
 \mathcal E_h(b,q)=
 \sum_i b_i^2 e_{c_i}(q)
 +\left\|\sum_i\widehat p_i b_i S_i\right\|^2-(b\cdot h)^2 .
```

Along a coordinate axis the two normals $h=n$ and $h=\widehat p$ coincide. The longitudinal term cancels its own loss, giving exactly the axial test.

**Discrete reference.** Under the all-direction sampling test, $S_i$ agree through degree $m$ in $q$. For the last degree place the last multiplication between $U_c^\top$ and $U_c$ after the first $m-1$ factors have been retained. Hence $`\|S_i-S_j\|=O(t^{m+1})`$. The identity

```math
 1-\mathrm{Re}\,\langle S_i,S_j\rangle
 =\tfrac12(e_{c_i}+e_{c_j}+\|S_i-S_j\|^2)
```

gives $\mathcal E_{\widehat p}=O(t^{2m})$ for all $b$. Conversely, such a bound for every fixed $b$ bounds the full real quadratic form by polarization. Taking $b$ transverse to $\widehat p$ leaves a sum of nonnegative terms. At a generic direction any chosen component can be made nonzero with magnitude bounded away from zero. Thus each loss obeys the same order, and the polynomial argument extends the vanishing coefficients to all directions.

**Continuum reference.** Now keep the same mean flux but compare to $h=n$, the normal of the ordinary continuum derivative. For transverse $b\cdot n=0$ there is no negative term in $\mathcal E_n$. Requesting $O(t^{2m})$ for all such probes therefore forces the all-direction sampling bounds as before. But

$$
 \widehat p=n-\frac{t^2}{24}
 \left(n^{\circ3}-n\sum_i n_i^4\right)+O(t^4)
$$

where $n^{\circ3}$ denotes componentwise cubes. For sampling of order six or higher,

$$
 \boxed{\mathcal E_n(b,tn)
 =\frac{t^4}{576}(b\cdot n^{\circ3})^2+O(t^6)
 \qquad(b\cdot n=0).}
$$

Consequently fourth order is the best simultaneous transverse continuum order. Four channels attain it by the $m=2$ product construction and are necessary by affine independence. For unrestricted $b$ even a common fourth-order guarantee is impossible. It would force sampling of order four by the transverse probes, leaving the quadratic difference $(b\cdot\widehat p)^2-(b\cdot n)^2$ at generic oblique directions.

For $n=(1,2,0)/\sqrt5$ and $b=(2,-1,0)/\sqrt5$ the predicted transverse coefficient is $0.0001$. The [replay](axes.txt) evaluates the two projections separately with ten channels and shows both ratios approaching that value.

## 5. What this rules out

Counting the channels needed for three axial readings alone can substantially overestimate the cost if the same internal directions can serve several measurements. The oblique obstruction has a different origin. It depends on the chosen lattice divergence and identification of mean flux with the continuum probe. A different derivative, a calibrated deconvolution, higher-order field couplings or an additional energy term would need their own calculation.

The argument only concerns the specified static coefficient. It does not classify travelling modes, establish a common physical geometry, or estimate the time, precision or manufacturing cost needed for the sampling law. The high-order hiding result is for one fixed detector. It does not evade the complete-detector trace test of R319.
