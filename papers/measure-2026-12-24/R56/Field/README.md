# How much can the wave move the frame?

[R55 wave](../Base/Wave/README.md) · [Reference trajectory](../Base/Recorder.md) · [Arithmetic](check.py) · [Output](results.txt) · [Lean algebra](Recoil.lean) · [Lean log](Lean-log.txt)

For the signed R55 reference state at **every** time, including incomplete pulses, the comoving generator of spatial translations obeys

```math
 |\langle \mathbf P\rangle|<151000,\qquad
 \langle\mathbf P^2\rangle<4.56\times10^{12},\qquad
 \| \mathbf P^2\Psi_0\|<5.88\times10^{12}.
```

Here $\mathbf P^2=\mathbf P\cdot\mathbf P$. This gives a vector error below $2.94\times10^{-12}$ from a recoil term $\mathbf P^2/(2M_{\rm ref} b^2)$ over $\Delta\tau<1$, $b\ge1$, $M_{\rm ref}\ge10^{24}$. The same bound holds for $\sqrt{M_{\rm ref}^2+\mathbf P^2/b^2}-M_{\rm ref}$ by spectral comparison. If other bodies contribute to the moving frame, the mixed terms with their momenta need a separate bound.

These estimates hold for the full field and any inversion-symmetric mode restriction. The ideal bit succeeds with probability **above 0.99952569** with any radial cutoff $\Lambda\ge1200\pi$ (including $10^6$ and $10^{10}$) or no cut, conditional on the R55 enclosures. Arbitrary smaller sets need not carry the signal.

## The momentum random variable

Take the complex plane-wave annihilators of the real scalar. The wave vectors are $\mathbf k=10\pi\mathbf n$ for all nonzero signed triples, $k=|\mathbf k|$. Each opposite pair is a unitary recombination of two real oscillators. Count each signed vector once. Translation acts by phases in this basis. The free evolution is spatially homogeneous, and the chosen reference vacuum has zero total momentum. In the free interaction picture the generator is

```math
 \mathbf P=\sum_{\mathbf k}\mathbf k\,c_{\mathbf k}^\dagger c_{\mathbf k}.
```

Let $r=1/50$, $B=47/2$, $A=1/200000$, and let $S_k$ be the Fourier coefficient of the original radial sender centered at zero. On a fixed branch with signs $t,\sigma$, the coherent amplitude is
$$
 \gamma_{\mathbf k}=\frac{-i k^{3/2}S_k}{\sqrt{C_0}}
 \big[t B \overline{I_1(k)} +\sigma A r^2 k^2
 e^{-i\mathbf k\cdot x_A}\overline{I_2(k)}\big].
$$
Use the time integrals of the R55 wave note stopped at the observation time and zero before the corresponding pulse. They depend only on $k$. In particular
$$
 |I_j|/\sqrt{C_0}\le W=59/32000 .
$$
Indeed $C_0>1$, $|g_k|\le1$ on both pulses, $v^{4/3}/[12(v+2)^2]$ is maximal at $v=4$ and below $59/4000$, and $\int|f|=1/8$.

In a coherent state the mode counts are independent Poisson variables of means $\lambda_{\mathbf k}=|\gamma_{\mathbf k}|^2$, as follows by squaring their number-basis amplitudes. **Add amplitudes before squaring.** The two waves can interfere in a single mode. Also $\mathbf P^2$ contains products of counts from different modes. Write
$$
 \mu=\sum\mathbf k\lambda_{\mathbf k},\quad
 C=\sum\mathbf k\mathbf k^\top\lambda_{\mathbf k},\quad
 d=\sum k^2\mathbf k\lambda_{\mathbf k},\quad
 H_j=\sum k^j\lambda_{\mathbf k}.
$$
For finite mode sets the log characteristic function is $\sum\lambda_{\mathbf k}(e^{i u\cdot\mathbf k}-1)$. Differentiating through degree four gives the mean, covariance, contracted third cumulant and contracted fourth cumulant above. For $X=\mathbf P-\mu$, the fourth moment has one fourth cumulant and three pairings, so $`\mathbb E|X|^4=H_4+H_2^2+2\,{\rm tr}(C^2)`$. Expanding around the mean gives

```math
\begin{aligned}
 \mathbb E|\mathbf P|^2&=|\mu|^2+H_2,\\
 \|\mathbf P^2\psi\|^2=\mathbb E|\mathbf P|^4
 &=|\mu|^4+4\mu\cdot d+2|\mu|^2 H_2+4\mu^\top C\mu\\
 &\quad +H_4+H_2^2+2\,{\rm tr}(C^2).
\end{aligned}
```

The estimates below ensure $H_0,H_4<\infty$. Thus almost surely only finitely many quanta occur and all four derivatives converge absolutely. The same formulas hold in the infinite field. R55's reference labels are orthogonal during sensing and remain so through spin-only gates. The squared norm for the full reference state is the weighted average of branch values. No conditioning on a successful bit is used.

## Control of high frequencies and interference

