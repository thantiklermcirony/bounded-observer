# One angular detector can compare every even wave

**Daniel John Murray · The Bounded Observer · R207 · 26 December 2026**

[Guide](README.md) · [Lean proof](Readout.lean) · [Dependency report](Readout-log.txt)

A third particle supplies an internal direction. Suppose the relative angle of an outgoing pair can be read against that direction, and an incoming coherent pair of angular modes can be prepared. Can the experiment recover a complex scattering phase using only binary counts? In a single elastic channel the answer is yes for relative phases. The same bounded detector can compare each pair of consecutive even modes. It can tolerate an unknown offset and an unknown **positive** gain.

There is a price. To use the same detector repeatedly one must accumulate errors along a chain. A separate detector pattern for each comparison avoids that accumulation, at the expense of finer angular resolution. Below we derive a bound for each tradeoff and a limitation on any fixed pattern.

## 1 · Four binary counts

Fix the pair invariant mass. Use $x=\cos\theta$ for the relative angle measured from the tagged spectator direction in the pair rest frame. Work in the total angular momentum zero space with measure $d\mu=dx/2$ on $[-1,1]$. Write $F_i=\sqrt{2i+1}P_i$ for the real normalized Legendre basis. The two modes $f=F_\ell$, $g=F_j$ with $`\ell<j`$ acquire unit complex factors $u$ and $v$ in elastic pair scattering. The tagged spectator is taken to decouple. A physical experiment with an interacting third particle must justify that approximation.

Prepare $(f+t g)/\sqrt2$ for $t=1,-1,i,-i$ on separate trials. The outgoing density is

```math
 D_t=\frac{|uf+tvg|^2}{2}
     =\frac{f^2+g^2}{2}+fg\,\mathrm{Re}(t z),
 \qquad z=\overline u v .
```

Orthonormality gives $`\int D_t\,d\mu=1`$. A real pattern $|H(x)|\le1$ defines a binary detector that accepts angle $x$ with probability $(1+H(x))/2$. It can also be applied as a bounded weight to a measured angular distribution. There is no coherent outgoing mode projection. The acceptance probability is

```math
 p(t)=B+\frac{C}{2}\mathrm{Re}(t z),\quad
 B=\int \frac{(1+H)(f^2+g^2)}4\,d\mu,\quad C=\int Hfg\,d\mu .
```

The diagonal term $B$ need not equal $1/2$. Holding the detector fixed across the four settings removes this unknown term exactly. Form the complex difference

$$
 S=p(1)-p(-1)+i\big[p(-i)-p(i)\big]=Cz.
$$

The order $-i$ then $i$ matters. For known nonzero $C$, divide by $C$. For unknown positive $C$, divide by the magnitude $|S|$. The latter uses $|z|=1$. Unknown reversal of the gain can change the sign of the recovered phase. With an incoherent input mixture the interference term disappears.

The largest possible absolute $C$ is $`V=\int|fg|\,d\mu\le1`$, by the triangle inequality and $2|fg|\le f^2+g^2$. The pattern $H=\mathrm{sgn}(fg)$ attains it, with either sign allowed at a zero. The next choice is smooth and has a guaranteed gain.

## 2 · The comparison never becomes arbitrarily faint if the pattern can change

Let $d=j-\ell\ge1$. Use $H(x)=T_d(x)=\cos(d\arccos x)$, the Chebyshev polynomial. This is even for even $d$, so the direction ambiguity of an identical boson pair is immaterial. The normalized Legendre recurrence is

$$
 xF_k=a_k F_{k+1}+a_{k-1}F_{k-1},\qquad
 a_k=\frac{k+1}{\sqrt{(2k+1)(2k+3)}}>\frac12 ,
$$

