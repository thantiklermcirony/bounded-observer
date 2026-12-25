# Going faster by testing the hole as well

**R159 · A two-sided test on a lattice**

[Main paper](README.md) · [One tag and its limits](Scale.md) · [Exact arithmetic](dual.py) · [Saved results](dual.txt)

A particle can look stable because the lattice bends its energy curve. The same bend can work against a hole. Measuring both tags lets us check the common geometry at higher momentum. The gain has a sharp limit. A cubic bend can hide a real splitting from both tags at once.

| Test | Sufficient range as $r\to\infty$ | First scale where the inference can fail |
| --- | --- | --- |
| Highest particle | $r^2 h\to0$ | $r\asymp h^{-1/2}$ |
| Highest particle and highest hole | $r^3 h^2\to0$ | $r\asymp h^{-2/3}$ |

Here $h=a+\Gamma^{-1}$ in fixed units, with lattice spacing $a$ and separation $\Gamma$ of the heavy bands at rest. Take $\Gamma^{-1}=0$ when there are no heavy bands. The thresholds are worst-case statements for the specified one-sided inequalities. More measurements or a known microscopic model could change them.

## 1. Test and conclusion

Use a finite, strongly connected comparison graph with an incoming edge at every vertex. A loop at one vertex suffices. Each vertex has a Hermitian translation symbol

```math
H_a(p)=\sum_s e^{-ia s\cdot p}H_{s,a},\qquad
\|s\|_1\le b,\qquad
a\sum_s\|s\|_1\|H_{s,a}\|\le v .
```

The integer shifts pair with the momentum labels. The bounds $b,v$ are uniform. Matrix norms are operator norms. At rest a spectral projection $P$ of fixed finite rank $N$ has block $B_a$ of norm at most $B_0$. All other energies have absolute value at least $\Gamma\to\infty$. In chosen low coordinates assume along the sequence that $B_a\to B$ and $`A_a(p)=P H'_a(0)[p]P\to A(p)`$ on a basis. Boundedness gives converging subsequences. Require $A(p)$ nonscalar for every $p\ne0$ in the limit under consideration. Vertex indices are suppressed.

Order the $N$ central energies at each sampled setting, counting multiplicity. Use the same fixed cut $`0<k<N`$ at each setting for a given system. The physical labels presume a sign split there and access to the indicated channels. The algebra uses the indices alone. Set

$$
U(p)=\lambda_N(p),\quad U^h(p)=-\lambda_1(-p),\quad
L(p)=\lambda_{k+1}(p),\quad V(p)=-\lambda_k(-p).
$$

The superscript $h$ marks the highest hole. No equality of particle and hole spectra is assumed. With $D$ as in [Scale.md](Scale.md), test

$$
D^h_{ij}(p)=U_i^h(3p)-U_i^h(p)-L_j(p)-V_j(p),\qquad F_{ij}=D_{ij}+D^h_{ij}.
$$

A scalar shift of any one spectrum by an even function of momentum drops out of this sum. Matrix corrections require more work.

Take both signs of each basis vector and each pairwise sum, $p=rn$. At a given orientation use the same $r$ for every edge. Assume

$$
r\to\infty,\qquad r^3(a+\Gamma^{-1})^2\to0,\qquad
\limsup F_{ij}(rn)/r\le0 .
$$

The last inequality holds on each edge. For both signs of each **basis vector** additionally require a collection of fixed directed cycles covering the vertices, with

$$
\limsup \sum_{i\to j\ \mathrm{in\ cycle}} F_{ij}(rn)\le 0
$$

in absolute energy on each such cycle. Testing $F_{ij}\le o(1)$ on every edge suffices for both conditions.

**Conclusion.** Every such limit has $N=2k$ and the common form

$$
B_i+A_i(p)=(\mu_i+\ell(p))I+C_i(p+z_i)+M_i ,
$$

$$
C_i(p)C_i(q)+C_i(q)C_i(p)=2G(p,q)I,\qquad
M_i C_i(p)+C_i(p)M_i=0 .
$$

Here $\ell$ is common and linear, $G$ is common and positive definite, and $C_i$ is traceless and linear. The shift, rest offset and mass matrix can differ between systems. This is a theorem about limits. A single finite lattice and a finite set of observations cannot certify its asymptotic premises.

## 2. Keep the quadratic term

Write $R=I-P$, $D_0=R H_a(0)R$ restricted to the heavy space and $`C_1=R H'_a(0)[p]P`$. Define

```math
Q_a(p)=\tfrac12 P H''_a(0)[p,p]P-C_1^\dagger D_0^{-1} C_1.
```

Terms involving the heavy space are zero if absent. Write $`w=\|p\|_\infty`$, $K=vw$ and $U_2=abvw^2/2$. Every ordered central energy differs from the corresponding ordered eigenvalue of $B_a+A_a(p)+Q_a(p)$ by at most

