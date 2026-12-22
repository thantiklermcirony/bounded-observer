[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Slice/Band3.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When four charge comparisons determine a three-dimensional clock

[Guide](README.md) · [Charge identity](../Record-Law/Clock.md) · [Earlier finite question, §4](../Record-Law/Modes.md) · [Exact calculation](../../collection/Quantum-Slice/band3.py) · [Output](../../collection/Quantum-Slice/band3.txt)

**Conditional finite theorems and counterexamples · 21 December 2026**

Two clocks can pass all four conservation tests at one preparation while the order of two allowed advances still matters. There is a way to exclude this at the same measurement resolution. It requires control of the response spectrum and freedom to vary the preparation. Section 6 gives a check of the spectral assumption using at most 32 fixed reference patterns paired with variable controls.

| What is known | What follows at cutoff $N\ge1$ |
|---|---|
| The clock and the first-order response both have cutoff $N$. The tests hold on an open set of clock profiles. | Curvature vanishes throughout the set if it is continuous. |
| Same cutoff, one fixed profile, even with a nonsingular Hessian almost everywhere | Failure is possible. A sharp example requires tests through $2N$ to expose it. |
| A response reaching $N+1$, with $N\ge2$ | At a profile where cutoff $N$ would have sufficed, even two fundamental waves can disagree. |
| No independent bound on the response | At every fixed profile the four tests leave nonzero first-order forms undetermined. |

## 1. What the tests measure

Use periodic material labels $x,y,z$ and normalized spatial average $\langle\cdot\rangle$. The cutoff box is $`C_N=\{-N,\ldots,N\}^3`$. Let $P_N$ keep exactly these Fourier modes and $V_N$ be the real profiles they span. This is a chosen control geometry. No assumption about physical distances follows from indexing modes this way.

At a given $T\in V_N$, assume the first-order form and four Ward identities from the charge calculation,

$$
K(f,g)=\langle(f\partial_i g-g\partial_i f)B^i\rangle,\qquad
K(f,1)=K(f,\partial_a T)=0\quad(a=1,2,3),\qquad f\in V_N .
$$

The arguments work entry by entry for Hermitian coefficients. Write $e_k=\exp(i k\cdot x)$, $B=\sum_k b_k e_k$ and extend bilinearly. Then $K(e_m,e_n)=i(n-m)\cdot b_{-m-n}$. Integration by parts gives the test residuals

```math
r_0=P_N\mathrm{div}\,B,\qquad
r=P_N\big[2(\mathrm{Hess}\,T)B+(\nabla T)\mathrm{div}\,B\big].
```

If $B\in V_N^3$, the first test gives full zero divergence. The remaining three tests reduce to

```math
A_T B=0,\qquad A_T=P_N(\mathrm{Hess}\,T)\big|_{V_N^3}
```

where the Hessian acts by multiplication before projection. This last projection is decisive.

## 2. Equal resolution suffices for an open set of preparations

**Theorem.** At every $N\ge1$, $A_T$ is invertible for an open dense set of real $T\in V_N$. Consequently the four tests force $B=0$ there. If the first-order representation with this cutoff and all four tests hold on any open family in $V_N$, continuity of $K_T$ extends zero curvature to every member. The coefficient itself need not be assumed continuous.

**Proof for $N\ge2$.** The determinant is a polynomial in the real controls, so a single invertible example suffices. Take $t=2N+1$ and

```math
T_*=\sum_{s=x,y,z}\left[-2\cos s-\tfrac t2\cos(2s)\right].
```

The Hessian is diagonal. On each coordinate line the relevant matrix $A(t)$ of size $2N+1$ has entries $1$ at distance one from the diagonal, $t$ at distance two and zero elsewhere. At $t=0$ it has a one-dimensional kernel spanned by $v=(1,0,-1,0,\ldots,(-1)^N)$. Its adjugate is $(-1)^N vv^\top$ by the first principal cofactor, the determinant of an even path matrix. Thus

```math
\det A(0)=0,\qquad
\left.\frac{d}{dt}\det A(t)\right|_0=(-1)^N v^\top A'(0)v=(-1)^{N+1}2N .
```

An integer root of the integer polynomial $\det A(t)/t$ would divide $2N$. Our $t$ cannot do so. All three coordinate blocks are invertible. Adding small higher harmonics preserves this property.

**Finite certificate for $N=1$.** Set the mean to zero. At each lexicographically positive $q\in C_1$ take $\widehat T_q=1+i$, except $\widehat T_q=i$ at $(1,-1,-1)$ and $(1,0,-1)$. Use conjugates for negative modes. The $81\times81$ complex matrix has $(m,k)$ block $-qq^\top\widehat T_q$ for $q=m-k$, with omitted coefficients zero. The determinant of its realification is

$$
161379831548799026961995657472366346240000>0 .
$$

The accompanying program computes this integer by fraction-free elimination with exact division checks. This completes the polynomial argument at the first cutoff.

An open family here permits all small changes in the retained Fourier controls. Moving the origin of a single pattern or changing its overall amplitude alone would not justify the density step. The conclusion gives local consistency. Global path independence needs the topological conditions in [Clock, §3](../Record-Law/Clock.md).

## 3. A sharp exception at a fixed preparation

Take

$$
T_0=\cos Nx+\cos Ny+\cos Nz,\qquad
B=(\sin Nx\cos Ny,-\cos Nx\sin Ny,0).
$$

One may add the cyclically rotated fields with weights $2,3$ to use every axis, as in the calculation. The divergence vanishes. The Hessian is invertible almost everywhere, but each nonzero component of $`(\mathrm{Hess}\,T_0)B`$ contains a doubled frequency along its own axis. All charge rows with cutoff below $2N$ vanish, while

$$
K(\cos Nx,\cos Ny)=N/2 .
$$

The same value holds after adding $1$ to each velocity, which makes both clock advances nonnegative. Enlarging the tests through $2N$ exposes the discrepancy. This is sharp for the enlarged-test argument of [Modes, §4](../Record-Law/Modes.md) with response cutoff $N$ and this profile. Enlarged tests require the law to be available on those extra directions.

**Exactly which lower modes are safe here?** For any passing response of cutoff $N$, the $i$-th equation is $P_N(\cos(Nx_i)B^i)=0$. At fixed transverse indices the negative output indices force input indices $0,\ldots,N-1$ to vanish. The positive outputs force $-N+1,\ldots,0$ to vanish. The zero output pairs the two surviving endpoint coefficients with opposite signs. Thus $b_k^i$ can survive only at $|k_i|=N$. Zero divergence then requires at least two saturated coordinates at a nonzero coefficient.

If both velocities have cutoff $b\le\lfloor N/2\rfloor$, a sum hitting an endpoint in axis $i$ requires $m_i=n_i$, which kills its contribution to $K$. This bound is sharp. At $b=\lfloor N/2\rfloor+1$, take $m=(b,N-b,0)$ and $n=(N-b,b,0)$. The displayed field gives $K(e_m,e_n)=(2b-N)/2$. A nonzero complex test entails a nonzero real sine or cosine comparison.

## 4. One extra response harmonic can reach the lowest pair

Return to the **invertible** profile $`T_*`$ from §2 for $N\ge2$. Expand only the response cutoff to $N+1$. Put $h(s)=2\cos s+2t\cos(2s)$, one diagonal of its Hessian. We will construct a real even trigonometric polynomial $u(s)=\sum_{|j|\le N+1} a_{|j|} e^{ijs}$ satisfying $P_N(hu)=0$ and $a_1=1$. The field

$$
B=(u(x)u'(y),-u'(x)u(y),0)
$$

has zero divergence and zero projected Hessian product. Again cyclic copies may be added. Yet

$$
K(\sin x,\sin y)=2a_1^2=2 .
$$

Indeed $`\langle\cos x\,u(x)\rangle=a_1`$ and $`\langle\sin x\,u'(x)\rangle=-a_1`$. The number $2$ uses a chosen normalization. It is not a universal physical scale.

**Construction.** Choose $a_{N+1}=1$ initially. Invertibility of $A(t)$ determines the inner coefficients uniquely, and reflection makes them real and even. They obey

$$
a_1=-t a_2,\quad
a_{k-1}+a_{k+1}+t(a_{|k-2|}+a_{k+2})=0\quad(1\le k\le N),\qquad a_{N+2}=0 .
$$

If $a_1=0$, then $a_2=0$ and $a_0\ne0$ by the recurrence. Set $w_j=t^j a_j/a_0$. Then $w_0=1$, $w_1=w_2=0$, $w_3=-t^2$ and for $k\ge2$ through $N$

$$
w_{k+2}=-w_{k+1}-t^2w_{k-1}-t^4w_{k-2}.
$$

Inductively $w_j/t^2$ is an integer congruent to $(-1)^j$ modulo $t$ for $3\le j\le N+2$. This contradicts the final zero. Therefore rescaling to $a_1=1$ is possible. The calculation uses that normalization from the start. Small even perturbations of the same one-dimensional profile in each axis can add every frequency through $N$. The inner matrix stays invertible and the solution with fixed outer coefficient retains $a_1\ne0$ by continuity. The argument does not cover arbitrary mixed perturbations.

## 5. How much information is missing without a response bound?

For a scalar response count only coefficients that can change the measured $K$ on $V_N\times V_N$. At each sum $k=m+n\in C_{2N}$ the differences $n-m$ span exactly the axes with $|k_i|<2N$. A saturated axis gives zero. On every other axis two admissible splits differing by one unit isolate that axis by subtraction. Distinct sums use disjoint coefficients. Conjugate pairing therefore gives the real dimension

$$
d=3(4N-1)(4N+1)^2 .
$$

With $L=(2N+1)^3$, killing a four-dimensional subspace in an alternating form removes at most $\binom L2-\binom{L-4}2=4L-10$ degrees of freedom. Dependent charge directions remove even fewer. At **any fixed profile**, the tests leave at least $d-4L+10$ independent visible first-order forms. Already $N=1$ leaves at least $127$. This counts forms at a point. Extending a form to the curvature of a law on an open domain imposes extra differential conditions.

### Can the fixed-profile examples occur in an actual connection?

Yes, locally, with first order guaranteed at the chosen profile. Let $`K_*`$ be either real example at its zero-mean reference $T_{\rm ref}$. In a nearby chart let $S(T)$ subtract the mean and translate each axis to restore the phase of its reference harmonic ($N$ in §3, $1$ in §4). Those three nonzero coefficients provide a smooth local phase choice. Then $S$ is locally invariant under uniform and rod shifts and $dS_{\rm ref} f$ differs from $f$ only by charge directions. For a constant Hermitian $Z$ take

```math
H_f(T)=\tfrac12 K_*(S(T)-T_{\rm ref},dS_T f)\,Z .
```

The generators commute, are shift invariant and vanish along each shift, so the four charges are conserved with trivial system representation. Antisymmetric differentiation cancels the second derivatives of $S$ and gives $`K_*(dS_T f,dS_T g)Z`$. At the reference this equals $`K_*(f,g)Z`$. The construction uses global phases of the pattern. It gives no first-order guarantee away from that orbit and therefore does not contradict §2.

## 6. An in-band check using at most 32 reference patterns

Under the first-order hypothesis one can **measure the visible part of the omitted response**. This costs additional comparisons of the two orders of advances. It requires no new frequencies of the clock. For any $k\in C_{2N}$ put $s_i=+1$ if $k_i\ge0$, and $s_i=-1$ otherwise. Choose $m=Ns$ and $n=k-m$. Both lie in $C_N$. Whenever $|k_i|<2N$, move one unit of that axis from the corner toward the interior. With $\epsilon_i$ the unit vector,

$$
K(e_{m-s_i\epsilon_i},e_{n+s_i\epsilon_i})-K(e_m,e_n)
=2i s_i b_{-k}^i .
$$

Both new indices remain allowed. Thus a bank of eight corners and their three inward neighbours suffices as first arguments, with the second argument varied across the band. The frequency list is closed under negation, so at most 32 real sine and cosine references suffice. The number of pair comparisons still grows with the size of the band. Forward advances can use a uniform offset when its charge test passes.

Testing only sums outside $C_N$ checks the needed cutoff without assuming all inner comparisons already vanish. If these differences vanish, the curvature **on the tested controls** has a cutoff-$`N`$ representative. All remaining outer coefficients are invisible by §5. This permits the use of §2 at an invertible setting. It establishes neither a true ultraviolet cutoff in nature nor the first-order form itself. A failure of first order can be sought by comparing different admissible splits of the same sum against the reconstruction.

## 7. Finite accuracy and aliasing

At an invertible setting let $\sigma$ be the smallest singular value of $A_T$, $B_l=P_N B$ and $B_h=(P_{2N}-P_N)B$. Higher modes do not contribute to these comparisons. With spatial $L^2$ norms and pointwise operator norms for the suprema, §1 yields

```math
2\sigma\|B_l\|_2\le
\|r\|_2+\|\nabla T\|_\infty\|r_0\|_2+
\big(2\|\mathrm{Hess}\,T\|_\infty+2\sqrt3 N\|\nabla T\|_\infty\big)\|B_h\|_2 .
```

Here $`\|\mathrm{div}\,B_h\|_2\le2\sqrt3N\|B_h\|_2`$ by the frequency box. This makes the two practical costs explicit. Check the conditioning of the preparation and independently bound the unresolved spectrum.

An unpadded grid of $2N+1$ points per axis aliases frequency $2N$ to $-1$ and can fabricate a charge signal in §3. For products of two cutoff-$`N`$ functions, more than $3N$ points per axis suffice to extract the central box exactly. Use at least $4N+1$ to retain the entire product. The accompanying code works directly with integer frequencies and rational coefficients.

Run **python band3.py** using Python 3.10 or later with assertions enabled. The calculation checks the first-band determinant, the explicit failures through $N=8$, the first responding charge rows and all reference splits through that cutoff. The arguments above cover arbitrary finite $N$. No measurement on a physical clock is reported.
