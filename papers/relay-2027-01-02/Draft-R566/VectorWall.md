# The vector inverse passes a site reflection test at finite spacing

**R566 · Free tally lattice · Written proof**  
[Vector construction](Gauge.md) · [Scalar and spinor comparison](paper/SharedPole.pdf) · [Numerical checks](vecwall.py) · [Results](vecwall.txt)

The literal regulated inverse of the compressed five-door ring Hessian has a positive reflected form on **all** vector probes at every positive regulator. At zero regulator the conserved form remains positive, with two polarizations per generic depth pole. This is an exact calculation on the infinite translation-invariant tally lattice. The result concerns a single free two-point function. It gives no reflection theorem for a fluctuating finite register, an interacting measure or a determinant-corrected Hessian.

## 1. Reflection and the two depth poles

Let $r_i$ be the five unit simplex vectors of the paper, $O=\sqrt{4/5}[r_1,\ldots,r_5]$, $z_i=e^{i\theta_i}$ and $\theta_5=0$. Write $h=Oz$, $K=25-|\sum_i z_i|^2$. The compressed Hessian and the response at regulator $\xi>0$ are

$$
 H=K I-5hh^\dagger,\quad 5h^\dagger h=K,\qquad
 G_\xi=4(H+\xi I)^{-1}=\frac4{K+\xi}(I+5hh^\dagger/\xi).
$$

Reflect a site $n\in\mathbb Z^4$ by exchanging its first two entries, denoted by $\sigma n$. The normal is $\nu=(r_1-r_2)/(2v)$ with $v=\sqrt{5/8}$. The vector reflection $R=I-2\nu\nu^T$ exchanges the first two columns of $O$. For a finite current $j_n$ supported on depths $d=n_1-n_2>0$, take $`(\Theta j)_n=R j_{\sigma n}`$. With $\widehat j(\theta)=\sum_n e^{-in\cdot\theta}j_n$, the tested form is

```math
 \int_{\mathbb T^4}\widehat{\Theta j}^{\,\dagger}\,G_\xi\,\widehat j\ \frac{d^4\theta}{(2\pi)^4}.
```

Use $\theta_1=u+w$, $\theta_2=u-w$. Integrating normalized Haar measure over the full $(u,w)$ torus already gives the correct answer. This map is a double cover. The tangential Fourier current at depth $d$ is

$$
 j_d=\sum_{n_1-n_2=d}e^{-i[(n_1+n_2)u+n_3\theta_3+n_4\theta_4]}j_n,\qquad
 \widehat j=\sum_{d>0}s^d j_d,\quad s=e^{-iw}.
$$

In $hh^\dagger$ remove the common phase $e^{iu}$. Then $h$ can be computed from $(s^{-1},s,a_3,a_4,a_5)$, with $a_j=e^{i(\theta_j-u)}$. Put $X=\sum_{j=3}^5 a_j$, $`\Delta=\sqrt{25+\xi-(\mathrm{Im}\,X)^2}`$ and $`c_\pm=(-\mathrm{Re}\,X\pm\Delta)/2`$. Thus

$$
 K+\xi=4(c_+-\cos w)(\cos w-c_-),\quad c_+>1,\quad c_-<-1 .
$$

Writing $\cosh\kappa_\pm=|c_\pm|$ and $s_\pm=\pm e^{-\kappa_\pm}$, the scalar coefficient at depth $D$ is

$$
 \int e^{-iDw}\frac4{K+\xi}\frac{dw}{2\pi}
 =\sum_{\pm}\frac{s_\pm^{|D|}}{\Delta\sqrt{c_\pm^2-1}} .
$$

Partial fractions reduce this to the geometric-series expansion of the Poisson kernel.

## 2. Positive vector residues without a conservation assumption

In the reflected pairing the Fourier index is $D=d+d'\ge2$. Write $h^\sharp(s)$ for the Laurent row equal to $h^\dagger$ on the unit circle. The numerator $I+5hh^\sharp/\xi$ has Laurent degree at most two in both directions. Thus multiplication by each term $s^k$ merely replaces $s_\pm^D$ by $s_\pm^{D+k}$ in the coefficient formula, because $D+k\ge0$. No contact term survives. This argument requires the stated strict support on the positive side.

At a real pole $s=s_\pm$, put $h_s=h(s)$. The tangential part of $h$ depends only on $(s+s^{-1})/2$ and the $a_j$. Its normal component is $(s^{-1}-s)/\sqrt2$. Consequently

