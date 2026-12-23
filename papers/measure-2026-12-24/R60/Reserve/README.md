# A wave that gravity cannot identify on one slice

**A pair of exact classical Cauchy constructions · R60**  
[Geometry and constraint solution](../Constraint/Counterbranch.md) · [Profile](../Constraint/Isolated.md) · [Rational certificate](check.py) · [Transcript](results.txt) · [Seven Lean statements](Reserve.lean) · [Log](Lean-log.txt)

A laboratory that emits a pulse must get its energy from somewhere. Can its supply be included in the model before asking gravity to accommodate the pulse?

**Yes for simultaneous data.** At sufficiently small strengths one can hold the spatial metric, its normal derivative, every component of the total stress tensor and the complete number current of the massive supply fixed at every point. One preparation contains a specified scalar wave. Another has no such wave. Outside a fixed laboratory even the individual matter preparations agree. In the interior the distribution of particle velocities changes. A detector sensitive to the scalar can distinguish what the gravitational sources alone cannot identify on this slice.

The supply is a collection of noninteracting classical dust streams of one mass. We construct alternative initial conditions. The parameter between them is **not time**. Interconversion, identical histories, identical future gravitational signals and a quantum implementation do not follow. The surrounding nonuniform expansion and matter in the [torus solution](../Constraint/Counterbranch.md) are common preparation costs.

## 1. Data and conventions

Use the notation of the [constraint analysis](../Constraint/README.md). Let the prescribed scalar initial data be $(\sqrt\lambda u,\sqrt\lambda v)$, the second entry a densitized normal derivative. In a spatial orthonormal frame write
$$
 z_0=\sqrt\lambda\psi^{-6}v,\quad z=\sqrt\lambda\psi^{-2}\nabla u,\quad
 \rho=(z_0^2+|z|^2)/2,\quad j=z_0 z,\quad
 S=zz^T+(z_0^2-|z|^2)I/2 .
$$
Here $j_i=T_{ni}$. The physical energy flux is $-j$. Multiplying the wave data by $c$ multiplies these stresses by $c^2$.

A massive dust stream with normal energy $D$ and physical velocity $w$ contributes $(D,-Dw,Dww^T)$ to $(\rho,j,S)$. In units of the common particle rest mass its number current multiplied by that mass is $D\sqrt{1-|w|^2}(1,w)$. We use the initial normal to identify all components. Holding a current fixed means holding both its density and spatial flux fixed.

## 2. Match the full tensor and the particle current

Take $0<\lambda\le1/160000$. Use the [torus construction](../Constraint/Counterbranch.md) with strength $40\lambda$ to obtain the same $\psi$, expansion, shear and background for all trials. This makes its positive curvature term $f=120\lambda(v^2+G)$, where $G=|\nabla u|^2$. We will replace its prescribed pulse and compensating dust together. We use the same scalar profile, now with strength $\lambda$ and amplitude multiplier $0\le c\le1$.

### Choose a finite set of velocities

Take 19 velocities in the smooth orthonormal axes of the conformally flat torus.
 
* One is zero.
* Twelve are $\pm(3/5)e_i$ and $\pm(24/25)e_i$.
* Six are $\pm(24/25)(3e_i+4e_j)/5$ for $`i<j`$.

For each velocity put $r=\sqrt{1-|w|^2}$. The columns of the matrix $A$ consist of
$$
 (1,w_1,w_2,w_3,w_1^2,w_2^2,w_3^2,w_1w_2,w_1w_3,w_2w_3,r,rw_1,rw_2,rw_3)^T .
$$
These give the ten independent stress entries with **physical flux**, followed by four mass-weighted number-current entries per unit normal energy. All entries are rational.

The [exact calculation](check.py) gives rank 14. Use $B=A^T(AA^T)^{-1}$, so $AB=I_{14}$. For row $i$ of $B$ sum the absolute values of its first ten entries. Let $a_i$ be this sum enlarged, for each opposite pair, to the larger of their two sums. The total satisfies
$$
 C=\sum_i a_i<108.544,\qquad (1.02)^5 C<120.
$$
This fixed matrix certificate depends on neither the pulse nor its position.

### Distribute the reserve

Let $s$ list $(\rho,-j,S)$ in the displayed ordering followed by four zeros. Every entry is bounded in magnitude by $\rho$. For $S$ this follows from its eigenvalues $\rho$ in the gradient direction and $(z_0^2-|z|^2)/2$ perpendicular to it, with the continuous case at zero gradient. Set the 19 normal energy densities to

```math
 W_i(c)=a_i\rho-c^2(Bs)_i.
```

All are smooth and nonnegative by the row bounds. Vanishing weights are allowed. Give their streams proper densities $W_i(c)(1-|w_i|^2)$. At zero wave their physical flux vanishes by opposite pairing. At every amplitude,
$$
 A W(c)+c^2s=A W(0).
$$
Thus all stress entries match exactly. So does the entire massive number current, since the scalar carries none of this particle number. The common normal energy of this subsystem is $C\rho$. The individual streams exchange relative weights across preparations. This construction requires only the total number current of one species to agree.

