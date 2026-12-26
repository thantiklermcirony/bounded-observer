# Can a single observer reconstruct the wave geometry?

**Daniel John Murray · Bounded Observer · R195 · Conditional theorem for a finite gapped record**

[Guide](README.md) · [Formal core](TwoRadii.lean) · [Proof report](TwoRadii-log.txt) · [Replay](spectrum.py) · [Results](spectrum.txt)

Two sets of waves can have different limiting speeds and still pass a comparison in both directions at one setting. At that setting the two sets exchange roles exactly. A second setting detects the substitution. The calculation below shows why this works for any finite number of components under the stated conditions.

R192 required a change of observer to mix density with one flux while preserving a complementary family of other readings. We can instead test **one scalar property of the spectrum** on a finite set of lines. This route needs no moving observer, prescribed transverse readings, rotation law, known masses, prescribed ratio of positive to negative frequencies or assignment of a frequency in one setting to a frequency in another. Its costs are an invertible rest matrix, a full spectrum and a specified set of wave comparisons.

## 1 · The starting record

Use a positive coherent local amplitude of finite rank $n$ with translation labels, bounded flux and local continuity. Here is the earlier reduction. For a list of waves let $U$ collect their local vectors $u_j$, spanning the record. Let $J_i$ represent current in direction $i$ on coefficient combinations $z$. The bound

```math
 |z^\dagger J_i z|\le C_i\|Uz\|^2
```

implies that both positive matrices $C_i U^\dagger U\pm J_i$ annihilate the kernel of $U$. Thus $J_i=U^\dagger A_{0i}U$ for a unique Hermitian matrix. Put $A_0(p)=\sum_i p_i A_{0i}$. Continuity of interference between modes implies $U^\dagger W=W^\dagger U$ for the columns $W_j=(E_j I-A_0(p_j))u_j$. Hence $W$ vanishes on the kernel of $U$ and $W=BU$ for a Hermitian $B$. This yields the free equation on the measured waves,

$$
 (B+A_0(p))u=Eu .
$$

Require $B$ invertible. Frequencies here are eigenfrequencies of the coherent record, with signs and multiplicities. They need no interpretation as negative physical storage energies. Access to the complete pencil is an extra condition.

Use $R=B^{-1}$ to define $\gamma(p)=\mathrm{tr}(R^2 A_0(p))/\mathrm{tr}(R^2)$. Set $A(p)=A_0(p)-\gamma(p)I$ and $\widehat E=E-\gamma(p)$. Thus $\mathrm{tr}(R^2 A(p))=0$. This separates a possible common drift. It requires information such as the rest spectrum and diagonal current matrix elements there. Zero flow in every rest eigenstate already gives zero drift. Use independent resolved directions after removing any kernel of $A$.

## 2 · A protocol with no assigned angle or speed

Choose any basis $v_i$ of the spatial phase labels. Test those vectors and each $v_i+v_j$ for $`i<j`$. For one such $v$, abbreviate $A=A(v)$. Along the line $p=-t\widehat E v$ the equation becomes

$$
 Bu=\widehat E D_t u,\qquad D_t=I+tA.
$$

Use only lines for which $D_t$ is positive definite. Test the rest line and two different nonzero magnitudes of $t$, each with both signs. The settings are slopes in a table of frequency and wave vector. Calling these slopes physical velocities would be premature. The direction normalization, slopes, drift correction and multiplicities need independent calibration. With drift the laboratory frequencies on that line are $(1-t\gamma(v))\widehat E$. Avoid the vanishing factor.

At each line collect all $n$ frequencies $\omega_j$ in a common unit for that line. Form the ratio of geometric to arithmetic means of the inverse squared frequencies,

$$
 C(t)=\frac{\left(\prod_j\omega_j^{-2}\right)^{1/n}}
                 {n^{-1}\sum_j\omega_j^{-2}} .
$$

A common gain on the whole spectrum cancels even if it changes between lines. Mode-dependent gains and arbitrary additive offsets do not cancel. This freedom concerns the readout after selecting the lines.

**Test.** At each of the two squared slopes $s=l,h$, $`0<l<h`$, require

$$
 C(\sqrt{s})C(-\sqrt{s})=C(0)^2 .
$$

Three dimensions need six directions, or **25 spectra including the common rest reading**. The number of frequency and multiplicity measurements inside a spectrum can be large.

