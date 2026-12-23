# A test for the dynamics hidden in expansion

**R52 · Identifiability within a family of two-level generators**  
[Hardware](Record.md) · [Lean algebra](Trace.lean) · [Compiler report](Lean-log.txt) · [Synthetic forecast](inverse.txt)

In the unqueried semiclassical model, the same expansion history can accompany four different messages. Nevertheless an exact history can tell us **how the device works** within a specified class. It even fixes a response coefficient that was chosen to make the elementary coupling have rank one. We can therefore test that choice by allowing the rank to vary.

## 1. Measurable quantities in an ideal homogeneous history

Set $x=1/b$ and take the calibrated background and time unit from [the model](Record.md). The expansion gives $h=-\dot x/x$. Normalize the initially active component to $e(1)=1$, so $\lambda=h(1)^2-4>0$. Here $1$ in an argument denotes the launch scale. Define
$$
 e(x)=\frac{h^2-(1+x^3)^2}{\lambda x^3},\quad
 r=\frac{de}{dx},\qquad q=e-xr .
$$
The work law gives $r=\langle R\rangle/(J\Omega)$ and $q=\langle M\rangle/(J\Omega)$. Thus $q$ is the normalized trace contribution of these tracks. Even if $q$ reverses, $\dot q=-x\dot r$. For the independently moving tracks of the specified semiclassical model, $p=q/\rho$ predicts the full distribution of pointer counts at every site. A readout or an alternative memory mechanism can change that inference. The [quantized branch](Branch/README.md) does not obey this classical inverse theorem.

## 2. Let the law vary

Take an unknown real symmetric redshifting coefficient $R$ per effective spin with its first diagonal normalized to one. The second diagonal $d$ is independent of the off-diagonal $k$. Choose a positive off-diagonal by a basis phase. The allowed representation is

```math
 i\dot\psi=\Omega
 \begin{pmatrix}x&kx\\kx&m+dx\end{pmatrix}\psi,\quad
 \psi(0)=(1,0),\quad m,k,\Omega>0,\qquad d\ge k^2.
```

In the main example $m=\rho$ and $k=\epsilon$. Extra $d-k^2$ adds a redshifting term proportional to the history index. We assume this two-level form, pure initial data, a strictly expanding scale, and no other unknown source. We allow the load normalization separately from the microscopic frequency, for instance by allowing the initial number per volume to be unknown.

Write $p=|S|^2$ and $`a+i v=L^*S`$. Then
$$
 q=mp,\quad r=1+(d-1)p+2ka,\quad
 \dot q=-2\Omega m k x v,\quad a^2+v^2=p(1-p).
$$
Eliminating the coherence yields
$$
 \boxed{\left(\frac{\dot q}{x}\right)^2
 =B q-U(1-r)^2+2V(1-r)q-W q^2}
$$
with
$$
 B=4\Omega^2m k^2,\quad U=\Omega^2m^2,\quad
 V=\Omega^2 m(1-d),\quad W=\Omega^2[(1-d)^2+4k^2].
$$
[Lean](Trace.lean) checks the cleared polynomial identity. There is an immediate restriction on the response,
$$
 UW-(V+B/2)^2=B\Omega^2m(d-k^2)\ \ge 0.
$$
Equality is precisely the rank-one boundary used in the recorder. A negative result would exclude this positive two-level family under the stated calibration.

## 3. Why the parameters are unique

Near launch $q=m\Omega^2 k^2\tau^2+O(\tau^3)$ by the Schrödinger equation. Therefore $B=2\ddot q(0)$. Wherever $q>0$ set
$$
 Y=(1-r)/q,\qquad Z=(\dot q/x)^2/q,\qquad
 (B-Z)/q=U Y^2-2VY+W .