$$
\rho(p)=\frac{a^2 b^2 v w^3}{6}
+\frac{2K U_2}{\Gamma}
+\frac{K^2(B_0+2K)}{\Gamma(\Gamma-B_0-2K)}
$$

whenever $\Gamma>B_0+2K$.

To see this, the change in the full matrix has norm at most $K$ by the exponential difference bound. The first and second Taylor remainders have bounds $U_2$ and $a^2 b^2 v w^3/6$. The ordered central energies stay in $[-B_0-K,B_0+K]$ and remain isolated. Write $C=R H_a(p)P$ and $D=R H_a(p)R$. In that energy interval the low Schur matrix is

$$
P H_a(p)P-C^\dagger(D-\lambda I)^{-1}C-\lambda I .
$$

Replacing the inverse by $D_0^{-1}$ costs at most the third term of $\rho$, by the resolvent identity and $`\|C\|\le K`$. Then replacing $C$ by $C_1$ costs at most the second term, since $`\|C_1\|\le K`$ and $`\|C-C_1\|\le U_2`$. Taylor expansion of the first block gives the remaining term. By block elimination the number of negative eigenvalues of the full shifted matrix equals that of the Schur matrix plus the constant negative count in the heavy block. Nullities agree. Thus at the $`j`$th central energy the $`j`$th Schur eigenvalue is zero, including ties. Min–max gives the ordered estimate.

At the settings of interest $\rho=O(r^3 h^2)=o(1)$ and $`\|Q_a(p)\|\le U_2+K^2/\Gamma=O(r^2 h)`$. The quadratic term can grow even though its size divided by $\sqrt r$ tends to zero.

## 3. The leading comparison

At a fixed orientation let $\alpha_1\le\cdots\le\alpha_N$ be the eigenvalues of $A(n)$. The particle and hole maxima both have leading slope $\alpha_N$. The cheap pair has slope $\alpha_{k+1}+\alpha_{N-k+1}$. Dividing $F$ by $2r$ gives

$$
2\alpha_{i,N_i}\le\alpha_{j,k_j+1}+\alpha_{j,N_j-k_j+1}\le2\alpha_{j,N_j}.
$$

Following paths back forces equal maxima. Every incoming edge then forces top multiplicity at least $\max(k,N-k)$. Reverse the direction to obtain the same bottom multiplicity and agreement of the minima. Nonscalarity leaves precisely two slopes, each with multiplicity $k=N/2$.

With $\tau$ the normalized trace, set $\ell(p)=\tau A(p)$ and $C(p)=A(p)-\ell(p)I$. The trace agrees across systems on a basis. The squares of $C$ are common scalar multiples of the identity on the tested vectors. Polarizing the sums gives the first matrix relation in Section 1 with $G(p,q)=\tau(C(p)C(q))$. Nonscalarity gives positive definiteness.

## 4. Why the extra tag works

Fix an oriented basis vector. Use the upper $k$-dimensional spectral subspace of the **current** $A_a(n)$. Its gap to the lower half eventually exceeds a fixed $g>0$ by the two distinct limiting slopes. On that subspace compress $rA_a(n), B_a, Q_a(p)$ to $X,Y,Q$ respectively. The four upper blocks are

$$
S=X+Y+Q,\qquad T=X-Y-Q,\qquad
Z=3X+Y+9Q,\qquad Z^h=3X-Y-9Q .
$$

The hole matrix is the negative of the original matrix at reversed momentum. Its quadratic correction therefore changes sign. These blocks need not commute.

For each matrix write $-,+$ subscripts for the smallest and largest eigenvalues. Interlacing and the variational estimate in [Scale.md](Scale.md) apply equally with