### Complete both constraints

The remaining dust can be chosen **identically** for every $c$. Indeed
$$
 2\psi^5 C\rho=C\lambda(\psi^{-7}v^2+\psi G)\le f,
 \qquad 1\le\psi<1.02.
$$
There is no net flux of the 19 streams plus wave. Therefore in §2 of the torus solution, substitute $C\rho$ for $\rho_\phi$ and zero for $j_\phi$. The remaining moving dust has $`j_d=-2\,dk`$ and the same strict margin $`2(\rho_d-|j_d|_\gamma)\ge7k^2/2`$. This proves both constraints, the same bounded integrated energy and the same exterior data. The added streams have support only in the compact support of $(v,\nabla u)$. Their velocities stay below light speed even at zeros of the pulse.

**What this rules out.** Even if supplied without error, the local geometry, expansion tensor, full instantaneous stress field and number current do not determine the presence of the wave in this class. The construction concerns what those observations can identify. It does not imply that one solution radiates with no gravitational consequences, that dust can transfer energy to a wave without an interaction, or that the stress of an arbitrary quantum state can be replaced by a classical wave.

### Comparison with the probe scale

Take gain $g=1/6$ for the **original two cubes**. The [bound on the incoming momenta](../Constraint/Isolated.md) gives $g^2 C_P<0.000211/36<1/160000$ in the late loop limit. In the separate [fixed-geometry probe law](../../R59/Probe.md), using the [certified integral](../../R59/Signal/results.txt), the guaranteed signal divided by the limiting standard deviation exceeds
$$
 \frac{0.000854}{\sqrt{(2.4^2/2+36(0.566048)/8)10^{-8}}}>3.66.
$$
The Gaussian tail is below $0.00014$. We have found overlapping strength ranges. The law of that read on the adjusted spacetime remains to be computed. The wider causal collector has a different spatial profile and is not covered by this numerical comparison.

## 3. If the count of each stream must agree

A different construction works for $0<\lambda\le1/4000$ with the original [torus reserve](../Constraint/Counterbranch.md). It holds the number density of **each** of eight streams fixed, along with total normal energy and flux. This time the spatial stresses can differ. The two conclusions should not be combined.

Keep the original metric data. Let $(D_1,J_1)$ be the remaining dust energy and $T_{ni}$ at full wave, and set
$$
 (D,J)=(D_1,J_1)+(1-c^2)(\rho,j),\qquad R=\sqrt{D^2-|J|^2},\quad
 R_1=\sqrt{D_1^2-|J_1|^2}.
$$
The pair is strictly future timelike at every amplitude since $\rho\ge|j|$. A single stream has mass times particle density $R$. Differentiating with respect to $c^2$ gives $-(D\rho-J\cdot j)/R<0$ wherever $\rho>0$. One stream therefore fails even the integrated count test.

Choose $c=\sin\alpha$ for $0\le\alpha\le\pi/2$. Put $A_0=(D+D_1)/2$ and $B_0=(J+J_1)/2$. The surplus is a sum of four **smooth** squares,
$$
 R^2-R_1^2=\cos^2\alpha
 \left[
 A_0|z-B_0z_0/A_0|^2+
 (A_0-|B_0|^2/A_0)z_0^2
 \right]=\sum_{i=1}^4 t_i^2.
$$
Take the three signed components and one signed scalar, using $\cos\alpha$ and the positive roots of the coefficients. This avoids taking a possibly nonsmooth square root of the entire surplus. The coefficients are strictly positive by timelikeness.

Let $m=R_1/4$, $u_i=t_i^2/(R+R_1)$, $q_i=(m+u_i)/R$ and $b_i=t_i\sqrt{(2m+u_i)/(R+R_1)}$. Then $\sum q_i=1$ and $(q_iR)^2-b_i^2=m^2$. For a smooth unit spatial axis $e$ set
$$
 V=\left(\frac{J\cdot e}{R},e+\frac{J(J\cdot e)}{R(D+R)}\right).
$$
In the energy and flux bilinear form $D^2-|J|^2$, this vector is orthogonal to $(D,J)$ and has square $-1$. Take the four opposite pairs
$$
 (D_{i,\pm},J_{i,\pm})=\tfrac12(q_i(D,J)\pm b_iV).
$$
Each pair sums to its assigned share. Every stream has squared amount $m^2/4$ and positive energy since $`|b_i|<q_iR`$ and $`|J\cdot e|<D`$. Set its physical velocity to $-J_{i,\pm}/D_{i,\pm}$. The mass times normal number density in **each** stream is $R_1/8$, independent of amplitude. All the data coincide outside the pulse. Full amplitude has comoving streams. Relative motion stores the energy difference in the other preparations.

The [Lean proofs](Reserve.lean) cover the split algebra given the four squares, including timelikeness, normalization and reconstruction. The [symbolic checks](check.py) include the four squares, the 19-stream matrix certificate, the pulse scale and the tail estimate. The global constraint construction, hypotheses on matter, and distinctions between initial data and time evolution remain written arguments.
