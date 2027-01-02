# A single launch fixes the entire finite-range completion

**R578 supplement to [section 6](Front.md)** · [Matrix checks](rigid.py) · [Results](rigid.txt)

The conditions in section 6 leave a genuine three-coordinate freedom among analytic walks. Exact finite range removes all of it, whatever the range. This gives a test of a specific propagation law in a known internal architecture. The distinction between strictly finite range and a fast spatial decay is essential.

## 1. Two scalar tests

Use a homogeneous unitary walk on the covering lattice with three integer translation labels, two branch states and two spin states. A two-state reference record is preserved as an identity factor. Write $`\mathrm{Re}\,T=(T+T^\dagger)/2`$. The target in the plus and minus branch basis is

```math
 U=\begin{pmatrix}A&B\\-B&-A\end{pmatrix},\qquad
 A=(W_++W_-)/2,\quad B=(W_--W_+)/2,
```

where $W_+=e^{ixX}e^{iyY}e^{izZ}$ and $W_-=e^{izZ}e^{iyY}e^{ixX}$ with the Pauli matrices. Let $k=(x,y,z)$ and $C(k)=\cos 2x\cos 2y\cos 2z$. Direct multiplication gives $\mathrm{Re}(U^2)=CI$. The launch $g$ is plus on the branch and a normalized Bell pair on spin and record. Suppress identity factors on the record.

**Rigidity theorem.** If the competing walk $V$ in this architecture has a finite Fourier expansion and

```math
 \int\|(V-U)g\|^2=0,\qquad
 \int\|(\mathrm{Re}(V^2)-CI)g\|^2=0 ,
```

then $V=U$ on the entire internal space. There is no prescribed upper bound on its finite range.

With normalized Haar measure the first test equals

```math
 2-2\mathrm{Re}\,\sum_{r\in\{-1,1\}^3}
 \langle [U]_r g,[V]_r g\rangle .
```

The second is the spatial defect of [section 1](Front.md) at two and four ticks with $D=C$. Each test needs finitely many phase-sensitive amplitudes. The first uses specified internal reference states at the eight one-step sites. Neither a finite set of twist samples nor an arbitrary fixed torus at unknown range suffices to identify these cover coefficients. An unwrapped position experiment needs a no-alias guarantee.

## 2. Reduction to real vectors

Both integrands vanish everywhere by continuity. The independent record components give the corresponding identities on both plus spin columns. Thus $`U^\dagger V=\mathrm{diag}(I,D_*)`$, where $`D_*`$ is a unitary Laurent polynomial matrix. Write $A=aI+i u\cdot\sigma$, $B=cI+i v\cdot\sigma$. With $s_x=\sin x$, $c_x=\cos x$ and cyclic notation,

$$
 a=c_x c_y c_z,\quad c=-s_xs_ys_z,\quad
 u=(s_xc_yc_z,c_xs_yc_z,c_xc_ys_z),\quad
 v=(c_xs_ys_z,-s_xc_ys_z,s_xs_yc_z).
$$

In particular $u\cdot v=-ac$. The upper block of the second test gives $`\mathrm{Re}(BD_*B)=\mathrm{Re}(B^2)`$. On each coordinate plane $k_j=0$ the matrix $B$ is anti-Hermitian and generically invertible. Cancel it on both sides to obtain $`\mathrm{Re}\,D_*=I`$, hence $`D_*=I`$ on the planes by continuity.

The diagonal blocks of $`\mathrm{Re}\,V`$ are $aI$ and $`-\mathrm{Re}(AD_*)`$, with upper right block $`J=(BD_*-B^\dagger)/2`$. Since $`2(\mathrm{Re}\,V)^2=I+\mathrm{Re}(V^2)`$, its squared upper-left block equation gives $JJ^\dagger=|v|^2I$. The lower-left equation gives $`(aI-\mathrm{Re}(AD_*))J^\dagger=0`$. Thus $`\mathrm{Re}(AD_*)=aI`$ on the dense set $v\ne0$ and everywhere. Conversely, these two real-part identities on $`BD_*B`$ and $`AD_*`$ imply $\mathrm{Re}(V^2)=CI$ on **both** sectors since $J^\dagger J=JJ^\dagger=|v|^2I$.

The determinant of $`D_*`$ is a scalar Laurent polynomial of modulus one. It is a monomial times a constant. Indeed, order the finite support along a direction with distinct projections. If it contained two or more points the squared modulus would have a nonzero coefficient at the difference of the two extremes. The coordinate planes force the monomial to equal one identically. Consequently $`D_*=(1-r)I+i d\cdot\sigma`$ with $r,d$ real trigonometric polynomials. The two real-part conditions and unitarity now read