$$
b'=B_0+9(U_2+K^2/\Gamma),\qquad
\eta=\frac{(b')^2}{rg-2b'}=o(1).
$$

Indeed $b'=o(\sqrt r)$. The off-diagonal quadratic form between upper and lower vectors $u,v$ is bounded above by $`\eta\|u\|^2+(rg-2b')\|v\|^2`$. This leaves the enlarged lower block no higher than the smallest upper eigenvalue. Thus each of the eight terms in the paired sum differs from its compressed reading by at most $\rho(3p)+\eta$ for the corresponding vertex. Use $S_+,T_+$ for the tags at $p$, $Z_+,Z^h_+$ at $3p$ and $s=S_-,t=T_-$ for the cheap pair at $p$.

Define at each vertex

$$
f=s+t,\qquad d=Z_++Z^h_+-S_+-T_+-2f .
$$

Then $F_{ij}=d_i+2(f_i-f_j)+o(1)$. We show that $d$ controls the splitting in $Y$, even if $Q$ grows. Put $x=X_+$ and $u=2x-f$. Because $S+T=2X$,

$$
0\le S_+-s\le u,\qquad 0\le T_+-t\le u.
$$

Also $Z+Z^h=6X$, so $Z_++Z^h_+\ge6x$. Together these give $d\ge u\ge0$. One more identity eliminates $Q$ exactly,

$$
8Y=6S-3T-Z=3S-6T+Z^h .
$$

Bound the minimum using the first expression and the maximum using the second. This gives

$$
8(Y_+-Y_-)\le 3S_+-6t+Z^h_+ -6s+3T_++Z_+
=d+4(S_+-s)+4(T_+-t)\le9d .
$$

The factor $9/8$ is sharp for this block estimate. With diagonal $S=(1,0), T=(0,1)$ and $Z=Z^h=3I/2$, take $X=I/2$, $Y=(9/16,-9/16)$ and $Q=(-1/16,1/16)$. Then $d=1$.

Summing along a cycle cancels all $f_i-f_j$. There are finitely many terms, each $d_i$ is nonnegative, and the assumed upper bound on the sum tends to zero. Hence each $d_i\to0$. Across a fixed spectral gap the projections converge, so $B$ has scalar compression on the limiting upper slope. Reversing the ray gives the lower compression. No convergence rate of $A_a$ to $A$ was required.

Put $\mu=\tau B$. In the two equal-rank slope spaces $C(n)$ takes opposite scalar values. The anticommutator with $B-\mu I$ cancels its off-diagonal blocks and yields equal scalar diagonal blocks. By linearity this gives

$$
C(p)(B-\mu I)+(B-\mu I)C(p)=2\tau(C(p)B) I .
$$

Solve $G(p,z)=\tau(C(p)B)$ for $z$, using positive definiteness. Taking $M=B-\mu I-C(z)$ proves the second relation and the claimed form.

## 5. A cubic correction defeats both tags

In each example use one system with a self-edge, one dimension, and three two-level light blocks with $y=1/2,-1/4,-1/4$. Write $\sigma_x,\sigma_z$ for Pauli matrices. Each light block is

$$
H_y(p)=s\sigma_z+\sigma_x+yI,\qquad s=\sin(ap)/a .
$$

Both families have range one, bounded transport, and limiting light matrices $p\sigma_z+\sigma_x+yI$. The limiting intercept on the upper slope has spread $3/4$, contradicting the conclusion of Section 1. Both orientations give identical spectra. Let $m$ be a positive integer tending to infinity, called b in the code.

**Spacing.** Take $a=m^{-3}$ and no heavy levels. At $r=m^2$, for $t=1,3$, the two energies of a block at $tr$ are

$$
y\pm\sqrt{1+s^2}=y\pm(tr-t^3/6)+o(1).
$$

The subtracted cubic comes from the sine series. Thus $D,D^h\to3/4-(27-3)/6=-13/4$. Both tags pass in both directions.

**Heavy levels.** Set $\Gamma=m^3$, $a=\Gamma^{-2}$. Add two heavy blocks $\Gamma I,-\Gamma I$ to each light block, each coupled to the light block by $sI/\sqrt2$, with no direct coupling to each other. Both heavy blocks can use the eigenbasis of the light block. For each light eigenvalue $d_0=y\pm\sqrt{1+s^2}$ the central root satisfies

$$
d_0=\lambda+\frac{s^2\lambda}{\Gamma^2-\lambda^2}.
$$

At the samples below $|d_0|<\Gamma$. The right side is strictly increasing between the poles. The central root has the sign of $d_0$ and magnitude at most $|d_0|$. For $r=m^2$, $p=tr$ we have $|s|=tr+o(1)$ and $\lambda=\pm tr+O(1)$. The fraction is then $\pm t^3+o(1)$, giving

$$
\lambda=y\pm(tr-t^3)+o(1).
$$

Thus $D,D^h\to3/4-(27-3)=-93/4$. In both examples the expression $3/4$ comes from subtracting the two cheapest energies, whose offsets sum to $-3/4$. The offset of a given maximum cancels between settings. The common cubic correction enters with coefficients $27,-1,-1,-1$.

At the lower scale $r=m$ all cubic corrections vanish in the limit and both surpluses tend to $3/4$, exposing the defect. [The calculation](dual.py) brackets the sine with alternating rational sums, square roots by integer arithmetic and central roots by monotone bisection. [The table](dual.txt) records the finite comparisons.

The added hole measurement repairs the quadratic failures in [Scale.md](Scale.md). The two new failures show why a sufficiently high momentum can still be misleading. Identifying the channels, obtaining the necessary energy accuracy and determining the available scale in nature remain physical questions. This proof is written mathematics. The numerical examples use synthetic spectra.
