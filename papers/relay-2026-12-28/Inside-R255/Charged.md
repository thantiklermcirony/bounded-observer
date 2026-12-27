# Four specified charge and momentum sectors become light

**Daniel John Murray · The Bounded Observer · R255 · 27 December 2026 · Analytical proof for independent review**

[Study guide](README.md) · [Hamiltonian and conventions](Ring.md) · [Finite spectra](spectrum-long.txt) · [Verification scope](Checks.md)

## 1 · Claim

The winding trial in [the ring construction](Ring.md) gives an excitation in the same particle-number sector as the ground state. Here we want low energies in four **different** sectors, at four specified crystal momenta. One of the sectors is neutral under $Q$ and charged under $Q'$.

Use $L=4k+2\geq6$, $\zeta=9\pi/10$, $\Delta=\cos\zeta$, $\theta=2\pi/5$. Write $N_a$ for the number of fermions of species $a$ above half filling. The charges are $Q=2N_1+N_2$ and $Q'=N_1+2N_2$. The one-site translation $T$ of the uniform copy has eigenvalue $e^{-iP}$. Let $E_L(N,P)$ be its lowest energy in the joint sector and $E_{\mathrm{gs}}$ its ground energy.

**Proposition.** There is a common constant $`C_*`$ independent of $L$ such that for every row

```math
0<E_L(N,P)-E_{\mathrm{gs}}\leq C_*/L.
```

| $N$ | $Q$ | $Q'$ | $P$ modulo $2\pi$ |
|---|---:|---:|---|
| $(2,-1)$ | 3 | 0 | $-\pi/2+\pi/L$ |
| $(1,2)$ | 4 | 5 | $\pi/2+\pi/L$ |
| $(2,1)$ | 5 | 4 | $-\pi/2-\pi/L$ |
| $(-1,2)$ | 0 | 3 | $\pi/2-\pi/L$ |

The same upper bounds hold after adjoining the decoupled dimer copy in its ground state. The momentum in the proposition is that of the uniform copy alone. The mirror has only two-site translation symmetry.

The proof uses the finite periodic XXZ ground-state Bethe equations and an explicit integral identity. It requires no conformal finite-size expansion. The large constant obtained below serves to prove decay. It is unsuitable for predicting the coefficient of $1/L$.

## 2 · The one-chain input

Let $E_m$ denote the lowest energy of the periodic **untwisted spin chain** with Pauli bond $(-XX-YY+\Delta ZZ)/4$ at total $Z/2$ equal to $m$. Spin reversal gives $E_{-m}=E_m$. We need $m=0,1,2$ only. A rotation by $\pi$ about the $Z$ axis on alternate sites changes the two minus signs to plus signs on every bond since $L$ is even. This step is only for the energy calculation.

