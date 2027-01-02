# Locality from a comparison of forward motions

**R578 · A sufficient condition that imposes no range in advance**  
[Matrix tests](locality.py) · [Transcript](locality.txt) · [Speed bound](Transport.md)

Suppose the first launch of a homogeneous quantum walk is known in full, including its phases. Ordinary monitoring may leave an unknown function of three angles, even with a conserved quantum bit. Two additional measurements suffice under an operational condition. Check whether the power of a difference of two forward motions depends on a relative phase in the preparation. If this dependence vanishes in the test below, the unknown function is constant. A two-tick comparison at a single setting then picks out the original walk. The second result also works without the first test if the largest directional gain is attained at the original launch at every angle. The [speed argument](Transport.md) is separate.

This removes the assumed displacement range in the R576–R577 completion problem. The three inputs, internal dimensions, conserved algebra, complex first step and available controls still have to be supplied. A condition on all angles is substantial. We give both a distributional interpretation for finite data and an example of what a fixed finite apparatus can miss.

## 1. What the observer can do

Use the two branch states, spin and passive record of R576. Suppress the record identity. Write $E,F$ for the maps from spin into the plus and minus branches, respectively. In the computational branch basis they stack $(I,I)$ or $(I,-I)$ vertically and divide by $\sqrt2$. For $k=(x,y,z)$ put

```math
 U(k)=\begin{pmatrix}0&W_+\\W_-&0\end{pmatrix},\quad
 W_+=e^{ixX}e^{iyY}e^{izZ},\quad W_-=e^{izZ}e^{iyY}e^{ixX}.
```

Here $X,Y,Z$ are Pauli matrices. Take any measurable unitary symbol $V(k)$ on the three-torus with the same record algebra. Require the full first step on the plus Bell launch to agree with the reference at all angles. Its two independent record components imply $V(k)E=U(k)E$. Thus $U(k)^\dagger V(k)$ fixes the entire plus spin plane, and by unitarity

$$
 V(k)=U(k)[EE^\dagger+F D(k)F^\dagger],\qquad D(k)\in U(2).
$$

No bound or even finiteness of the Fourier support is used. The unknown dynamics is queried only **forwards**. In the experiment below a coherent programme bit selects between two settings of one physical gate. A shared phase per tick cancels. An uncontrolled relative phase between settings could spoil the inference. Use zero ring momentum, for instance a uniform coherent launch on the ring. Do not average over unresolved momenta.

The first forward call supplies a useful set of preparations. With $m_P$ respectively $I,iX,iY,iZ$, the twists $r_P=0,\pi e_x/2,\pi e_y/2,\pi e_z/2$ produce $E m_P$. The twist $Q=(\pi/2,\pi/2,0)$ produces $F h$, where $h=-iZ$. These statements follow directly by acting on $E$. We keep the Bell record passive. Equivalently use a maximally mixed spin. Its average replaces the inner product of two full spin maps $S,T$ by $\mathrm{tr}(S^\dagger T)/2$.

## 2. Read the hidden law with no inverse and no second walker

Programme two schedules with equal amplitudes. Measure the programme bit in the $X$ or $Y$ basis at the end. The complex sum of their expectations is the overlap of the second history with the first as bra, since $X+iY=2|0\rangle\langle1|$. Repetitions are required.

On arm 1 use $Q$ then $k$. Its output map is $T=V(k)Fh$. On arm 0 use $r_P$ then $u$, where $u$ is either $0$ or $Q$. The respective outputs are $E m_P$ and $F h m_P$. Write the complex readings as $c_{uP}$. The four $m_P$ are an orthonormal basis under $\langle M,N\rangle_n=\mathrm{tr}(M^\dagger N)/2$. Consequently

$$
 T=E\sum_P c_{0P}m_P+Fh\sum_P c_{QP}m_P,\qquad
 D(k)=F^\dagger U(k)^\dagger T h^\dagger .
$$

The reference adjoint here is an ordinary matrix in the calculation on the reported numbers. The apparatus never runs a reverse evolution, never touches the record and never measures a branch or spin. The sixteen real expectation values are sufficient with no claim of minimality. If every expectation is accurate within $\epsilon$, the operator error in $D(k)$ is at most $`4\sqrt2\,\epsilon`$, by orthogonality and the Frobenius norm.