$$
 h^\sharp(s)=(R h_s)^\dagger,\qquad
 h_s^\dagger R h_s=-\xi/5
$$

by continuation of $5 h^\sharp h=K$. The reflected form at fixed tangential frequency is exactly

```math
 \sum_{s=s_\pm}
 \frac{J_s^\dagger [R+(5/\xi)(Rh_s)(Rh_s)^\dagger]\,J_s}
 {\Delta\sqrt{c_\pm^2-1}},\qquad
 J_s=\sum_{d>0}s^d j_d .
```

The bracket has kernel spanned by $h_s$. On its $R$-orthogonal complement the second term vanishes and $R$ is positive definite, since $h_s$ is strictly negative in a form of signature $(-,+,+,+)$. Thus each bracket is positive semidefinite of rank three. Independent $J_{s_+}$ and $J_{s_-}$ can already be prescribed at fixed tangential frequency by choosing two distinct consecutive positive depths.

## 3. The conserved massless limit

Impose the **lattice** condition $h^\dagger\widehat j=0$ on real angles. The longitudinal term on the real torus then vanishes. At $\xi\downarrow0$ the integrated pairing converges by domination by a constant times $1/K$, locally integrable in four dimensions. Positivity is preserved.

At a generic tangential frequency both zero-regulator roots still satisfy $|c_\pm|>1$. The Laurent identity for conservation gives $h_s^\dagger R J_s=0$. Each numerator reduces to $J_s^\dagger R J_s$ on this constrained subspace. Here $h_s\ne0$ is null for $R$ and its orthogonal complement has one null line spanned by $h_s$ and two positive directions.

These directions can be attained. In the original phases take currents of Fourier form $e^{-iD\theta_1}A\overline{Oz}$ with $D=2,3$ and $A$ any complex skew-symmetric four-by-four matrix. Their support is in positive depths. At any nonzero vector $a$, the vectors $Aa$ span $`\{y:a^Ty=0\}`$ by choosing an index where $a$ is nonzero. Apply this to the continued row of the constraint transposed at each pole. The two successive shifts permit separate prescription at the two poles since their multipliers $e^{-iu}s_\pm$ differ. Hence the rank count does not rely on unattainable polarizations.

## 4. Exceptional modes and the meaning of the second branch

At $\xi=0$ an endpoint $|c_\pm|=1$ requires all five original phases to agree, hence all are 1. This occurs at $(u,\theta_3,\theta_4)=(0,0,0)$ or $(\pi,0,0)$ modulo periods, with $w=0$ or $\pi$ respectively. Conservation and the invertible four-angle linearization of $Oz$ imply $\widehat j(0)=0$ by considering all approach directions. At either exceptional representative the approaching pole has $J_s=O(\sqrt\xi)$ since $s$ differs from its endpoint by $O(\sqrt\xi)$. Its contribution to the conserved form is $O(\sqrt\xi)$, leaving only the other, regular branch. Neither a divergent value nor an extra massless mode at these representatives is required.

Because $n_1+n_2$ and $d$ have the same parity, $u\mapsto u+\pi$ changes $j_d$ by $(-1)^d$. Simultaneously $w\mapsto w+\pi$ leaves the original character unchanged. The two $c$ roots and the two $s$ roots exchange and change sign. Consequently the residues exchange and the total form is unchanged. The negative root is a signed depth multiplier. A pure normal lattice move is $e_1-e_2$, advancing depth by **two**. Its transfer factors $s_\pm^2$ are nonnegative. No one-depth pure normal translation symmetry is assumed.

Near $u=\theta_3=\theta_4=0$, at zero regulator the positive root tends to one and $c_-\to-4$. Put $k_\parallel=(r_1+r_2)u+r_3\theta_3+r_4\theta_4$. The paper's expansion continued to $w=i\kappa_+$ gives $2v\kappa_+\sim |k_\parallel|$. The pure normal move has length $1/v$ in the coordinates dual to the simplex momentum. Its small-momentum energy is therefore the same as in the continuum scalar and spinor comparison. Length and energy here refer to those coordinates and transfer factors.

The [checks](vecwall.txt) compare depth residues against direct quadrature of the triangle-Hessian inverse and independently constructed conserved currents. They sample the formula, including its two exceptional representatives. The proof of positivity is the residue argument.
