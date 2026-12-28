# When the face clocks can follow a photon

**Daniel John Murray · Bounded Observer · R317 · Finite model for review**

[Guide](README.md) · [Coupled system](Coupled.md) · [Full spectrum check](waves.py) · [Results](waves.txt)

At any fixed positive clock scale, the face clocks remove the split between the two long-wave photon speeds in the layered lapse test. This result depends on the order of the limits. If the clocks are made slow first, the split returns on the photon branches and nine other modes per vertex become slow. **The static response describes the photons only when the clocks have time to respond.**

## 1. A fixed period with actual clocks

Use a positive lapse $N_n$ of period $L$ in direction 1, constant within each layer, with $\alpha\le N_n\le\beta$. Put

$$
 A_0=\overline N,\qquad H=(\overline{1/N})^{-1},\qquad
 \mu_n=(N_n+N_{n+1})/2,\qquad \delta_n=(N_n-N_{n+1})/2 .
$$

Bars denote period means. The lattice spacing is one. The link momentum $p$ has energy $p^\dagger E p/2$, with diagonal multipliers $(\mu_n,N_n,N_n)$ from the two endpoints of each link. Write $b$ for the face curl of the vector potential.

At each face let $O$ have the four normalized columns given by the constant, the two vertex signs and their product. With $N_v$ the four vertex lapses put

```math
 A=O^\top\mathrm{diag}(N_v)O=
 \begin{pmatrix}\mu&d^\top\\ d&M\end{pmatrix}.
```

The energy is $\tfrac12(b,Y)^\top A(b,Y)+\tfrac12 Z^\top M Z$, with three clock coordinates per face and $[Y_i,Z_j]=i\Omega\delta_{ij}$, $\Omega>0$. At fixed flux the minimizing coordinates are $Z=0$ and $Y=-M^{-1}db$. Completing the square gives the **exact static stiffness**

```math
 B(0)=\mu-d^\top M^{-1}d
      =\frac1{(A^{-1})_{11}}
      =\left(\tfrac14\sum_v N_v^{-1}\right)^{-1}.
```

This is the coefficient of the energy change when a fixed flux displaces the clocks. It does not discard the energy of their oscillations in a vacuum calculation.

A face normal to 1 has $d=0$ and stiffness $N_n$. On each other face the sign along direction 1 couples to the constant with amplitude $\pm\delta_n$. Up to the order and signs of the clock axes, $d=(\delta_n,0,0)^\top$ and $M$ consists of $\mu_n$ and a two-by-two block with diagonal $\mu_n$ and off-diagonal $\delta_n$. Thus the tangential stiffness is $N_n N_{n+1}/\mu_n$. Three clocks on a normal face and two on each tangential face decouple exactly. Over one period their frequencies form seven copies of the list $\Omega N_n$, including multiplicities. The two remaining clocks per layer are retained in the coupled calculation.

## 2. The physical frequency matrix

Take a Bloch vector $k=\kappa u$, $|u|=1$. The period stays fixed as $\kappa$ decreases to zero, for example by repeating the pattern in a larger array. In a single period the curl $C_k$ crosses with the forward differences $e^{ik_j}S_j-I$, where $S_1$ shifts by one layer and $S_2=S_3=I$. On layer Fourier index $m$ these are scalars, with the first equal to $e^{i(k_1+2\pi m/L)}-1$.

Stack the face matrices with $b$ first and the clocks second. Use canonical momentum $Z/\Omega$ for $Y$. The squared frequencies of a positive quadratic oscillator are the eigenvalues of its potential matrix conjugated by the square root of its kinetic matrix, by eliminating momenta from Hamilton's equations. Here they are the positive squared singular values of

```math
 Q_k=A^{1/2}
 \begin{pmatrix} C_k&0\\0&\Omega I\end{pmatrix}
 \begin{pmatrix}\sqrt E&0\\0&\sqrt M\end{pmatrix}.
```

This formula can use all link columns. For a nonzero frequency the link momentum belongs to the range of $C_k^\dagger$ by its equation of motion, and the magnetic flux belongs to the range of $C_k$. Thus the Gauss constraint holds and the null directions from gradients and harmonic fluxes give no counted photons. Static fluxes in §1 are probes of the quadratic form.