$$
Any three distinct $Y$ values thus determine the coefficients. The same constant $Y$ cannot persist on an interval of increasing $q$. Otherwise differentiating $1-r=Yq$ and using $\dot q=-x\dot r$ would give $Y=1/x$ throughout that interval, contradicting expansion. There is such an increasing interval immediately after launch. By continuity three distinct values exist. This is exact identifiability, with no claim of a well-conditioned measurement.

Now
$$
 D=\frac{UW-V^2}{B}=\Omega^2m,\quad
 m=\frac U D,\quad k^2=\frac B{4D},\quad
 \Omega^2=\frac{D^2}U,\quad d=1-\frac VD .
$$
The rank condition and all four unknown coefficients are thus testable within the family. Lean checks the uniqueness of the quadratic from three inputs, the rank identity and the inversion. One needs a launch derivative and values of **functions and their derivatives** at selected times. Four isolated measurements of size are insufficient.

**Converse on regular histories.** Suppose a smooth candidate history passes the identity throughout, gives admissible positive parameters, the launch conditions $r(0)=1$, $q(0)=\dot q(0)=0$ in time, and $p=q/m$ in $[0,1]$. Suppose also that points with $\dot q\ne0$ are dense. Reconstruct $a,v$ as above. The identity gives purity. The work law implies
$$
 \dot p=-2\Omega k x v,\qquad
 \dot a=-\Omega[(1-d)x-m]v .
$$
Differentiating purity where $v\ne0$ yields

```math
 \dot v=\Omega\{[(1-d)x-m]a+kx(2p-1)\}.
```

By continuity these are the density-matrix equations everywhere. Their initial value and the inferred scale solve the two-level model, up to an overall phase. This sufficiency argument excludes a spurious constant segment at which squaring may lose the equation for the coherence. An expanding solution of the analytic equations from launch has no such segment.

## 4. Cross-load test and failure modes

The [sample table](observations.csv) was generated by [the forward solver](solve.py). It contains $x,\tau,e,q,\dot q$ at eight fixed scales for each of two loads. The last two columns were generated from the internal state by the exact derivative formulas, including normalization of the numerically evolved spinor. This simulates ideal access to derivatives. It is substantially easier than estimating them from noisy timings. This is an internal mathematical validation.

[The test](inverse.py) uses only the quarter-load rows at $x=0.75,0.5,0.25$ and the synthetic launch value $\ddot q=400000000$. The coefficients recover $m=0.5,\ k=0.02,\ \Omega=10^6$ on the rank-one branch. The fourth coefficient checks the rank choice. No second-load row enters the fit. Integrating anew at full load from launch, the [comparison](inverse.txt) has absolute discrepancies below $1.6\cdot10^{-8}$ on the stored fractions $q$ at the eight checkpoints. The derivative discrepancies reach about $0.00226$. The design matrix has condition number about 530. Perturbing just the first training $q$ by $10^{-6}$ changes the inferred frequency by roughly 56 units. Precision is particularly costly near launch.

The law makes falsifiable predictions at fixed calibration. A new load must obey the same quadratic. Reconstructing the law anew for each load would remove that test. [Three suitably spaced readings](Gravity/README.md) can also expose an early reversal missed by a permanent absorber.

## 5. A counterexample that survives every load

Keep just the $N+1$ position levels of each track with the tridiagonal Hamiltonian in [Record](Record.md). Let the head itself have rest energy $\Omega m n$ at level $n$. Use no local records. Make the sign a spectator that travels with the head. This machine is exactly isometric to the unqueried legal history subspace as far as $M,R$ and the initial preparation are concerned. The isometry intertwines the source operators for every $x$, their products, and the square-root generators in the other calculation. Even arbitrarily many loads or gravitational probes restricted to those operators cannot tell these machines apart.

After the head has gone, a local site in the second machine has no sign to read. Asking for the record locally separates the machines. Thus the expansion can identify the **effective dynamics** within the specified family while failing completely to identify its physical implementation. Nothing here proves that gravitation needs a memory.