```math
 u\cdot d=-ar,\qquad 2c\,v\cdot d=(|v|^2-c^2)r,\qquad
 |d|^2=2r-r^2 .
```

## 3. The obstruction at the highest Fourier mode

Put $L=[u\ v]$, $M=L^\top L$, $G=\det M$, $h=c^2+|v|^2$, $w=(u\times v)\cdot d$, $m=(-2ac, |v|^2-c^2)^\top$. The Gram determinant of $u,v,d$ gives

$$
 (2cw)^2=4c^2G(2r-r^2)-r^2 m^\top\mathrm{adj}(M)m
 =8c^2G r-|u|^2 h^2 r^2 .
$$

Here $2c L^\top d=rm$ and direct expansion using $u\cdot v=-ac$ gives $4c^2G+m^\top\mathrm{adj}(M)m=|u|^2h^2$. No division by a potentially vanishing determinant is required.

If $r\ne0$, its largest Fourier exponent $N$ in $x$ is positive, since $r$ is real and vanishes on the plane $x=0$. Work over the integral domain of complex trigonometric polynomials in $y,z$. The term $8c^2G r$ has largest exponent at most $6+N$. The term $|u|^2h^2r^2$ has largest exponent exactly $6+2N$. Indeed, with $b=c_y^2s_z^2+s_y^2c_z^2$ the coefficients of $e^{2ix}$ in $|u|^2$ and $h$ are respectively

$$
 p=(b-c_y^2c_z^2)/4,\qquad q=-b/4 .
$$

Both are nonzero polynomials. Therefore the square on the left has leading coefficient equal to $-p(qr_N)^2$, where $r_N$ is the leading coefficient of $r$. This is impossible. At $(y,z)=(\pi/4,0)$ the factor $p$ has a simple zero since its $y$ derivative is $1/2$. The order of the first nonzero Taylor term of a nonzero analytic germ adds under multiplication. Hence the proposed coefficient has odd order there, even if $r_N$ vanishes there. The leading coefficient of a square has even order. This contradiction proves $r=0$ and then $d=0$, as claimed.

## 4. What happens with exponentially small tails

For any real trigonometric polynomial $f$, set

```math
 n=L\mathrm{adj}(M)m,\quad F=|u|^2h^2,\quad
 r=\frac{8c^2G f^2}{1+F f^2},\qquad
 d=\frac{4c(f^2 n+f\,u\times v)}{1+F f^2}.
```

The identities $L^\top n=Gm$, $|n|^2=G m^\top\mathrm{adj}(M)m$ and $n\cdot(u\times v)=0$ verify all three real equations in section 2. Thus these completions are unitary and pass both scalar tests exactly, even with the scalar recurrence on the whole space. The denominator stays positive on the real torus. Compactness gives a complex strip free of poles, so shifting the Fourier integration contours gives exponentially decreasing coefficients. Every nontrivial member has infinite range by section 3.

For $f=1$ at $x=y=z=\pi/4$, $r=4/35$ and $`\|D_*-I\|_{\rm op}=\sqrt{8/35}`$. The choice $f=\sin(2x)^j$ with positive integer $j$ gives the same discrepancy there, while matching all derivatives through order $j-1$ on $x=0\bmod\pi/2$. Even high precision near a calibration point can miss a large interior difference.

A stronger measurement can resolve the ambiguity. Given the first test, replace the second by the coherent two-step mismatch

```math
 \int\|(V^2-U^2)g\|^2
 =2-2\mathrm{Re}\,\sum_{r\in\{-2,0,2\}^3}
 \langle[U^2]_r g,[V^2]_r g\rangle .
```

At each twist its integrand is $`\|(D_*-I)B\|_F^2/2=h\|D_*-I\|_F^2/2`$ by the Bell launch and $BB^\dagger=hI$. As $h>0$ on a dense set, exact zero forces $`D_*=I`$ for any continuous completion. For the analytic alternatives the integrand is $2hr$, equal to $4/35$ at the mixed twist above. This stronger test uses specified outgoing internal states at two ticks and thus changes the required experimental access.

These are exact identifiability statements. They give no uniform finite-noise guarantee, no selection of the internal architecture, and no evidence that a physical observer realizes it. The checks exercise the formulas numerically. The uniqueness proof is on paper.