For **one anchor** use the schedules $(0,0)$ and $(Q,Q)$. Their overlap is $`\mathrm{tr}\,D(Q)/2`$. Hence programme outcome $X=-1$ has probability

```math
 p(Q)=\frac{1-\mathrm{Re}\,\mathrm{tr}(D(Q))/2}{2}
     =\frac{\|D(Q)-I\|_{\rm HS}^2}{8}.
```

An alternative works at every $k$ with the additional ability to read the computational branch sign $Z_{\rm br}$. Use $r_Z$ or $Q$ before the same second step at $k$. Then $`\langle X_{\rm prog}Z_{\rm br}\rangle=\mathrm{Re}\,\mathrm{tr}(D(k))/2`$. Indeed $E^\dagger U^\dagger Z_{\rm br} U F=-I$ and $m_Z=-h$. This measures $p(k)$ directly as the probability of a negative product.

## 3. A comparison that does not assume which hidden matrix to seek

Change just coordinate $j$ by a phase $\delta$. Let

$$
 W=V(k+\delta e_j)-V(k),\qquad G=E^\dagger W^\dagger W F .
$$

The matrix $G$ describes how much the squared size of this response can depend on the relative phase between the two preparation branches. It is accessible even without observing those branches.

Use a first programme bit to select $r_P$ or $Q$. Independently use a second bit to select $k$ or $k+\delta e_j$ on the next call. Initialize both in uniform superposition. Read the first in $X$ or $Y$ and give the reading weight one if the second bit is found in its negative $X$ state, zero otherwise. Keep all trials. The complex sum of the two mean scores equals

```math
 s_P=\tfrac14 \langle m_P,Gh\rangle_n,\qquad
 \|G\|_n^2=16\sum_P |s_P|^2,\quad \|M\|_n^2=\mathrm{tr}(M^\dagger M)/2 .
```

The factor $1/4$ comes from the effective map $\pm W/2$ on each arm. There is no assumed state tomography. This comparison alone is insensitive to a constant right factor in $D$ in its squared score.

For a given $k$ define $H_j=-iU^\dagger\partial_j U$. It is a Hermitian involution. Indeed, for each order a single exponential contains that coordinate, so $`U^\dagger(k)U(k+\delta e_j)=\cos\delta\, I+i\sin\delta\,H_j(k)`$. Set $B_j=E^\dagger H_j F$. In the computational branches the two diagonal blocks of $H_j$ are conjugates of the same Pauli axis. Their unit coefficient vectors have inner product $\cos(2k_l)\cos(2k_m)$, where $l,m$ are the other coordinates. For an outer axis, one order leaves the axis fixed and the other rotates it successively about the other two axes. For the middle axis, one rotation about each of the outer axes acts in its respective order. The inner product is the same in both cases. The half-difference is $B_j$, giving

$$
 B_j^\dagger B_j=b_j^2 I,\qquad b_j^2=\tfrac12[1-\cos(2k_l)\cos(2k_m)] .
$$

The two diagonal terms in $W^\dagger W$ contribute zero between $E$ and $F$. Expanding the other two gives the central identity

```math
 G=-i\sin\delta\,B_j(k)[D(k+\delta e_j)-D(k)] .
```

Thus no phase dependence in this gain test at almost every pair of settings implies $D$ constant almost everywhere. The zeros of $b_j$ or $\sin\delta$ have measure zero. Independent replacement of each coordinate then leaves $D$ invariant, so it equals its mean. For continuous $V$ the conclusion holds everywhere. **In this case the observed conditions $G=0$ and $p(Q)=0$ imply $V=U$ on the full torus.** Without continuity an individual exceptional point need have no relationship to the typical value. A proof using an average of $p$ can still select equality almost everywhere.

## 4. A stability estimate without a bandwidth parameter

Take the independent uniform distribution of $k$ and $\delta$ on their tori. Put $`R=\sum_{j=1}^3\mathbb E\|G_j\|_n^2`$, using a fresh pair of settings for each direction. With $\bar D=\mathbb E_k D(k)$ one has