**Conclusion.** Passing every test is equivalent, within these assumptions, to the existence of a positive spatial form $g$ such that

```math
 \{A(u),A(v)\}=2g(u,v)I,\qquad \{A(v),B\}=0.
```

Consequently $\left(B+A(p)\right)^2=B^2+g(p,p)I$. All resolved rest masses obey $(E-\gamma(p))^2=m^2+g(p,p)$ in the common record. The squared clock component and spatial form occur with opposite signs when written as an invariant. The magnitude and obliqueness of the spatial coefficients are data. Estimating the numerical scale still needs additional calibrated readings.

## 3 · Why two magnitudes suffice

The inverse centered frequencies are the eigenvalues of $D_t^{1/2}R D_t^{1/2}$. Its determinant is $\det(R)\det(D_t)$ and its squared trace moment is

$$
 \mathrm{tr}(R D_t R D_t)=\mathrm{tr}(R^2)(1-t^2 q),
 \qquad q=-\frac{\mathrm{tr}(R A R A)}{\mathrm{tr}(R^2)} .
$$

The mixed term vanishes by centering. In particular $1-t^2q>0$. Both identities use one pencil for all lines. If $a_i$ are the real eigenvalues of $A$ with multiplicity, put $u_i=a_i^2$. Then

$$
 L(s)=\frac12\log\frac{C(\sqrt{s})C(-\sqrt{s})}{C(0)^2}
     =\frac1n\sum_i\log\frac{1-su_i}{1-sq}.
$$

This is the crucial cancellation. We require $L(l)=L(h)=0$. Set

$$
 x_i=\frac{1-hu_i}{1-hq}>0,\qquad
 w=\frac{l(1-hq)}{h(1-lq)}\in(0,1).
$$

The factors at the smaller slope are exactly $1-w+w x_i$. Since $\log$ is strictly concave, $\log(1-w+w x_i)\ge w\log(x_i)$ with strict inequality unless $x_i=1$. The summed difference vanishes. Every $u_i=q$, hence $A^2=qI$. There was no prior sign assumption on $q$.

In the eigenbasis of $A$, put $W_{ij}=|R_{ij}|^2/\mathrm{tr}(R^2)$. These nonnegative weights sum to one, and $\sum_{ij}W_{ij}a_i a_j=-q$. Consequently

$$
 \sum_{ij}W_{ij}(a_i+a_j)^2=0 .
$$

Whenever $R_{ij}\ne0$, the two eigenvalues are opposites. Thus $AR+RA=0$. Multiplication by $B$ on both sides gives $AB+BA=0$. The basis tests suffice for this last identity in every direction. The pair sums give all the cross anticommutators by expansion. The resulting bilinear form is $g(u,v)=\mathrm{tr}(A(u)A(v))/n$, positive definite by Hermiticity and resolved independence.

Conversely the two anticommutation identities give $A^2=qI$ and $RA=-AR$. Substituting in the expression for $L$ proves both tests. In fact the complete centered frequency spectrum returns up to one factor because $`D_t^{1/2}R D_t^{1/2}=\sqrt{1-t^2 q}\,R`$.

The [Lean proof](TwoRadii.lean) covers the finite product and strictness argument for arbitrary rank and the implication for the support of $R$ in that eigenbasis. The operator reductions, determinant identities, centering, polarization and interpretation are given analytically here.

## 4 · What survives finite measurement error

The same proof gives an internal diagnostic. Put $\Delta=L(l)-wL(h)$. Exact spectra in this class satisfy $\Delta\ge0$. A significantly negative result questions the calibration, branch count or model. On the interval between $1$ and $x_i$, the second derivative of $\log$ is at most $-1/\max(1,x_i)^2$. Applying the corresponding quadratic improvement to concavity gives

$$
 \Delta\ge\frac{w(1-w)}{2n}
    \sum_i\frac{(x_i-1)^2}{\max(1,x_i)^2},\qquad
 \sqrt{\frac1n\sum_i(u_i-q)^2}\le
 \frac{\max(1,1-hq)}{h}\sqrt{\frac{2\Delta}{w(1-w)}} .
$$

For the last step use $u_i\ge0$. Furthermore $`\|AR+RA\|_F^2/\|R\|_F^2\le2\max_i|u_i-q|`$ by expanding the weighted square. A worst-mode bound costs up to a factor $\sqrt n$ on the root mean square. This is a deterministic sensitivity estimate. Its numerical use requires $q$ or an independent range for it. For instance one can use the ratio of the squared trace moments if their units are calibrated. Near a singular rest branch, poorly resolved slopes and uncertain small frequencies make the test fragile.

