# Reading a flux coefficient with a travelling photon

**Daniel John Murray · Bounded Observer · R316 · Mathematical derivation for review**

[Guide](README.md) · [Energy and flux comparison](Ledger.md) · [Calculation](waves.py) · [Results](waves.txt)

The six static coefficients in the layered model have a wave test. Measure both long-wave polarizations along each coordinate axis. **The second-order change in the sum of their six squared speeds is twice the sum of the six static changes** when the first variations have mean zero. Individual speeds reveal a further distinction. The original fixed-link lapse rule splits the two polarizations travelling parallel to the layers for every nonconstant lapse profile.

## 1. The two limits

Use the free, noncompact lattice Maxwell model of R314 with unit lattice spacing. The layers are perpendicular to axis 1 and have arbitrary fixed period $L$. Write $E_i(n)>0$ for the multiplier of the squared electric momentum on a link along $i$ and $B_i(n)>0$ for the multiplier of the squared magnetic flux on a face normal to $i$. These six weights depend only on the layer index $n$. The field amplitudes appear separately below. Bars denote period means.

For either family $w=E,B$ define

```math
 w_1^*=\overline{w_1},\qquad
 w_i^*=\left(\overline{1/w_i}\right)^{-1}\quad(i=2,3).
```

These are also the minimum energy coefficients for fixed mean flux. Averaging a divergence-free field over transverse translations preserves its mean and can only lower this positive quadratic energy. The normal component then has to be constant. For a tangential component with prescribed mean the minimizing field is proportional to $1/w_i$, by completing the square.

**Wave theorem.** For propagation along axis $s$ the two squared phase speeds at long wavelength are

```math
 E_i^* B_j^*,\qquad E_j^* B_i^*,\qquad \{i,j,s\}=\{1,2,3\}.
```

The limit here takes the photon wave number to zero **with the coefficients and their period fixed**. It is available by imposing a Bloch phase or by repeating the original pattern over a larger array with many periods. A single periodic $L^3$ vacuum calculation has no sequence of nonzero momenta approaching zero. Its static flux variables need not be accessible as physical photon states.

## 2. Why the longitudinal constraint leaves just these two modes

Take Bloch vector $\kappa u$ with $|u|=1$, using a phase per lattice step. The forward differences on the periodic part of a field are $D_j=e^{i\kappa u_j}S_j-I$, with $S_1$ the one-layer forward shift and $S_2=S_3=I$. This chooses an origin vertex for each oriented cell. The curl $C_\kappa$ acts by crossing with the vector of differences. With diagonal matrices of the weights define

```math
 Q_\kappa=\sqrt B\, C_\kappa \sqrt E .
```

For electric momentum $p$ and face flux $b$, Hamilton's equations are $\dot p=-C_\kappa^\dagger B b$ and $\dot b=C_\kappa E p$. Thus the positive frequencies are the nonzero singular values of $Q_\kappa$, using variables $\sqrt E p,\sqrt B b$. Any such solution has $p$ in the range of $C_\kappa^\dagger$ and $b$ in the range of $C_\kappa$. This enforces the divergence constraints and omits static harmonic sectors. At zero Bloch momentum a constant flux may be forbidden in the chosen sector. The kernels below are used to calculate a limit of **nonzero** frequencies.

At layer Fourier index $m$, the unweighted curl is a three-dimensional cross product with difference vector

$$
 (e^{i(2\pi m/L+\kappa u_1)}-1,\ e^{i\kappa u_2}-1,\ e^{i\kappa u_3}-1).
$$

Its rank is two except at the zero vector. Weighting by invertible matrices preserves total rank. The rank is $2(L-1)$ at zero and $2L$ for sufficiently small nonzero $\kappa$. Exactly two positive frequencies therefore approach zero.

To find their slopes, compress $`Q'_0`$ from the right kernel of $Q_0$ to its left kernel. Use the period mean inner product. In the right kernel the normal entry is arbitrary and each tangential entry is proportional to $1/\sqrt{E_i}$. The left kernel has the analogous description with $B_i$. In the normal component single out the unit vector $\sqrt{E_1}/\sqrt{\overline{E_1}}$, and likewise on the left. For the tangential components normalize $1/\sqrt{E_i}$ and $1/\sqrt{B_i}$.

The derivative of the curl crosses with $i(u_1S_1,u_2,u_3)$. Each nonzero entry connects different directions. At most one is normal, and the tangential entries become constant after multiplication by their square-root weights. The shift acts only between tangential entries and hence on a constant. A normal entry enters only through the mean after multiplication by its square-root weight. All other normal kernel directions drop out. On the three singled-out directions on each side the compression is therefore exactly

```math
 i\,\sqrt{B^*}\,[u]_\times\,\sqrt{E^*},\qquad [u]_\times v=u\times v,
```

where the stars denote diagonal matrices of the effective multipliers. Along a coordinate axis the two nonzero singular values give the wave theorem.

**Finite error in this reduction.** Let all weights lie in $[\alpha,\beta]$, $L\ge2$, and put $g=2\alpha\sin(\pi/L)$, $q=\beta|\kappa|$. The nonzero singular values of $Q_0$ are at least $g$ by the unweighted Fourier calculation and the minimum singular values of the two weight factors. In the same Fourier basis the norm of crossing with a complex vector is its Euclidean norm, as follows by multiplying the cross matrix by its adjoint. Thus