```math
 \boxed{\quad \mathbb E_k\|D(k)-\bar D\|_n^2\le\sqrt{12R}.\quad}
```

To see this, keep the other two angles fixed. Let $v_j$ denote the conditional variance of $D$ as coordinate $j$ varies. It lies between zero and one. For a matrix function $f$ of one angle, independent uniform $s,t$ and Fourier coefficients $f_n$,

```math
 \mathbb E\sin^2(t-s)\|f(t)-f(s)\|_n^2
 =\mathrm{Var}(f)+\tfrac12(\|f_2\|_n^2+\|f_{-2}\|_n^2).
```

Expand the square and use $2\sin^2 t=1-\cos(2t)$. In particular the $`j`$th summand of $R$ is at least $\mathbb E b_j^2 v_j$.

For $`0<z<1/2`$, the event $`b_j^2<z`$ implies either both $`\sin^2 k_l,\sin^2 k_m<z`$ or both $`\cos^2 k_l,\cos^2 k_m<z`$. Each individual probability is $2\arcsin\sqrt z/\pi\le\sqrt z$, whence $`\Pr(b_j^2<z)\le2z`$. Write $u_j=\mathbb E v_j$. Integration of the level sets gives

```math
 \mathbb E b_j^2 v_j\ge\int_0^{u_j/2}(u_j-2z)\,dz=u_j^2/4 .
```

By Fourier orthogonality the full variance is bounded by $\sum_j u_j$, since each nonconstant term appears at least once. Squaring this sum gives at most $3\sum_j u_j^2\le12 R$. The constant is sufficient, with no optimality claim. There exists a constant unitary with mean squared discrepancy at most twice this variance, by taking an independently sampled $D$ as a candidate and averaging.

In displacement variables the variance is exactly the squared Fourier weight of $D$ outside its constant term. The mean square of $V-U(EE^\dagger+F\bar D F^\dagger)$ in normalized four-state Frobenius norm is half that amount. The indicated comparison has only eight marks even if $\bar D$ is not unitary. By orthogonality the total normalized squared Fourier weight of $V$ outside those eight marks is therefore at most $\sqrt{3R}$. This is a bound on physical long-step probability if the Fourier marks are actual resolved outputs and the input internal state is uniformly mixed. It is a coefficient bound if the marks are internal labels.

## 5. Finite observations and failure controls

An unbiased estimator of $R$ selects $j$, one of the four $P$ and one quadrature uniformly, as well as $k,\delta$. Multiply the scores of two independent trials at the **same** setting and multiply by 384. Its expectation is $R$ by section 3. For $N$ independently selected pairs the one-sided upper bound at confidence $1-\alpha$ is the empirical mean plus $384\sqrt{2\log(1/\alpha)/N}$, by boundedness. This is conservative and can be impractically large. The estimate assumes calibrated controls, stable repeated trials and the stated angle distribution.

A finite uniform grid is different from the continuous distribution. On a product grid of $N_j\ge3$ equally spaced angles per coordinate, choose each offset so no angle is a multiple of $\pi/2$. Choose the replacement coordinate independently and uniformly on its own grid. The same Fourier calculation, now modulo $N_j$, gives variance on the grid at most $R_{\rm grid}/\min_{k,j} b_j(k)^2$. If all measured gain contrasts vanish, the hidden matrix is constant **on that grid**. An anchor can be taken there using section 2. No conclusion between grid points follows without a further physical bound. The example $D(k)=e^{4iy}I$ fools every quarter-turn calibration and has full variance one. It has $R=1/2$ under the continuous test. The higher-order examples of R577 likewise cannot be eliminated using only their original probe settings.

Run **python -B locality.py** with NumPy. The checks exercise the two coherent programmes, arbitrary unitary hidden factors, the mixed-gain identity, Fourier examples and saturators for [the transport bound](Transport.md). The arguments above are written proofs. The calculations use ideal operators with no device data. The experiment requires exact relative control of settings, stable preparation, the shared launch formula and a specified Hilbert space. It does not derive these from boundedness alone.