Write $M_j=\sum k^j|S_k|^2$ on the **whole** lattice, including the constant for $j=0$. The sender is proportional to $`(1-|x|^2/r^2)_+^6`$. Its first five derivatives match zero at the boundary, hence the sixth weak derivatives are ordinary piecewise polynomials in $L^2$. Parseval gives $M_{4l}=\langle|\Delta^lS|^2\rangle$ and $M_{4l+2}=\langle|\nabla\Delta^l S|^2\rangle$ up to $M_{12}$. For the exact upper bounds use $u=|x|/r$, the radial rule $u^{2i}\mapsto 2i(2i+1)u^{2i-2}$ for each unit-radius Laplacian, then a radial derivative if needed. Integrate the resulting square with $u^2du$. For $M_{2j}$ multiply this by
$$
 \frac{(L/r)^3}{4\pi(1024/45045)^2 r^{2j}},\qquad L=1/5 .
$$
The checker replaces $\pi$ with 3 for an upper bound. No truncation of the spatial polynomial's spectrum is needed.

For $j=0,2,4$, the triangle and Cauchy–Schwarz inequalities give
$$
 \sqrt{H_j}\le W\big[B(M_{j+2}M_{j+4})^{1/4}
 +Ar^2(M_{j+6}M_{j+8})^{1/4}\big].
$$
In particular $H_2\le U=4.53\times10^{12}$ and $H_4\le V=5.78\times10^{17}$. At any $\Lambda>0$ the omitted part satisfies
$$
 H_j(k>\Lambda)\le W^2 M_{12}\Lambda^{j-9}(B+Ar^2\Lambda^2)^2 .
$$
This uses nonpositive powers after dividing each term by $k^{12}$. At $\Lambda=10^{6}$ the three bounds are respectively below $8\times10^{-20},8\times10^{-8},80000$. At $10^{10}$ the corresponding bounds are $8\times10^{-40},8\times10^{-20},8$. The last one bounds a fourth cumulant.

For any unit vector $e$ and radial weight $w_k\ge0$ on the full lattice, reflections and coordinate permutations give
$\sum(e\cdot\mathbf k)^2 w_k=\sum k^2 w_k/3$.
The radial envelope $W^2 k^3 |S_k|^2(B+Ar^2 k^2)^2$ majorizes each intensity even after a cut. Its second moment is bounded by the same $U$. Hence $0\le C\le (U/3)I$ and $\mathrm{tr}(C^2)\le U H_2/3$.

The sender alone and the receiver alone each contribute zero to $\mu,d$ by inversion. Only the cross term survives. For the mean projected onto $e$, its absolute value is at most
$2ABr^2W^2\sum |e\cdot\mathbf k|k^5|S_k|^2$.
Extending this positive sum to the whole lattice and using Cauchy–Schwarz with the reflection identity gives
$$
 |\mu|\le 2ABr^2 W^2 M_6/\sqrt3 <151000,\qquad
 |d|\le 2ABr^2 W^2 M_8/\sqrt3 <2.14\times10^{10}.
$$
These bounds do not require the retained lattice to have cubic symmetry. Substitution in the fourth-moment identity gives
$$
 \mathbb E|\mathbf P|^4\le
 |\mu|^4+4|\mu||d|+\tfrac{10}3|\mu|^2U+V+\tfrac53 U^2
 <(5.88\times10^{12})^2 .
$$

## Why a finite wave still delivers the bit

Keep the same prescribed profiles and contact prescription, and restrict the propagating oscillators. The single-sign contact phases are common on the ideal branches, and the two pulses do not overlap. For $\Lambda=10^6$ the absolute omitted contributions to the signal phase and negative log visibility are bounded respectively by
$$
 4ABr^2W^2 M_{12}/\Lambda^7<4\times10^{-21},\qquad
 2A^2r^4W^2 M_{12}/\Lambda^5<2\times10^{-19}.
$$
The powers follow from the $k^5$ and $k^7$ sums in the mixed phase and receiver cost. These are tail errors, not the precision of the full signal calculation.

There is also a direct transfer of the [R55 certificate](../Base/Wave/results.txt). It sums all modes through $k=1200\pi$ and allows the entire absolute remainder for the phase and a nonnegative interval for the receiver cost. The same intervals cover **any subset of the remaining modes**. For a cut containing this inner ball, the signed receiver therefore has

```math
 37961000<G_T<37962000,\quad 13369.53<-D_T<13369.60,
 \quad |AB D_T+\pi/2|<0.00014.
```

With $x=37962000 A^2$, its ideal success is at least
$$
 \frac{1+(1-x+x^2/2-x^3/6)(1-0.00014^2/2)}2 >0.99952569 .
$$
The two factors use the Taylor lower bounds for the exponential and cosine. The Python check uses the displayed R55 intervals as inputs and bounds $\pi$ by the alternating series in $16\arctan(1/5)-4\arctan(1/239)$. It does not rerun the R55 mode solver.

Run `python check.py` and `lean -DwarningAsError=true Recoil.lean` with Mathlib. Lean checks the scalar expansion, merger of centered fourth moments, conditional inequalities and numerical recoil implication. The Poisson law, spatial estimates and their use in the Hamiltonian are analytic arguments. The result bounds a perturbation on a reference trajectory. It does not assert a cutoff-independent gravitational completion or a physically local realization of the reference frame.