If the absolute error in every log frequency magnitude is at most $\eta$ after removing any gain per spectrum, the log ratio $C$ has error at most $4\eta$, since each of the two log means changes by at most $2\eta$. Therefore each $L$ has error at most $8\eta$. These bounds presume correct multiplicities. No amount of precision on only part of the spectrum supplies missing modes.

## 5 · An exact imitation that survives the first comparison

Use $Z=\mathrm{diag}(1,-1)$ and the two-state exchange matrix $X$. Take two blocks,

$$
 B=Z\oplus 2Z,\qquad
 A=\frac{\sqrt{24}}5 X\oplus\frac35 X .
$$

At rest the frequency magnitudes are 1 and 2. At $t=\pm1$ the two magnitudes become 5 and $5/2$. They have exchanged order after a common rescaling. Even complete spectra up to gain agree with rest. More strongly, if $P$ swaps the blocks, $S=P\sqrt{(5/2)D_t}$ obeys $S^\dagger B S=B$ and $S^\dagger S=(5/2)D_t$ there. Thus a genuine invertible rest-preserving comparison of counts at one magnitude can be fooled.

The ratio $C$ is 0.800000 at rest and at each outer setting. At $t=\pm1/2$ it is 0.842152. Keeping just one signed pair gives $C=1$ throughout and loses all evidence of cross-block disagreement. Another example in the replay passes five of the six directional tests in three dimensions. Each basis direction alone works. The sum of the first two exposes a wrong angle.

## 6 · Constructing a passive frame, and the limit of that construction

Once the tests pass, choose $b$ in the recovered space and $c=\sqrt{1+g(b,b)}$. The positive matrix $S=\sqrt{cI+A(b)}$ now exists since $c>\sqrt{g(b,b)}$. Expansion with the anticommutators gives

$$
 S^\dagger B S=B,\qquad S^\dagger A(v)S=
 A(v)+g(b,v)I+\frac{g(b,v)}{1+c}A(b).
$$

For example write $S=((1+c)I+A(b))/\sqrt{2(1+c)}$. The induced change on paired phases is the pure boost with the corresponding sign. It preserves the quadratic dispersion. The inverse uses $-b$. This constructs a consistent choice of frames in the reconstructed model. It explains why the complementary readings in R192 could be fixed. Other choices can append transformations preserving the rest readings. A chosen pair of pure changes can be tested with [the clock comparison](Scale.md).

As an active operation on a finite normalized amplitude at one event, the same matrix is generally nonunitary. A successful filter $kS$ requires $|k|^2\le1/(c+\sqrt{g(b,b)})$. For a nonzero direction both signs occur because $B$ is invertible and anticommutes with $A(b)$. Hence even the best such filter has worst-case success probability $(c-\sqrt{g(b,b)})/(c+\sqrt{g(b,b)})$. Adding a second operator $\sqrt{I-|k|^2 S^\dagger S}$ realizes the missing outcome at the level of an abstract quantum instrument. A complete field transformation may also relabel momentum and its integration measure. This local filter bound does not apply to unitary changes on such a full field space. Nor does the instrument specify a closed energy supply. Discarding its failure branch could imitate the normalized output.

## 7 · Context and limits

[Netzer and Thom](https://arxiv.org/pdf/1008.1931#page=16) connect powers of real-zero polynomials with determinantal representations and Clifford algebras. [Fang and Vassiliev](https://arxiv.org/abs/1403.2663) obtain Lorentzian and Dirac structures in a two-component first-order analysis. [Höhn and Müller](https://arxiv.org/abs/1412.8462) study spacetime transformations inferred from communication. The question here is which finite spectral comparisons force the quadratic through a normalized product at arbitrary finite rank. We make no priority claim.

The argument does not derive the spectrum condition from boundedness. It does not require an observer who can physically move at every chosen slope. Instruments must still resolve a common event, the eigenfrequencies and the corresponding phase lines. Genuinely gapless sectors, missing branches, continuous spectra and nonlocal generators need separate treatment. [The energy minimum argument](Floor.md) gives a different route across sectors, including gapless carriers, under assumptions about real composite states.