Each nonzero difference vector gives a curl of rank two, with both nonzero singular values equal to the vector's Euclidean norm. Consequently the rank of $Q_k$ is $11L-2$ at zero and $11L$ for small nonzero $k$. Multiplying by the two positive outer factors scales each ordered singular value by factors between $\alpha$ and $\beta$, by min-max. In particular the third positive frequency at small nonzero $k$ is bounded below by

```math
 \alpha\min\{\Omega,\ 2\sin(\pi/L)-\kappa\}.
```

Omit the second entry of the minimum if $L=1$. The inequality follows by bounding the change of the differences by $\kappa$ on every nonconstant Fourier index. At most two positive modes soften as $k\to0$ at fixed $\Omega$.

## 3. Finite error from eliminating the clocks

For $\lambda=\omega^2<\Delta^2$ with $\Delta=\Omega\alpha$, eliminate the clock block $\Omega^2 M^2-\lambda I$ of $Q_k^\dagger Q_k-\lambda I$. The resulting link matrix is

```math
 D(\lambda)-\lambda I,\qquad
 D(\lambda)=\sqrt E\,C_k^\dagger B(\lambda)C_k\sqrt E,\qquad
 B(\lambda)=\mu-d^\top M(M^2-\lambda I/\Omega^2)^{-1}d .
```

Each face coefficient stays positive. Indeed it is the Schur complement of the lower block of $A-\mathrm{diag}(0,\lambda M^{-1}/\Omega^2)$, which is positive definite in this range. A normal face is unchanged. The other two have coefficient

$$
 B_n(\lambda)=\mu_n\left(1-\frac{\delta_n^2}{\mu_n^2-\lambda/\Omega^2}\right).
$$

Let $\nu_j^2$ be the ordered positive eigenvalues of $D(0)$, and $\omega_j$ the ordered positive frequencies of the full system, lowest first. Put $\gamma=\max_n\delta_n^2/(N_nN_{n+1})$. Whenever $\nu_j<\Delta$,

$$
 \frac{\nu_j^2}{1+\gamma\nu_j^2/(\Delta^2-\nu_j^2)}
 \ \le\ \omega_j^2\ \le\ \nu_j^2 .
$$

To prove this, the ordered positive eigenvalues of $D(\lambda)$ decrease weakly and continuously with $\lambda$. Their crossings with the increasing line $\lambda$ are the ordered full squared frequencies below $\Delta^2$, with multiplicity. Elimination preserves the number of negative eigenvalues since the eliminated block is positive. Both full and reduced matrices have the same permanent nullity. A branch starting at $\nu_j^2<\Delta^2$ crosses by that value. At its crossing the explicit face formula gives

$$
 B(\lambda)\ \ge\
 \left(1-\frac{\gamma\lambda}{\Delta^2-\nu_j^2}\right) B(0).
$$

Apply min-max on the common kernel complement and rearrange. In particular the clock correction to the squared frequency is at most $\gamma\nu_j^4/(\Delta^2-\nu_j^2)$. This compares with the finite static lattice, so it separates the clock error from ordinary lattice dispersion.

## 4. Long-wave reduction

For clarity, consider any positive diagonal layered weights $E,B$ in the reduced curl $\sqrt B C_k\sqrt E$. At zero momentum its right kernel consists of arbitrary normal components and tangential components proportional to $1/\sqrt{E_i}$. The left kernel uses $B$ instead. The first-order slopes of the two newly positive singular values are the nonzero singular values of the derivative compressed between these kernels. Indeed in bases separating the respective kernel complements, the leading block is invertible at zero. Both off-diagonal blocks are $O(\kappa)$. Eliminating them changes the kernel block by $O(\kappa^2)$ and multiplies on both sides by matrices $I+O(\kappa)$ with inverses of the same form. Singular-value min-max gives the assertion. For $L=1$ the derivative alone suffices.

In the period mean inner product choose the unit normal vector proportional to $\sqrt{E_1}$ and normalize the two tangential vectors above. Do the same with $B$ on the left. In the derivative, $i(u_1S_1,u_2,u_3)$ crosses with the weighted input. The shift acts only between tangential entries, which are constant after the square-root factors. Normal entries couple only through their weighted means. All remaining kernel directions drop out. Thus the nonzero part of the compression comes from

```math
 i\sqrt{B^*}\,[u]_\times\sqrt{E^*},\qquad
 w_1^*=\overline{w_1},\qquad w_i^*=(\overline{1/w_i})^{-1}\quad(i=2,3),
```