with the lower term absent for $k=0$. The strict bound follows from $4(k+1)^2-(2k+1)(2k+3)=1$. For the normalization and recurrence see [NIST DLMF §18.3](https://dlmf.nist.gov/18.3) and [§18.9](https://dlmf.nist.gov/18.9).

Multiplying by $x$ raises a mode by at most one. Exactly $d$ multiplications can reach $j$ from $\ell$ only by taking the upper term every time. The leading coefficient of $T_d$ is $2^{d-1}$, by $T_1=x$ and $T_{k+2}=2xT_{k+1}-T_k$. All lower powers drop out by orthogonality. Thus

```math
 \boxed{\displaystyle
 V\ \ge\ C_d=\int T_d F_\ell F_j\,d\mu
     =2^{d-1}\prod_{k=\ell}^{j-1}a_k>\tfrac12 .}
```

This is a bound on the coefficient of the complex response. A single chosen quadrature can still vanish. The result holds for arbitrarily distant references. It makes no claim about the physical cost of preparing high angular momentum or of measuring a rapidly varying pattern.

## 3 · The same experiment for every neighboring pair

For $\ell\to\ell+2$, $T_2(x)=2x^2-1$. The detector accepts with probability **$x^2$**. It uses neither the mode index nor a preferred laboratory axis. Its gain is $2a_\ell a_{\ell+1}>1/2$. At $\ell=0$, $j=2$, for instance, the gain is $4/(3\sqrt5)$ and the offset is $3/7$. The same phase recovery works if the actual acceptance probability is $A+D x^2$ with $D>0$ and values in $[0,1]$. Orthogonality removes $A$ from the gain, which becomes $2D a_\ell a_{\ell+1}$. The detector must remain the same over each group of four settings.

Let the phase of the mode numbered $\ell+2k$ be $u_k$. Adjacent comparisons multiply to

$$
 \prod_{k=0}^{n-1}\overline{u_k}u_{k+1}=\overline{u_0}u_n .
$$

The product of unit-magnitude estimates differs from this by at most the sum of their absolute complex errors, by telescoping. All comparisons together determine the phases within the connected set up to one common phase. If an independent estimate gives $|u_n-1|\le h$, conjugating the product estimates $u_0$ with at most $h$ additional error. A high-index limit $u_n\to1$ can supply the reference when justified. No finite-size error bound follows from a limit without a rate. Separate parity chains need separate references or a way to connect them.

## 4 · What a fixed detector cannot do

For a fixed initial mode $f$ and a fixed bounded pattern $H$, the direct gains to distinct orthonormal references $g_j$ satisfy

```math
 \sum_{j\in J}\left|\int H f g_j\,d\mu\right|^2
 \le \int |H f|^2\,d\mu\le1
```

for every finite set $J$. Subtract the orthogonal projection of $Hf$ on those references and expand the nonnegative squared norm of the remainder. At most $1/r^2$ references can have direct gain at least $r>0$ in magnitude. In particular, a single fixed pattern cannot keep a positive uniform gain from **the same low mode** to all high modes. The neighboring comparison avoids this constraint by changing both modes. This bound concerns a fixed scalar statistic. A full angle histogram can supply many different patterns in postprocessing if its resolution is sufficient.

## 5 · Finite errors and resolution

Write $\hat p(t)$ for the four actual probabilities or estimates. Suppose each differs from its stipulated value by at most $e$. Componentwise subtraction gives $`|\hat S-S|\le2\sqrt2\,e`$. This is deterministic. A statistical confidence statement for observed counts needs its own sampling assumptions.

* With known $C>0$, the error on $z$ is at most $`2\sqrt2\,e/C`$.
* With unknown $`C>2\sqrt2\,e`$, $\hat S\ne0$. The error on $\hat S/|\hat S|$ is at most $`4\sqrt2\,e/C`$. Indeed $||\hat S|-C|\le|\hat S-Cz|$. Apply the triangle inequality after multiplying the difference of unit vectors by $C$.
* With an angular reading $\phi$ satisfying $|\phi-\theta|\le\delta$ radians, the actual $T_d$ pattern changes pointwise by at most $d\delta$. This changes $C_d$ by at most $d\delta V\le d\delta$. The same response must apply at every setting. For even $d$ one can first reflect the reported angle by $\pi-\phi$ when needed, since the pattern is unchanged.

Consequently one can combine these bounds without knowing the actual gain or offset. Under $`2\sqrt2\,e<1/2-d\delta`$ and $|v-1|\le h$,

```math
 \left|\overline{\hat S/|\hat S|}-u\right|
 \le \frac{4\sqrt2\,e}{1/2-d\delta}+h .
```

The four error tolerances here refer to probabilities for the **actual common pattern**. For neighboring even modes $d=2$, the required detector resolution is independent of the mode index. If the same tolerance applies to every comparison, chaining $n$ of them multiplies the first term by at most $n$, with the reference penalty added only once. Preparation errors, leakage out of the elastic packet, and departures from the inert spectator approximation must be bounded separately or included in $e$.

## 6 · Formal scope

[Readout.lean](Readout.lean) checks 28 statements. [The dependency report](Readout-log.txt) lists their axioms. The theorem named `anchored` combines the recurrence, bounded angular error, four probability tolerances and reference error into the last inequality for a **finite weighted rule**. The detector gain remains unknown. The theorem named `chain` checks arbitrary finite transport with a sum of errors. The projection estimate and counting bound are checked in `bessel` and `count`.

The formal input for the angular result is a finite nonnegative weighted rule with the stated orthogonality, normalization and recurrence through the target index. Only the column of inner products against that target is needed, together with the required norms. Such a rule can integrate the polynomial products exactly if it is exact through degree $2j$. The visibility proof uses the recurrence for the moments of $\cos(d\theta)$ and obtains the strict lower bound directly. The displayed product evaluation and the passage to the continuum use the polynomial argument in §2. No claim is made that arbitrarily binned experimental angles satisfy exact quadrature identities. The physical scattering assumptions, coherent source preparation, continuum integrals, and independent high-wave calibration remain outside these Lean proofs.
