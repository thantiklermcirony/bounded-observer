# Learning the source law from the angular power of unresolved light and recoil

[R96 overview](../README.md) · [Derivation of the forward law](../../R95/Power/README.md) · [Finite measurements](../Finite/README.md) · [Exceptions](../Collision/README.md) · [Numerical tests](check.py) · [Results](results.txt)

**Inverse theorem in the leading memory model.** Consider any finite positive mixture of the decays below. At a given recoil speed assume a single daughter-to-parent mass fraction. Then the ensemble angular powers of the summed gravitational memory for degrees $\ell\ge 2$ determine every distinct shape, including both photon energies in units of the parent mass, the mass fractions and the relative **power weights**. This holds without supplying the number of shapes, their allowed energies, a list of candidate masses or the absolute gain. A common mass fraction, even if unknown, is a special case.

There are two different uses of “unresolved” here. A detector sees many events in one window. A survey can also mix different kinds of events across windows. We require the population angular powers, estimated from repeated windows. This result gives the law of an event drawn with its power weight. It cannot assign individual labels to the past.

## 1 · What the observer keeps

Use the parent rest frame, $c=1$ and parent energy one. Denote the photon energies by $x,y>0$, daughter energy by $z=1-x-y$ and mass fraction by $m$. Its momentum magnitude is $q=\sqrt{z^2-m^2}$, and its speed is $v=q/z$. Use strictly noncollinear rays with $`0<v<1`$ and $m>0$. Let $c_{12}$ be the cosine between the photons and $a_i$ the two cosines with the daughter. A shape is unchanged by a rigid rotation or exchange of the photons.

Work in the weak-field, far-zone, linear regime of [R95 Signal](../../R95/Signal/README.md). All steps in a window are measured as completed steps of the same profile under the quoted approximation. Treat the source as co-located relative to the detector geometry. For the angular field $H$, write $\mathcal P_\ell$ for squared norm in degree $\ell$ in a real electric tensor basis with sky measure $d\Omega/(4\pi)$. Thus $\sum_\ell\mathcal P_\ell=\langle H:H\rangle$. Take independent isotropic orientations conditional on the shapes, counts and scalar gains, or directly assume zero expected cross terms. The mean field vanishes by spin symmetry and all cross terms between independent events drop out. Thus the expected powers add even when the individual steps are unresolvable. We assume a common calibrated angular and polarization response. The weights $w$ sum expected squared scalar amplitudes per shape. Event frequencies follow only after correcting any shape-dependent weight or selection.

With $P_\ell$ denoting the Legendre polynomial, put

```math
f_\ell(v)=\frac{(1-v^2)^2}{2}\int_{-1}^1\frac{P_\ell(t)}{(1-vt)^3}\,dt .
```

The [R95 spherical reduction](../../R95/Power/README.md) gives the observable sequence

```math
S_\ell=\frac{(\ell-1)\ell(\ell+1)(\ell+2)}{2(2\ell+1)}
\,\mathbb E\mathcal P_\ell
=\sum w\left[
 x^2+y^2+2xyP_\ell(c_{12})+
 2zf_\ell(v)\{xP_\ell(a_1)+yP_\ell(a_2)\}+z^2 f_\ell(v)^2\right].
```

