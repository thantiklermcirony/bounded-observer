# A new channel cannot always hide in the old ones

**Daniel John Murray · The Bounded Observer · R202 · 26 December 2026**

[Guide](README.md) · [Formal argument](Loop.lean) · [Constituent proof](Joint.lean) · [Probe count](Rank.md) · [Four readings](Bands.md)

An electron and a positron may first become available at an energy where photons already carry a signal. The rate into the pair can rise while rates into older channels fall. R201 could use the onset if a visible feature survived in the total signal. Here we derive survival from the dynamics of a class of coupled systems, even with interference. We also give a [counterexample](Hidden.md) for instruments that miss part of the response.

The central test is whether the squared mass at the threshold,

$$
 g(k)=B(k)^2-|k|^2,
$$

can change with total momentum $k$. The signal cone defines the norm and the unit speed. Its identification, translation labels and a common comparison of energy and momentum are inputs. No transformation rule for the matter energy $B$ is supplied.

**Result.** On a connected open patch with positive real analytic $B$ and $g>0$, assume the local spectral condition in §1 and the response model of §§2–3 at every proposed transverse crossing. If the full matrix of responses is available, a nonzero jump of the isolated new channel arbitrarily near the opening forces $g$ to be constant. [A weaker access condition](Rank.md) suffices with reciprocity. The argument allows an arbitrarily weak opening, no empty interval in the **total** spectrum, and a pole at the threshold itself. It places no lower bound on the experimental precision needed in general.

## 1 · What must be local