where $`[u]_\times v=u\times v`$. In this problem $`E^*=\mathrm{diag}(A_0,H,H)`$. The reciprocal of each relaxed tangential face coefficient is the mean of the two neighboring reciprocal lapses. Its period average is exactly $\overline{1/N}$, so $`B(0)^*=E^*`$.

For a diagonal $D$, $`D[u]_\times D=\det(D)[D^{-1}u]_\times`$ when invertible. The two squared slopes therefore coincide. Since $\nu_1,\nu_2\le\beta\kappa$ by comparison with the unweighted curl, §3 transfers the result to the full system at fixed $\Omega>0$,

$$
 \lim_{\kappa\to0}\frac{\omega_1^2}{\kappa^2}
 =\lim_{\kappa\to0}\frac{\omega_2^2}{\kappa^2}
 = H^2u_1^2+A_0 H(1-u_1^2).
$$

For $N=1+P f$ with mean-zero, unit-mean-square $f$, this gives $1-2P^2+O(P^3)$ normal to the layers and $1-P^2+O(P^3)$ parallel to them. It agrees with the continuum layered-lapse result of R316 at this order for any period. There is no assertion of equal polarizations at finite wave number.

## 5. How the other limits differ

**Slow clocks first.** Hold a nonzero small $k$ fixed. Setting $\Omega=0$ in the matrix for a limiting calculation leaves $2L$ positive frequencies $\tilde\nu_j$ of the frozen curl with magnetic multipliers $(N_n,\mu_n,\mu_n)$. Take the limit through positive $\Omega$, since the clock commutator degenerates at zero. In $Q_kQ_k^\dagger$ the added clock columns contribute a positive perturbation of norm at most $\beta^2\Omega^2$. Hence

$$
 0\le\omega_{9L+j}^2-\tilde\nu_j^2\le\beta^2\Omega^2.
$$

When $\Omega$ is smaller than the least positive curl singular value, the first $9L$ frequencies are between $\alpha\Omega$ and $\beta\Omega$ by the same comparison as in §2. Tracking the photon branches now requires skipping those modes. Put $F=(\overline{1/\mu})^{-1}$. Applying §4 with $`B^*=\mathrm{diag}(A_0,F,F)`$ gives squared speeds $HF,HF$ normal to the layers and $A_0H,A_0F$ parallel to them. For nonconstant lapse $F>H$ by strict convexity of the reciprocal. The same conclusions hold if $\Omega/\kappa\to0$, in which case the lowest two squared speeds tend to zero.

**A joint limit.** Take $\Omega=r\kappa$ with $r\alpha>\beta$. For $0\le y\le\beta^2$ put

$$
 V(y)=\left[\overline{
 \left(\mu_n\left(1-\frac{\delta_n^2}{\mu_n^2-y/r^2}\right)\right)^{-1}}\right]^{-1}.
$$

For the two lowest squared speeds use $y=\lambda/\kappa^2$. The limiting values normal to the layers both solve $y=HV(y)$. Parallel to the layers they are $A_0H$ and the root of $y=A_0V(y)$. Indeed at every fixed trial $y$ the reduced weights in §3 are independent of $\kappa$, so §4 applies to the ordered eigenvalues at that trial. The resulting right sides are continuous and nonincreasing, bounded above by $\beta^2$ and positive at zero. Evaluating on either side of a root brackets the corresponding finite crossing. For nonconstant lapse $`V(y)<H`$ at positive $y$. The split can therefore survive if the clock scale shrinks with the photon wave number. This argument covers the indicated range of $r$ below the clock resonances.

For the four layers $(3/2,1,1/2,1)$ the [replay](waves.txt) finds the following limiting parallel squared speeds.

| Regime | First photon | Second photon |
|---|---:|---:|
| Fixed positive clock scale | 0.857143 | 0.857143 |
| $\Omega=4\kappa$ | 0.849489 | 0.857143 |
| $\Omega/\kappa\to0$, skipping the slow modes | 0.857143 | 0.937500 |

The numerical checks use all $12L$ columns, including every clock and the unphysical null directions, before extracting the positive frequencies. They compare six periods, four clock scales and four directions. The wave test concerns propagation on repeated copies of the pattern. It does not determine a vacuum curvature coefficient or make the additional clocks free.