It is useful to picture an auxiliary probability measure on the sky for each event. Give the photons point masses $x,y$ and spread mass $z$ about the recoil direction with density $(1-v^2)^2/(1-vt)^3$ relative to uniform sky. Then $S_\ell$ is a sum of Legendre moments of the angle cosine between two independent draws from the same measure, by the [spherical harmonic addition theorem](https://dlmf.nist.gov/14.30.E9). This is a mathematical rewriting of the tensor power. The recoiling particle itself has a definite momentum.

## 2 · Two separation facts

**A finite set of angles cannot imitate exponential decay.** Suppose $\sum_j b_jP_\ell(t_j)$ for distinct $t_j\in[-1,1]$ decays at least geometrically in $\ell$. Its power series then extends beyond the unit circle. But by the [Legendre generating function](https://dlmf.nist.gov/18.12.E11) that series is

$$
\sum_j b_j(1-2t_j r+r^2)^{-1/2}.
$$

Approaching the root $r=\exp(i\arccos t_j)$ radially from inside, only its own term is unbounded, including for $t_j=\pm1$. Therefore every $b_j$ is zero. Finitely many omitted degrees change the series by a polynomial and do not affect the result.

**A speed has a characteristic decay rate.** Rodrigues' formula and $\ell$ integrations by parts, with zero endpoint terms, give

$$
f_\ell(v)=\frac{(1-v^2)^2(\ell+1)(\ell+2)}4
\int_{-1}^1 \frac{1}{(1-vt)^3}
\left(\frac{v(1-t^2)}{2(1-vt)}\right)^\ell dt.
$$

Let $\lambda=v/(1+\sqrt{1-v^2})$. The factor in parentheses equals $\lambda-\lambda(t-\lambda)^2/(1+\lambda^2-2\lambda t)$ since $v=2\lambda/(1+\lambda^2)$. Its maximum is $\lambda$ at $t=\lambda$. In particular, with positive constants depending on this fixed speed and for sufficiently large $\ell$,

$$
c_v\ell^{3/2}\lambda^\ell \ \le f_\ell(v)\le C_v\ell^2\lambda^\ell.
$$

For the lower bound take $|t-\lambda|\le(1-\lambda)/(2\sqrt\ell)$ so the bracket divided by $\lambda$ is at least $1-1/(4\ell)$. The upper bound follows from the maximum. The speed and the rate determine each other uniquely. None of these estimates is uniform as $v$ approaches one.

## 3 · Uniqueness including coincident rates

Subtract two candidate spectra, scaling one first if only ratios are available. Combine equal arguments. Each residual sequence is a sum of three types of terms.

1. An undamped finite Legendre sum, including the constant as $P_\ell(1)$.
2. At each speed, $f_\ell(v)$ times a finite Legendre sum with angular coefficients.
3. At each speed, a scalar times $f_\ell(v)^2$.

The undamped sum must vanish coefficient by coefficient by section 2. For the rest, order the finitely many remaining rates $\lambda$ and $\lambda^2$ from largest to smallest. If the largest rate includes a squared term, divide by its $f_\ell^2$. All lower rates go to zero. A first-power term tied at that same rate has magnitude at most a constant times $\ell^2$ after removal of the exponential, against at least a constant times $\ell^3$ in the divisor. Here $|P_\ell|\le1$ follows by Cauchy–Schwarz from the addition theorem. Therefore the squared coefficient vanishes even at a tie.

If a first-power term remains at the largest rate, divide by its positive $f_\ell$. The finite Legendre sum would decay geometrically. Hence it too vanishes coefficient by coefficient. Iterate. This proves the data uniquely fix each speed, its angular measure $B_v$ and its scalar $D_v$ up to one common positive scale,

$$
B_v=\sum_{\text{speed }v}2wz(x\delta_{a_1}+y\delta_{a_2}),\qquad
D_v=\sum_{\text{speed }v}wz^2 .
$$

The argument is a uniqueness proof. Numerically separating tiny remainders after subtracting dominant terms can be extremely unstable.

## 4 · The particle provides its own energy scale

At a fixed $v$ the one-mass assumption fixes $z$ throughout that group. Therefore

$$
z=\frac{2D_v}{2D_v+B_v([-1,1])},\qquad m=z\sqrt{1-v^2}.
$$

For a recovered angle cosine $a$, put $S=1-z$. The other photon is null, so $(S-x)^2=q^2+x^2+2qxa$. Consequently

$$
x=\frac{S^2-q^2}{2(S+qa)},\qquad y=S-x.
$$

Strict noncollinearity gives $S>q$. Thus every atom of $B_v$ identifies an unordered pair. Combine the atoms giving the same pair and divide their summed weight by $2zS$ to recover its power weight. This also covers equal photon energies, for which the angles merge. [Lines.lean](../Lines/Lines.lean) checks the three scalar inversions.

If all transitions end at one common daughter, distinct mass fractions identify distinct parent levels. The [clock test](../Compare/README.md) uses this fact. The angular inverse can also be applied to sources unrelated to that candidate clock.

## 5 · Boundaries of the result

* The [finite comparison proof](../Finite/README.md) gives a finite number of exact population comparisons once a support cap is supplied. Even at that cap, nearly equal speeds, angles or masses are difficult to separate. No finite sample size works uniformly at arbitrary accuracy.
* [Collision](../Collision/README.md) gives exact failures if masses can differ at one speed or if the finite list becomes a smooth law. Even complete second moments then need not suffice. [Poisson](../Poisson/README.md) shows how a richer record can repair this in a different sampling model.
* When orientations are coordinated the expected cross terms can survive. A [specific three-event arrangement](../Batch/README.md) defeats even the complete summed pattern. The ensemble result uses different hypotheses.
* The [quantum access bound](../Field/README.md) is independent of classical identifiability. No claimed detector can acquire these exact moments from a single microscopic burst.

The use of pairwise angular information has a broader precedent in [spectral energy distributions](https://link.springer.com/article/10.1007/JHEP12%282024%29219). The specific question here is inversion of the mixed photon and massive-recoil angular power in a leading gravitational memory model. Priority has not been assessed.