Use the following property of a Hermitian local probe in a translation-invariant vacuum, with Hilbert space positivity, tempered correlations and spectrum inside the future signal cone. Take the two-point representation in [Gaier and Yngvason, §2, equations 1–3](https://arxiv.org/pdf/math-ph/9910032#page=3) as an explicit input. On a timelike patch put $s=E^2-|k|^2$ and $E_s(k)=\sqrt{s+|k|^2}$. The measure is

```math
 d\mu=\frac{M((E_s(k),k),s)}{2 E_s(k)}\,d^3k\,d\rho(s)
```

with polynomial shell weights. Thus for almost every $s$, the density of its absolutely continuous part per $`dE\,d^3k`$ has a representative real analytic in $k$, namely $`\rho'_{\rm ac}(s) M((E_s(k),k),s)`$. Nothing about smoothness in $s$ follows. The statement uses only the cited two-point form. No generalized free-field assumption about higher correlations is needed for this inference.

For $n$ Hermitian local probes, require this representation also for their tested Hermitian combinations. Diagonal readings and sums $O_a+O_b$ recover the real parts of the off-diagonal spectral entries. To get imaginary parts use $O_a+\partial_0 O_b$. Translation covariance multiplies the second matrix element by $\pm iE$, depending on convention. Subtraction of the diagonal terms, including the $E^2$ factor on the second, leaves $\pm2E$ times the imaginary part. Dividing by $2E_s(k)$ is analytic on this patch. The $n^2$ settings have a common full-measure set of good slices. This is a sufficient ideal measurement scheme. In a reciprocal real basis the spectral matrix is real symmetric and ordinary sums suffice.

Assume the measured density matrix is $`\mathrm{Im}\,G/\pi`$, where $`\mathrm{Im}\,G=(G-G^\dagger)/(2i)`$, possibly after removing a known analytic contribution and making an analytic invertible calibration. On each good slice the jump $J=G-G^\dagger$ must then be real analytic in momentum. Recovering this total matrix from local probes is a physical hypothesis. Exclusive reaction counts do not automatically supply it.

## 2 · The transverse experiment

Suppose $dg(k_0)\ne0$ at $s=g(k_0)$ on a good slice. Along a straight momentum line in a direction of nonzero derivative, take the signed detuning

$$
 x=E_s(k)-B(k)=\frac{s-g(k)}{E_s(k)+B(k)}
$$

as local analytic coordinate. It is negative below the opening. No boost of the matter spectrum is assumed. The local spectral condition makes $J$ analytic through $x=0$. Use its unique holomorphic extension in a small disk. When the densities are specified only almost everywhere, take good slices by Fubini and require the response model on open regular regions with continuous representatives. Almost-everywhere equality then extends throughout those regions before restriction to the chosen line.

Here is an exact model for the inverse response. Use a finite space of amplitudes, an old environment and a newly accessible environment. With the convention $(H-z)^{-1}$ for the resolvent, block elimination gives

$$
 D=T-S,\qquad G=D^{-1}.
$$

For example, in a self-adjoint block system, the central block $H_c$ connects to two independent continua by $V_o,V_n$. Solve each continuum equation for the induced amplitude and substitute in the central equation. This gives $T=H_c-z-V_o^\dagger(H_o-z)^{-1}V_o$ and $S=V_n^\dagger(H_n-z)^{-1}V_n$. The continuum states can mix through the central amplitudes repeatedly. On the real axis the total loss identity is

```math
 \mathrm{Im}\,G=G^\dagger(-\mathrm{Im}\,T+\mathrm{Im}\,S)G.
```

The shared factors $G$ change when the new channel appears. Therefore the old contribution need not remain smooth or even be approximately unchanged.

In what follows $z$ complexifies the **detuning** and the matrices are evaluated along the fixed-$`s`$ line. All momentum dependence along this line must be included. We require the following.

1. The outgoing old inverse $T$ admits a holomorphic continuation across this local interval. It can be complex and dissipative at real detunings. Put $T^\sharp(z)=T(\bar z)^\dagger$ in the disk. Regularity is required of the old inverse **before** the coupling through $G$. It is an assumption about the absence of an independent coincident singularity.
2. The new contribution $S$ is analytic on a connected region through a negative real interval and down to the lower side of the positive cut. It is Hermitian on that negative interval. Below-threshold poles can be omitted. At regular positive points $S_\pm$ are its upper and lower boundary values with $S_-=S_+^\dagger$. The physical value is $S_+$. We require $S_+\ne S_-$ at regular points arbitrarily near zero. The connecting region and the negative interval must remain available within arbitrarily small disks.
3. In each sufficiently small disk require regular negative readings accumulating at an interior point of the connected analytic region, and a regular positive point with nonzero jump reached from that same region. The measured $G$ exists at the chosen points. No inverse at zero is required. For projected probes in [Rank](Rank.md), a continued inverse along the path and a regular lower limit are also required.

A concrete realization is an integral $`S(z)=\int_0^R F(t,z)/(t-z)\,dt`$, with $F$ analytic in its second variable with integrable local bounds, Hermitian positive semidefinite for real second argument, and sufficiently regular in $t$ at positive energies. For instance take $F$ continuously differentiable there. The imaginary kernel $\epsilon/((t-x)^2+\epsilon^2)$ has integral tending to $\pi$ at interior $x$ and concentrates at $x$. Subtraction of the value at $x$ gives the common principal value, with the analytic variation in $z$ contributing $O(\epsilon|\log\epsilon|)$ locally. Hence $S_+-S_-=2\pi i F(x,x)$. Bound-state terms can be added if the continued functions exist on the indicated region. The calculation does not require a convergent expansion of $F$ in $t$ at zero. [A finite-band example](Bands.md) realizes the detuning dependence in a bounded self-adjoint model. This alone supplies no spacetime locality.

## 3 · Continue the measured difference

Define $C=T^\sharp-S$. At a regular negative reading $C=D^\dagger$ since $S$ is Hermitian. Multiply the equation $J=G-G^\dagger$ on the left by $D$ and on the right by $C$. This gives

$$
 (T-S)(I+JC)=C .
$$

Both sides are holomorphic throughout the connecting region. The identity theorem propagates the equation from the negative readings. No determinant is divided out during this continuation. Take the limit from **below the cut** at a regular positive point. Put $D_\pm=T-S_\pm$ and $C_-=T^\dagger-S_-=D_+^\dagger$. We now have two equations with the very same measured $J$,

$$
 D_-(I+J C_-)=C_-,\qquad D_+(I+J C_-)=C_-.
$$

The first comes from the continuation. The second is the actual physical reading. It is essential to keep $T$ on its original continuation, changing only the side of the new channel. Since $D_+$ and $C_-$ are invertible, the common right factor is invertible. Consequently $D_-=D_+$, contradicting $S_+\ne S_-$. This proof even permits singular $D_-$ because it never asks for its inverse.

**What this gains.** A lower bound on the size of an onset, a square-root expansion and a model of how the **observed** contribution from each old channel changes are all unnecessary. A positive jump with a shape as flat as $\exp(-1/\sqrt{x})$ for $x>0$ still suffices with the stated continuation. Exact analyticity can distinguish such a change even when every derivative at the opening would miss it. Finite detectors need separate error bounds.

If $g$ varied, its gradient would be nonzero somewhere. Inside a small ball where it remains nonzero, the image contains an interval. A dense set of good $s$ must meet this interval. This produces the forbidden transverse experiment. Therefore

$$
 B(k)=\sqrt{m^2+|k|^2}
$$

on the connected patch for some $m>0$. At this solution no fixed-$`s`$ experiment crosses the threshold locally, so there is no contradiction with a genuine onset as $s$ changes.

[Loop.lean](Loop.lean) proves the two equations agree by analytic continuation and limits in a complex normed algebra, then proves constancy of $g$ using a dense set of slices. The domain, analytic data, boundary limits and relation to the measured jump are hypotheses. The theorem does not establish that a particular physical field supplies them.

## 4 · From one threshold to several particles

Here are the explicit inputs connecting the result to the older observer argument. Assume $B(k)$ is the minimum summed energy of separated constituents at total momentum $k$, or the infimum with the same value. With strictly convex individual energies, positive Hessians and velocities covering the open unit ball, the minimizing momenta have common velocity $v=\nabla B(k)$. Indeed the stationary condition equates the gradients, and adding the supporting planes proves global minimality. Coercivity follows by supporting each energy at the six signed half-speed coordinate velocities. Varying $v$ gives a sum of positive inverse Hessians for the derivative of total momentum, so a small open patch of normals is available. Binding, other particles with the same quantum numbers, or a missing matrix element can invalidate the identification with the tested channel.

Let $U=\gamma(1,v)$, $\gamma=(1-|v|^2)^{-1/2}$ and $[X,Y]=X^0Y^0-\mathbf X\cdot\mathbf Y$. Then $g$ constant implies $Bv=k$, and the scalar support is

$$
 H(U)=\gamma(B-v\cdot k)=m .
$$

R200's candidate classification, based on transitive velocity-record comparisons preserving identical-particle elastic incidence, has the following support functions. Take this family as an explicit hypothesis for the constituents,

$$
 H(U)=[U,A]+\sum_i c_i h_{b_i}(q_i),\quad
 q_i=[U,(1,n_i)],\quad |n_i|=1,\quad c_i>0,
$$

```math
 h_b(q)=\begin{cases}q^b/(1-b),&-1<b<1,\\q(1-\log q),&b=1.\end{cases}
```

$A$ is the sum of constant origins. The interior alternatives are related to [Gibbons, Gomis and Pope, equations 17–18](https://arxiv.org/pdf/0707.2174#page=3). The preferred directions and exponents can differ. R201 supplied the following positive test. Average on a hyperbolic sphere of radius $r>0$ about each tested normal, denoting the operation by $T_r$. Choose three times that radius inside the patch. Put $C_r=\cosh r$ and $S_r=\sinh r$. The offset term is multiplied by $C_r$. For $q^b$ the multiplier is

```math
 \phi(b)=\frac12\int_{-1}^1(C_r-z S_r)^b\,dz
 =\frac{\sinh((1+b)r)}{(1+b)S_r}.
```

Indeed the new null pairing divided by the old one is $C_r-z S_r$ with $z$ the cosine of a uniformly averaged direction in three dimensions. Apply $(C_r I-T_r)(T_r-I)^2$ to the support. A constant gives zero and the offset drops out, leaving

$$
 0=\sum_i c_i q_i^{b_i}
 \frac{C_r-\phi(b_i)}{1-b_i}\big(\phi(b_i)-1\big)^2.
$$

At $b=1$ take the derivative limit $\phi'(1)$ for the quotient, from differentiating $q^b$. The multiplier increases strictly for $b>-1$ by its positive power series in $(1+b)^2$, with values $1,C_r$ at $0,1$. Every term is positive unless $b_i=0$. Thus each constituent has the ordinary square-root energy up to its individual energy and momentum offsets. In this family the point at normal $U$ is then $A_i+c_i U$. The sum fixes $\sum_i c_i=m$ and $\sum_i A_i=0$ by varying $U$. Individual scales and origins remain to be determined.

[Joint.select](Joint.lean) joins the analytic contradiction, the constant squared mass, the normal calculation and the positive-average test. Its scalar inequalities and moment inputs are detailed in [Checks](Checks.md). The theorem depends on identifying the actual dynamics with those inputs. Outside this family there can be exact cancellations between constituent support functions.

## 5 · The physical scope

A bounded observer may only see a projection of the amplitudes. [The number of independent measurements](Rank.md) matters, with a sharp failure [at half rank](Hidden.md). Long-range electric interactions may give infinitely many lines or broadened resonances, discussed in [Coulomb](Coulomb.md). Published [reaction scans](Signals.md) show substantial cancellation. They supply neither the fixed-$`s`$ experiment nor a complete local spectral matrix.

The largest outstanding step is to justify the response decomposition and the accessibility of the relevant amplitudes for a local observable in an interacting theory of matter and radiation. The older sector might develop its own inseparable singularity. A neutral probe can miss some spin or charge sectors. Finite resolution can also average out the signal completely. The result constrains a class of candidate dynamics under a calibrated cone and spectral condition. It does not derive the cone, particle spectrum, coupling constants or gravity from finite observation.