```math
 \|Q_\kappa-Q_0\|\le q,\qquad
 \|Q_\kappa-Q_0-\kappa Q'_0\|\le\beta\kappa^2/2 .
```

Split both spaces into the kernel complement followed by the kernel. Write the blocks as $A,F,H,D$ in row order. For $q\le g/4$, $A$ has minimum singular value at least $g-q$ and the other blocks have norm at most $q$. Triangular elimination gives diagonal blocks $A$ and $T=D-HA^{-1}F$. Each eliminating factor and its inverse has norm at most $t=g/(g-q)$. Thus $`\|T\|\le tq<g-q`$, and the small singular values before elimination lie between $t^{-2}$ and $t^2$ times the corresponding singular values of $T$, by the singular-value min-max principle. Relative to the derivative compression times $\kappa$, their absolute errors are at most

$$
 (t^2-1)tq+q^2/(g-q)+\beta\kappa^2/2\ \le\ 7q^2/g .
$$

For $L=1$ the whole matrix is in the zero block at the origin and the Taylor bound alone suffices. The estimate is for frequencies. Divide by $|\kappa|$ to bound speed errors. It makes no uniform claim as the gap closes with increasing period.

## 3. What the waves determine

The two polarizations agree along every axis exactly when $`E_i^*/B_i^*`$ is independent of $i$. This also suffices in every oblique direction. When the two matrices are proportional, use $`D[u]_\times D=\det(D)[D^{-1}u]_\times`$ for a positive diagonal $D$. A real cross matrix has equal nonzero singular values. Even with the polarizations identified, the products alone allow reciprocal rescaling of the electric and magnetic coefficients.

Now suppose each of the six weights has expansion $w=1+P f+P^2 h+o(P^2)$ with its own $\bar f=0$. The coefficient $b_w$ of $P^2$ in $`w^*`$ is $\bar h$ in the normal direction and $\bar h-\overline{f^2}$ otherwise. Every product in the wave theorem has zero first variation. Each effective coefficient occurs twice among the six products, so

$$
 [P^2]\sum_{s=1}^3\sum_{\lambda=1}^2 v_{s,\lambda}^2
       =2\sum_{w=E_1,E_2,E_3,B_1,B_2,B_3} b_w .
$$

No tracking of a polarization through a degeneracy is needed for the sum. Nonzero mean first variations would add product terms.

## 4. The lapse-only comparison

For the original R314 cell averages take constant spatial lengths and $N_n=1+P f_n>0$ with $\bar f=0$ and $\overline{f^2}=1$. A transverse link and a normal face read $N_n$, while a normal link and a transverse face read $M_n=(N_n+N_{n+1})/2$. Put $U=1/\overline{1/N}$ and $V=1/\overline{1/M}$. The effective triples are $(1,U,U)$ and $(1,V,V)$. The squared speeds are

| Axis | Two squared speeds | Through order $P^2$ |
|---|---|---|
| 1 | $UV,UV$ | both $1-(2-\delta)P^2$ |
| 2 or 3 | $U,V$ | $1-P^2,\ 1-(1-\delta)P^2$ |

Here $\delta=\overline{(f_{n+1}-f_n)^2}/4$, equal to $\sin^2(\pi/L)$ for a normalized first cosine with $L>2$. Convexity of the reciprocal gives $V>U$ for every nonconstant positive lapse. Thus the split persists as the photon wavelength grows at fixed period. It shrinks in a different limit when the lapse profile itself becomes smooth in lattice units. The quadratic sum is $-8+4\delta$.

**Continuum check.** In continuous space, for a bounded positive periodic lapse bounded away from zero, both Maxwell multipliers are $N$. For propagation normal to the layers, changing to the distance variable $d\xi=dx_1/N$ and the fields $Np,Nb$ reduces each transverse pair to the ordinary unit-speed system. The speed in the original coordinate is $U=1/\overline{1/N}$, using the continuous mean here.

For propagation along axis 2, take $Np$ along axis 3 with scalar amplitude $a(x_1)e^{ikx_2}$. Eliminating the magnetic field gives the periodic problem

$$
 -(Na')'+k^2Na=\omega^2 a/N .
$$

The other polarization follows by exchanging electric and magnetic fields. For the lowest eigenvalue the constant trial function gives $\omega^2\le k^2\bar N U$. Normalize the minimizing amplitude by $\overline{|a|^2/N}=1$. Its derivative has squared norm $O(k^2)$, so by the periodic Poincaré inequality the amplitude approaches a constant up to phase. The term $\overline{N|a|^2}$ therefore tends to $\bar N U$ and gives the matching lower limit for $\omega^2/k^2$. The two transverse directions are equivalent. For a continuous lapse of the same zero-mean, unit-variance perturbation type this gives squared speeds $1-2P^2+o(P^2)$ normal to the layers and $1-P^2+o(P^2)$ parallel to them, with neither polarization split.

The [replay](waves.txt) uses singular values of the original finite Bloch curl for six layer periods, both axial and oblique propagation, and checks the second-order sum and the lapse example. This is an operational check on a specified periodic extension of the system. It does not create access to a missing zero mode inside a single finite cell.