We use the real consecutive-root ground-state solution of [Yang and Yang, finite periodic chain](https://doi.org/10.1103/PhysRev.150.321). For precise conventions see [Kozlowski, equations (0.1)–(0.8) and the discussion following (0.10)](https://arxiv.org/pdf/1508.05741#page=2). The exchange coefficient in (0.1) is $J=1/4$ and the field is zero. The number of down spins is $n=L/2-m$. Take $\ell_j=j$, $1\le j\le n$. Use the odd real branches of the bare momentum $p$ and the two-body phase $\Theta$ vanishing at zero. Their derivatives in these conventions give

$$
a(x)=\frac{p'(x)}{2\pi}=\frac{\sin\zeta}{\pi(\cosh(2x)-\cos\zeta)},\qquad
k(x)=-\frac{\Theta'(x)}{2\pi}=\frac{-\sin(2\zeta)}{\pi(\cosh(2x)-\cos(2\zeta))}.
$$

For $\pi/2<\zeta<\pi$ both kernels are positive and even. For $`0<t<\pi`$, substituting $y=\tanh x$ gives

```math
\int_{\mathbb R}\frac{\sin t}{\pi(\cosh(2x)-\cos t)}\,dx=1-t/\pi.
```

Apply this to $t=\zeta$ and $t=2\pi-2\zeta$. Thus $\int a=1-\zeta/\pi=1/10$ and $`\|k\|_1=\int k=\kappa=2\zeta/\pi-1=4/5`$. The sign in the definition of $k$ is important.

For the ground-state roots $\lambda_j$ put

```math
\mu=\frac1L\sum_{j=1}^n\delta_{\lambda_j},\qquad
F(x)=\frac{p(x)-\int\Theta(x-y)\,d\mu(y)}{2\pi},\qquad
G=F'=a+k*\mu .
```

The finite equations give

$$
F(\lambda_j)=\frac{j-(n+1)/2}{L}.
$$

Write $`\mu(h)=\int h\,d\mu`$. The bare root energy in [equations (1.49)–(1.50)](https://arxiv.org/pdf/1508.05741#page=13) is $`-2J\sin\zeta\,p'(x)=-\pi\sin\zeta\,a(x)`$. Including the reference energy from [equation (4.23)](https://arxiv.org/pdf/1508.05741#page=49) gives exactly

```math
E_m=L\Delta/4-\pi L\sin\zeta\,\mu(a).
```

The other input is the full-line identity from [Lemma 1.1, equations (1.5)–(1.7)](https://arxiv.org/pdf/1508.05741#page=6). In our convention the kernel called $K$ there is $-k$. Hence

```math
\rho(x)=\frac{1}{2\zeta\cosh(\pi x/\zeta)},\qquad \rho-k*\rho=a.
```

Only this identity for an explicit function is used. In particular we do not apply the fixed-density expansion of Corollary 4.3 of that paper at the excluded endpoint $n/L\to1/2$.

## 3 · A uniform midpoint estimate at half filling

We show that $\mu(a)=\int\rho a+O(L^{-2})$, uniformly over the three choices of $m$. All integrals without limits below are over the real line. Let the signed measure $R$ be $`\mu-G(x)\,dx`$. Evenness of $k$ gives the exact cancellation

```math
R(\rho)=\mu(\rho)-\int \rho a-\mu(k*\rho)
=\mu(a)-\int \rho a.
```

### The sampling interval and the first error bound

Since $G>0$, $F$ is strictly increasing. Its limits are $\pm b/2$ where

$$
b=\int G=1-\zeta/\pi+\kappa n/L
= n/L+\eta/L,\qquad \eta=(1-\kappa)m.
$$

The limits have opposite signs because the two phase functions defining $F$ have opposite limits at the two infinities, independently of the finite shifts by $\lambda_j$. In $u=F(x)$ coordinates the roots sample the midpoints of $n$ consecutive intervals of width $1/L$ filling $[-n/(2L),n/(2L)]$. Two end intervals of width $\eta/(2L)$ each are omitted. Write $`\eta_*=2(1-\kappa)`$.

For any bounded continuous function $h$ of finite total variation, the midpoint error on one sampled interval is at most its width times the variation of $h\circ F^{-1}$ there. A monotone coordinate change preserves total variation. The omitted intervals give an additional error at most $`\eta\|h\|_\infty/L`$. Therefore

```math
|R(h)|\le \frac{\mathrm{TV}(h)+\eta_*\|h\|_\infty}{L}. \tag{1}
```

### Control of the counting density and its derivative

Put $\epsilon=G-\rho$. Substituting $`\mu=G\,dx+R`$ into the equation for $G$ gives

```math
\epsilon=k*\epsilon+k*R,\qquad
\epsilon'=k*\epsilon'+k'*R.
```

The functions and derivatives on the left are bounded for each $L$ by the explicit kernels and the finite mass of $\mu$. Differentiation of the first convolution is justified by boundedness of $\epsilon'$ and integrability of $k$. In the second convolution the derivative acts on the smooth kernel against a finite signed measure. Apply (1) to translates and reflections of $k$ and $k'$. These functions have finite variation by exponential decay of their derivatives. Since convolution by $k$ has supremum-norm bound $\kappa<1$,

```math
\|\epsilon\|_\infty,\ \|\epsilon'\|_\infty\le A/L,\qquad
A=\frac{1+\max_{h\in\{k,k'\}}(\mathrm{TV}(h)+\eta_*\|h\|_\infty)}{1-\kappa}.
\tag{2}
```

### Clipping the density

Set $t=2A/L$ and split $\rho=h_0+h_1$ with $h_0=\min(\rho,t)$ and $`h_1=(\rho-t)_+`$. The first piece has supremum at most $t$ and variation at most $2t$. Thus

```math
|R(h_0)|\le 2A(2+\eta_*)/L^2. \tag{3}
```

If $t\ge \rho(0)$ the second piece vanishes. Otherwise take $r>0$ with $\rho(r)=t$. On $(-r,r)$ we have $G\ge\rho/2$ by (2). Define $g=h_1\circ F^{-1}$ on the full counting interval, extending it by zero at both endpoints. It is continuous and piecewise smooth. On its positive part,

$$
g'(u)=\frac{\rho'(x)}{G(x)}=q(x)w(x),\qquad
q=\frac{\rho'}{\rho}=-c\tanh(cx),\qquad
w=\frac{\rho}{G}=\frac1{1+\epsilon/\rho},\qquad c=\pi/\zeta .
$$

Here $`\|q\|_\infty\le c`$, $\mathrm{TV}(q)\le2c$, and $`0<w\le2`$. Moreover

$$
|w'(x)|\le \frac{4A(1+c)}{L\rho(x)},\qquad
\int_{-r}^{r}\frac{dx}{\rho(x)}
=\frac{4\zeta}{c}\sinh(cr)
\le \frac{2}{c\rho(r)}=\frac{L}{cA}.
$$

Thus the variation of $w$ on this interval is at most $4(1+c)/c$. The product rule for variation bounds the variation of $qw$ there by $4c+4(1+c)$. The two jumps to zero at the edges each contribute at most $2c$. Returning to the $u$ coordinate gives

```math
\|g'\|_\infty\le2c,\qquad \mathrm{TV}(g')\le12c+4.
```

The derivative here can be taken one-sided at the two corners. For an interval of width $1/L$, subtract the affine function agreeing with $g$ at the midpoint and with slope one of the midpoint derivatives. Its integral equals the midpoint approximation. The absolute remainder at a point is bounded by its distance from the midpoint times the variation of $g'$ in that interval. Integrating and summing bounds the total sampled error by $(12c+4)/L^2$, using a conservative constant.

The omitted intervals need a separate estimate. The function $g$ vanishes at each full endpoint and is $2c$-Lipschitz. Each omitted interval has width $d=\eta/(2L)$. Its integral is bounded by $`\int_0^d 2cu\,du=cd^2`$, **even if the clipped part extends into that interval**. Including both ends gives

```math
|R(h_1)|\le \frac{12c+4+c\eta_*^2/2}{L^2}. \tag{4}
```

Combining (3) and (4) with the exact cancellation proves

```math
|E_m-Le_\infty|\le B_*/L,\qquad
e_\infty=\Delta/4-\pi\sin\zeta\int\rho a,
```

```math
B_*=\pi\sin\zeta\left[2A(2+\eta_*)+12c+4+c\eta_*^2/2\right].
```

In particular $`E_m-E_0\le 2B_*/L`$ for $m=1,2$. This comparison controls the untwisted sector energies directly at fixed distance from half filling.

## 4 · Restore the physical seam and select momentum

Now work in the original occupation convention of [Ring.md](Ring.md), with negative interior hopping. Let $r_a=L/2+N_a$ and define

$$
(\phi_1,\phi_2)=\theta(N_2,-N_1),\qquad
\alpha_a=\phi_a+\pi N_a\pmod{2\pi},\qquad -\pi<\alpha_a\le\pi .
$$

The unitary $U$ of that paper removes the density phases except at the seam. Forward hops across the seam in the resulting occupation matrix carry $e^{i\alpha_a}$ because $(-1)^{r_a-1}=(-1)^{N_a}$. Let $\Omega_N$ be the product of the two positive untwisted spin ground vectors in the specified number sectors. Each is invariant under cyclic permutation of occupation bits, by positivity and uniqueness. Their energy sum in the untwisted problem is $E_{|N_1|}+E_{|N_2|}$.

Use the physical trial state $UV\Omega_N$ with

$$
V=\exp\left[-\frac{i}{L}\sum_{a=1}^2\alpha_a\sum_{j=0}^{L-1}j n_{aj}\right].
$$

Conjugation of the seam Hamiltonian by $V^\dagger$ on the left and $V$ on the right gives the forward phase $e^{i\alpha_a/L}$ on every bond. Across the seam the factor is $e^{i\alpha_a}e^{-i\alpha_a(L-1)/L}$ as required. The imaginary part has zero expectation in a real vector. Each species has total hopping norm at most $L/2$. The energy excess over the untwisted comparison is at most

$$
\sum_{a=1}^2 \frac L2(1-\cos(\alpha_a/L))
\le \frac{\alpha_1^2+\alpha_2^2}{4L}
=\frac{\pi^2}{20L}.
$$

To check momentum, write $z$ for an occupation configuration and $\tau z$ for its cyclic shift by one site. By the translation phase difference in [Ring.md](Ring.md), including the sign of moving an occupied final site through the other fermions of its species,

```math
U^\dagger T U\,|z\rangle=
\exp\left(i\sum_a[\alpha_a n_{a,L-1}-\phi_a/2]\right)|\tau z\rangle .
```

The ratio of the diagonal entries of $V$ at $\tau z$ and $z$ is $\exp(i\sum_a[\alpha_a n_{a,L-1}-\alpha_a r_a/L])$. Therefore $V^\dagger U^\dagger T U V$ acts on $\Omega_N$ by the constant phase $e^{-iP}$ with

$$
P=\sum_a\left[\frac{\phi_a-\alpha_a}{2}-\frac{\alpha_a N_a}{L}\right]\pmod{2\pi}.
$$

For transparency the four phase pairs in units of $\pi/5$ are

| $N$ | $5\phi/\pi$ | $5\alpha/\pi$ |
|---|---|---|
| $(2,-1)$ | $(-2,-4)$ | $(-2,1)$ |
| $(1,2)$ | $(4,-2)$ | $(-1,-2)$ |
| $(2,1)$ | $(2,-4)$ | $(2,1)$ |
| $(-1,2)$ | $(4,2)$ | $(-1,2)$ |

These give exactly the momenta in §1. At half filling the seam phases vanish and $E_{\mathrm{gs}}=2E_0$ by the ground-state argument in [Ring.md](Ring.md). Every trial has one species with $|N_a|=1$ and the other with $|N_a|=2$. The variational principle in the specified joint sector proves the proposition with

```math
C_*=4B_*+\pi^2/20.
```

Strict positivity at every finite size follows from uniqueness of the balanced ground state.

## 5 · Scope and review

The argument uses fixed particle numbers, a specific anisotropy, the finite XXZ root identification and the exact separation of the two copies. The result guarantees states in the four listed sectors at energies vanishing at least as fast as $1/L$. It gives no matching lower bound. A selected momentum by itself does not establish the direction of propagation of a wave packet. The proof leaves open the limiting velocities, the coefficient of each gap, nonzero local spectral weight in the limit, the full chiral field algebra and stability under couplings between the copies.

The proposed midpoint estimate and its use here are analytical steps submitted for independent review. No claim of priority is made. The [numerical spectra](spectrum-long.txt) give finite examples. Their agreement with the scaling prediction does not certify the uniform estimate or a physical realization.

## 6 · The larger family and a control

The estimate extends to every fixed integer pair $N$ and every fixed pair $J\equiv N\bmod 2$ with $L$ sufficiently large. For any fixed $\pi/2<\zeta<\pi$ use $`\eta_*=(1-\kappa)\max_a|N_a|`$ in §3, adjusting the stated numerical kernel integrals accordingly. At $\zeta=\pi/2$ the zero kernel gives the same argument directly. Keep the full phases $\alpha=\phi-\pi J$ in §4, even if they exceed a principal interval. They implement the same seam and may describe a different trial. Since $N\cdot\phi=0$, the trial has

```math
P=\frac{\pi}{2}(J_1+J_2)+\frac{\pi}{L}J\cdot N,\qquad
E_{\rm trial}-E_{\rm gs}\le\frac{4B_*+\|\phi-\pi J\|^2/4}{L}.
```

At the [arithmetic settings](Families.md) one has $\phi-\pi J=-\pi hN/K$ and $J\cdot N=h$. The seam contribution is then at most $\pi^2/(4KL)$. The momentum offsets $\pm\pi/L$ hold throughout the family. Distinct labels at coincident momentum and charge need not give orthogonal trials. For $N=0$ a trial may contain the ground state.

**Control.** Holding $N,J$ fixed while changing the attraction or seam angle preserves the vanishing upper bound and the momentum formula. These two facts alone cannot establish the proposed chiral weights. [Readout](Readout.md) exhibits an explicit alternative with the same relative charge pattern and a factor of thirteen difference in the normalized response.

[Independent numerical calculation](bethe.py) and [results](bethe.txt) compare the real roots with dense untwisted spectra at 6 and 10 sites and check each trial translation and energy there. The longer calculations through 258 sites solve the untwisted equations only. The common bulk in that display uses numerical quadrature. These checks test the sign, units and finite-size arithmetic of the proposed proof.
